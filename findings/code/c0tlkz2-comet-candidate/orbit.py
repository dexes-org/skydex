"""Orbit fitting and ephemerides with planetary perturbations from JPL DE440.

Heliocentric equatorial (ICRF) states in au and au/day. Internal times are
MJD TDB. Requires numpy, numba and jplephem, plus the file de440s.bsp from
https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp (set DE440S to its path).
"""
import math, os
import numpy as np
import numba as nb
from jplephem.spk import SPK

AU = 149597870.7
C = 173.144632674          # au/day
MU = 0.01720209895 ** 2
RE = 6378.137 / AU
ASEC = 206264.806
OBL = np.deg2rad(84381.448 / 3600)
R_EQ2EC = np.array([[1, 0, 0], [0, np.cos(OBL), np.sin(OBL)], [0, -np.sin(OBL), np.cos(OBL)]])
# DE440 GM values, Mercury to Neptune (Earth+Moon combined), km^3/s^2
GMS = np.array([22031.868551, 324858.592, 398600.435507 + 4902.800118, 42828.375816,
                126712764.1, 37940584.8418, 5794556.4, 6836527.10058]) * 86400. ** 2 / AU ** 3
T0, T1 = 200., 100000.

_K = _P = None
def kernel():
    global _K
    if _K is None:
        _K = SPK.open(os.environ.get('DE440S', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'de440s.bsp')))
    return _K

def planets():
    global _P
    if _P is None:
        k = kernel(); jd = np.arange(T0, T1 + 1, 1.) + 2400000.5; ps = k[0, 10].compute(jd)
        _P = np.ascontiguousarray(np.stack([(k[0, b].compute(jd) - ps).T / AU for b in range(1, 9)], 1))
    return _P

def earth(t):
    k = kernel(); jd = np.atleast_1d(np.asarray(t, float)) + 2400000.5
    return ((k[0, 3].compute(jd) + k[3, 399].compute(jd) - k[0, 10].compute(jd)) / AU).T

LEAP = [(51179, 32), (53736, 33), (54832, 34), (56109, 35), (57204, 36), (57754, 37)]
def tdb(mjd_utc):
    m = np.atleast_1d(np.asarray(mjd_utc, float))
    ls = np.array([s for _, s in LEAP])[np.clip(np.searchsorted([a for a, _ in LEAP], m, 'right') - 1, 0, 5)]
    return m + (ls + 32.184) / 86400

def topo(mjd_utc, lon, rc, rs):
    """Geocentric offset of a ground station in ICRF (au)."""
    d = np.asarray(mjd_utc, float) - 51544.5
    g = np.deg2rad((280.46061837 + 360.98564736629 * d) % 360) + np.deg2rad(lon)
    X, Y, Z = rc * np.cos(g) * RE, rc * np.sin(g) * RE, rs * RE * np.ones_like(g)
    T = d / 36525; s = np.deg2rad(1 / 3600)
    zeta = (2306.2181 * T + 0.30188 * T ** 2) * s; zz = (2306.2181 * T + 1.09468 * T ** 2) * s; th = (2004.3109 * T - 0.42665 * T ** 2) * s
    c, n = np.cos(zz), np.sin(zz); X, Y = c * X + n * Y, -n * X + c * Y
    c, n = np.cos(th), np.sin(th); X, Z = c * X + n * Z, -n * X + c * Z
    c, n = np.cos(zeta), np.sin(zeta); X, Y = c * X + n * Y, -n * X + c * Y
    return np.stack([X, Y, Z], -1)

def unit(ra, dec):
    ra, dec = np.deg2rad(ra), np.deg2rad(dec)
    return np.stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)], -1)

def radec(u):
    u = u / np.linalg.norm(u, axis=-1, keepdims=True)
    return np.rad2deg(np.arctan2(u[..., 1], u[..., 0])) % 360, np.rad2deg(np.arcsin(np.clip(u[..., 2], -1, 1)))

def basis(U):
    U = np.atleast_2d(U)
    E = np.stack([-U[:, 1], U[:, 0], np.zeros(len(U))], 1); E /= np.linalg.norm(E, axis=1, keepdims=True)
    return E, np.cross(U, E)

@nb.njit(cache=True)
def kepler(s, dt):
    x, y, z, vx, vy, vz = s[0], s[1], s[2], s[3], s[4], s[5]
    r0 = math.sqrt(x * x + y * y + z * z); v2 = vx * vx + vy * vy + vz * vz
    sm = math.sqrt(MU); rv = (x * vx + y * vy + z * vz) / sm; al = 2 / r0 - v2 / MU
    sdt = sm * dt; per = 2 * math.pi / al ** 1.5; sdt -= per * round(sdt / per)
    chi = sdt * al; sa = math.sqrt(al)
    for _ in range(80):
        q = sa * chi; zz = q * q
        if zz > 1e-6: Cc = (1 - math.cos(q)) / zz; S = (q - math.sin(q)) / (q * zz)
        else: Cc = 0.5 - zz / 24; S = 1 / 6 - zz / 120
        F = rv * chi * chi * Cc + (1 - al * r0) * chi ** 3 * S + r0 * chi - sdt
        dF = rv * chi * (1 - zz * S) + (1 - al * r0) * chi * chi * Cc + r0
        d = F / dF; chi -= d
        if abs(d) < 1e-13 * (1 + abs(chi)): break
    q = sa * chi; zz = q * q
    if zz > 1e-6: Cc = (1 - math.cos(q)) / zz; S = (q - math.sin(q)) / (q * zz)
    else: Cc = 0.5 - zz / 24; S = 1 / 6 - zz / 120
    f = 1 - chi * chi / r0 * Cc; g = (sdt - chi ** 3 * S) / sm
    o = np.empty(6); o[0] = f * x + g * vx; o[1] = f * y + g * vy; o[2] = f * z + g * vz
    r = math.sqrt(o[0] ** 2 + o[1] ** 2 + o[2] ** 2)
    fd = sm / (r * r0) * (zz * S - 1) * chi; gd = 1 - chi * chi / r * Cc
    o[3] = fd * x + gd * vx; o[4] = fd * y + gd * vy; o[5] = fd * z + gd * vz
    return o

@nb.njit(cache=True)
def acc(x, y, z, t, P, G):
    f = t - T0; i = int(f); w = f - i
    r2 = x * x + y * y + z * z; s = -MU / (r2 * math.sqrt(r2)); ax, ay, az = s * x, s * y, s * z
    for b in range(8):
        px = P[i, b, 0] * (1 - w) + P[i + 1, b, 0] * w; py = P[i, b, 1] * (1 - w) + P[i + 1, b, 1] * w; pz = P[i, b, 2] * (1 - w) + P[i + 1, b, 2] * w
        dx, dy, dz = px - x, py - y, pz - z; d2 = dx * dx + dy * dy + dz * dz + 1e-10; d3 = d2 * math.sqrt(d2)
        p2 = px * px + py * py + pz * pz; p3 = p2 * math.sqrt(p2)
        ax += G[b] * (dx / d3 - px / p3); ay += G[b] * (dy / d3 - py / p3); az += G[b] * (dz / d3 - pz / p3)
    return ax, ay, az

@nb.njit(cache=True)
def integ(s0, t0, t1, P, G, eta):
    s = s0.copy(); t = t0; sg = 1. if t1 > t0 else -1.
    while (t1 - t) * sg > 1e-10:
        x, y, z, u, v, w = s[0], s[1], s[2], s[3], s[4], s[5]
        r = math.sqrt(x * x + y * y + z * z); vv = math.sqrt(u * u + v * v + w * w)
        h = max(min(5., eta * min(math.sqrt(r ** 3 / MU), 1.5 * r / vv)), 1e-3)
        if h > abs(t1 - t): h = abs(t1 - t)
        h *= sg
        a1, b1, c1 = acc(x, y, z, t, P, G)
        u2, v2, w2 = u + h / 2 * a1, v + h / 2 * b1, w + h / 2 * c1
        a2, b2, c2 = acc(x + h / 2 * u, y + h / 2 * v, z + h / 2 * w, t + h / 2, P, G)
        u3, v3, w3 = u + h / 2 * a2, v + h / 2 * b2, w + h / 2 * c2
        a3, b3, c3 = acc(x + h / 2 * u2, y + h / 2 * v2, z + h / 2 * w2, t + h / 2, P, G)
        u4, v4, w4 = u + h * a3, v + h * b3, w + h * c3
        a4, b4, c4 = acc(x + h * u3, y + h * v3, z + h * w3, t + h, P, G)
        s[0] = x + h / 6 * (u + 2 * u2 + 2 * u3 + u4); s[1] = y + h / 6 * (v + 2 * v2 + 2 * v3 + v4); s[2] = z + h / 6 * (w + 2 * w2 + 2 * w3 + w4)
        s[3] = u + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4); s[4] = v + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4); s[5] = w + h / 6 * (c1 + 2 * c2 + 2 * c3 + c4)
        t += h
    return s

@nb.njit(cache=True)
def _nodes(st, t0, grid, P, G, eta):
    out = np.empty((len(grid), 6)); k = np.searchsorted(grid, t0)
    s = st.copy(); t = t0
    for i in range(k, len(grid)): s = integ(s, t, grid[i], P, G, eta); t = grid[i]; out[i] = s
    s = st.copy(); t = t0
    for i in range(k - 1, -1, -1): s = integ(s, t, grid[i], P, G, eta); t = grid[i]; out[i] = s
    return out

@nb.njit(cache=True, parallel=True)
def _many(S, t0, grid, P, G, eta):
    out = np.empty((len(S), len(grid), 6))
    for i in nb.prange(len(S)): out[i] = _nodes(S[i], t0, grid, P, G, eta)
    return out

def nodes(st, t0, grid, eta=0.01):
    return _nodes(np.asarray(st, float), float(t0), np.asarray(grid, float), planets(), GMS, eta)

def many(S, t0, grid, eta=0.01):
    return _many(np.ascontiguousarray(S, float), float(t0), np.asarray(grid, float), planets(), GMS, eta)

@nb.njit(cache=True)
def look(s, tn, t, O):
    """Light-time corrected topocentric vector."""
    dt = t - tn; q = kepler(s, dt)
    for _ in range(3):
        rho = math.sqrt((q[0] - O[0]) ** 2 + (q[1] - O[1]) ** 2 + (q[2] - O[2]) ** 2); q = kepler(s, dt - rho / C)
    return q

@nb.njit(cache=True)
def _res(S, grid, idx, t, O, U, E, N):
    r = np.empty(2 * len(t))
    for i in range(len(t)):
        q = look(S[idx[i]], grid[idx[i]], t[i], O[i])
        d = q[:3] - O[i]; d /= math.sqrt((d * d).sum()); d -= U[i]
        r[2 * i] = (d * E[i]).sum() * ASEC; r[2 * i + 1] = (d * N[i]).sum() * ASEC
    return r

class Obs:
    """Observations with per-coordinate weights. Residuals are computed minus observed, in arcsec."""
    def __init__(s, t, O, U, sig=None):
        o = np.argsort(t, kind='stable'); s.order = o
        s.t, s.O, s.U = [np.ascontiguousarray(np.asarray(a, float)[o]) for a in (t, O, U)]
        s.sig = np.ones(len(t)) if sig is None else np.asarray(sig, float)[o]
        s.w = np.repeat(1 / s.sig, 2)
        s.E, s.N = basis(s.U)
        s.grid, s.idx = np.unique(np.floor(s.t), return_inverse=True)
    def res(s, st, t0): return _res(nodes(st, t0, s.grid), s.grid, s.idx, s.t, s.O, s.U, s.E, s.N)
    def wres(s, st, t0): return s.res(st, t0) * s.w
    def unsort(s, a):
        out = np.empty_like(a); out[s.order] = a; return out

def jac(ob, st, t0):
    J = np.empty((2 * len(ob.t), 6)); sc = min(1., 100 / max(np.ptp(ob.t), 1))
    for k in range(6):
        h = (2e-6 if k < 3 else 4e-8) * sc; a = st.copy(); a[k] += h; b = st.copy(); b[k] -= h
        J[:, k] = (ob.wres(a, t0) - ob.wres(b, t0)) / (2 * h)
    return J

def fit(st, t0, ob, iters=40):
    st = np.array(st, float); r = ob.wres(st, t0); c = r @ r; lam = 1e-4
    for _ in range(iters):
        J = jac(ob, st, t0); A = J.T @ J; g = J.T @ r; imp = False
        for _ in range(10):
            d = np.linalg.solve(A + lam * np.diag(np.diag(A)), g)
            r2 = ob.wres(st - d, t0); c2 = r2 @ r2
            if c2 < c: rel = (c - c2) / c; st = st - d; r = r2; c = c2; lam = max(lam / 5, 1e-12); imp = True; break
            lam *= 8
        if not imp or rel < 1e-8: break
    return st, c / (2 * len(ob.t) - 6)

def modes(st, t0, ob, floor=1.):
    """Rows: 1-sigma principal displacements of the state, scaled up if reduced chi2 > 1."""
    r = ob.wres(st, t0); J = jac(ob, st, t0); s = max(floor, math.sqrt(r @ r / (2 * len(ob.t) - 6)))
    sc = np.array([1, 1, 1, .02, .02, .02]); _, w, Vt = np.linalg.svd(J * sc, full_matrices=False)
    return (Vt * (s / w)[:, None]) * sc

def elements(st):
    r = R_EQ2EC @ st[:3]; v = R_EQ2EC @ st[3:]; rn = np.linalg.norm(r)
    h = np.cross(r, v); hn = np.linalg.norm(h); ev = np.cross(v, h) / MU - r / rn; e = np.linalg.norm(ev)
    a = -MU / (2 * (v @ v / 2 - MU / rn)); q = hn ** 2 / MU / (1 + e)
    inc = np.degrees(np.arccos(h[2] / hn)); node = np.array([-h[1], h[0], 0]); node /= np.linalg.norm(node)
    om = np.degrees(np.arctan2(node[1], node[0])) % 360
    w = np.degrees(np.arctan2(np.cross(node, ev) @ h / hn, node @ ev)) % 360
    nu = np.arctan2(np.cross(ev, r) @ h / hn, ev @ r)
    Ea = 2 * np.arctan(np.sqrt((1 - e) / (1 + e)) * np.tan(nu / 2)); M = Ea - e * np.sin(Ea); n = np.sqrt(MU / a ** 3)
    return dict(q=q, e=e, a=a, i=inc, node=om, peri=w, dtp=M / n, M=np.degrees(M) % 360, n=np.degrees(n), P=2 * np.pi / n / 365.25)

def state_from(q, e, inc, om, w, dtp):
    i, O, W = np.radians([inc, om, w])
    rz = lambda a: np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
    rx = np.array([[1, 0, 0], [0, np.cos(i), -np.sin(i)], [0, np.sin(i), np.cos(i)]])
    R = R_EQ2EC.T @ rz(O) @ rx @ rz(W)
    return kepler(np.r_[R @ [q, 0, 0], R @ [0, np.sqrt(MU * (1 + e) / q), 0]], dtp)

def tisserand(a, e, i): return 5.2044 / a + 2 * np.cos(np.radians(i)) * np.sqrt(a / 5.2044 * (1 - e * e))

def hg(phase, G=0.15):
    """H,G phase correction in magnitudes (positive)."""
    tn = np.tan(np.radians(phase) / 2)
    return -2.5 * np.log10((1 - G) * np.exp(-3.33 * tn ** .63) + G * np.exp(-1.87 * tn ** 1.22))

def geometry(S, O):
    v = S[:, :3] - O; rho = np.linalg.norm(v, axis=1); r = np.linalg.norm(S[:, :3], axis=1)
    ph = np.degrees(np.arccos(np.clip((S[:, :3] * v).sum(1) / (r * rho), -1, 1)))
    el = np.degrees(np.arccos(np.clip(-(v * O).sum(1) / (rho * np.linalg.norm(O, axis=1)), -1, 1)))
    return r, rho, ph, el

def sky(S, t, O):
    """Light-time corrected unit vectors for states S at times t."""
    out = np.array([look(S[i], t[i], t[i], O[i])[:3] - O[i] for i in range(len(t))])
    return out / np.linalg.norm(out, axis=1, keepdims=True)

def ephemeris(st, t0, MD, grid):
    """Geocentric ephemeris with the 1-sigma semi-major and semi-minor axes of the error ellipse."""
    grid = np.asarray(grid, float); S = nodes(st, t0, grid); E = earth(grid); u = sky(S, grid, E)
    e, n = basis(u); C2 = np.zeros((len(grid), 2, 2))
    SM = many([st + m for m in MD], t0, grid)
    for Z in SM:
        d = sky(Z, grid, E) - u; g = np.c_[(d * e).sum(1), (d * n).sum(1)] * ASEC
        C2 += g[:, :, None] * g[:, None, :]
    ev, vec = np.linalg.eigh(C2); ev = np.sqrt(np.maximum(ev, 0))
    pa = np.degrees(np.arctan2(vec[:, 0, 1], vec[:, 1, 1])) % 180
    r, rho, ph, el = geometry(S, E); ra, de = radec(u)
    return dict(mjd=grid, ra=ra, dec=de, r=r, delta=rho, phase=ph, elong=el, sig_major=ev[:, 1], sig_minor=ev[:, 0], pa=pa), S

def moid_earth(st, t0):
    el = elements(st); nu = np.radians(np.linspace(-180, 180, 20001)); p = el['q'] * (1 + el['e'])
    r = p / (1 + el['e'] * np.cos(nu)); m = r < 4
    if not m.any(): return np.nan
    R = R_EQ2EC @ st[:3]; V = R_EQ2EC @ st[3:]; h = np.cross(R, V); ev = np.cross(V, h) / MU - R / np.linalg.norm(R)
    P = ev / np.linalg.norm(ev); Q = np.cross(h / np.linalg.norm(h), P)
    X = r[m, None] * (np.cos(nu[m])[:, None] * P + np.sin(nu[m])[:, None] * Q)
    E = earth(t0 + np.arange(0, 366, 0.05)) @ R_EQ2EC.T
    from scipy.spatial import cKDTree
    return cKDTree(E).query(X)[0].min()
