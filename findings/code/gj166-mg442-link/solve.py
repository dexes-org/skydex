"""Barycentric test-particle fit with topocentric light time and block measurement covariance."""

from accel import *
from scipy.optimize import least_squares
from scipy.linalg import solve_triangular

mu = gmasses.sum()
T = 60900.0


def elements(z):
    p = z[:3]
    v = z[3:]
    R = np.linalg.norm(p)
    vv = np.dot(v, v)
    ang = np.cross(p, v)
    evec = np.cross(v, ang) / mu - p / R
    a = 1.0 / (2.0 / R - vv / mu)
    e = np.linalg.norm(evec)
    q = (ang @ ang) / (mu * (1.0 + e))
    inc = np.rad2deg(
        np.arccos(
            np.clip(
                ang @ np.array([0, -0.397777156, 0.917482062]) / np.linalg.norm(ang),
                -1,
                1,
            )
        )
    )
    return R, a, e, q, inc, np.sqrt(vv * R / (2.0 * mu))


def projectjac(p, z, e, n, step):
    z = np.asarray(z)

    def d(k):
        x = p.path(z + k)
        return np.stack([(x * y).sum(1) for y in [e, n]], -1) * sec

    p0 = np.diag(step)
    return np.stack([(d(k) - d(-k)) / (2.0 * r) for k, r in zip(p0, step)], axis=2)


def errmodel(q):
    # Nominal arcsec per coordinate, conservative visit-independent plus common night offset.
    s = (
        q.site.map(
            {
                "X05": 0.105,
                "T09": 0.16,
                "W84": 0.16,
                "F51": 0.17,
                "568": 0.23,
                "695": 0.22,
                "807": 0.22,
                "304": 0.22,
            }
        )
        .fillna(0.25)
        .to_numpy()
    )
    add = (
        q.site.map(
            {
                "X05": 0.058,
                "T09": 0.18,
                "W84": 0.115,
                "F51": 0.12,
                "568": 0.19,
                "695": 0.22,
                "807": 0.18,
                "304": 0.19,
            }
        )
        .fillna(0.2)
        .to_numpy()
    )
    S = q.groupby(["site", "day"]).ngroup().to_numpy()
    return np.diag(s * s) + add[None, :] * add[:, None] * (S[None, :] == S[:, None])


def sigma(q, random, common, group=None, season=None, scatter=0.0):
    # Separable east/north covariance. Units arcseconds per coordinate.
    def matrix(labels, amp):
        k = np.asarray(labels)
        v = np.broadcast_to(np.array(amp), len(q))
        return (k[:, None] == k) * v[:, None] * v

    if group is None:
        group = q.groupby(["site", "day"]).ngroup()
    S = np.diag(np.broadcast_to(random, len(q)) ** 2) + matrix(group, common)
    if season is not None:
        S += matrix(season, scatter)
    return S


def obs(q):
    return q.tdb.to_numpy(float), q[["ox", "oy", "oz"]].to_numpy(float)


def estimate(q, T, z0, S, step=2.0, maxfev=120):
    t, o = obs(q)
    node = Motion(T, t, o, step)
    h, e, n = axes(q.ra.to_numpy(), q.dec.to_numpy())
    K = np.linalg.cholesky(S)

    def d(x):
        v = (h - node.path(x)) * sec
        return np.stack([(v * k).sum(1) for k in (e, n)], 1)

    def residual(x):
        return solve_triangular(K, d(x), lower=True).ravel()

    span = max(40.0, np.ptp(t))
    p = 2.0e-5 * np.r_[np.ones(3), np.ones(3) / span]

    def jacobian(x):
        a = -projectjac(node, x, e, n, p)
        return solve_triangular(K, a.reshape(len(q), -1), lower=True).reshape(-1, 6)

    res = least_squares(
        residual,
        z0,
        jac=jacobian,
        x_scale="jac",
        max_nfev=maxfev,
        ftol=1.0e-11,
        xtol=2.0e-13,
        gtol=1.0e-10,
    )
    J = res.jac
    cols = np.linalg.norm(J, axis=0)
    l, w, v = np.linalg.svd(J / cols[None, :], full_matrices=False)
    M = (v.T / w[None, :]) / cols[:, None]
    return (
        res.x,
        d(res.x),
        M,
        dict(
            chi2=res.fun @ res.fun,
            dof=2 * len(q) - 6,
            status=int(res.status),
            evaluations=int(res.nfev),
            condition=w[0] / w[-1],
        ),
    )


def predict(q, T, z, M=None, step=2.0):
    t, o = obs(q)
    node = Motion(T, t, o, step)
    h, e, n = axes(q.ra.to_numpy(), q.dec.to_numpy())
    expected = node.path(z)
    d = sec * (h - expected)
    res = np.stack([(d * b).sum(1) for b in (e, n)], 1)
    if M is None:
        return res
    p = 2.0e-5 * np.r_[np.ones(3), np.ones(3) / max(40.0, np.max(abs(t - T)))]
    A = projectjac(node, z, e, n, p) @ M
    return res, A


def rms(r):
    return np.sqrt(np.mean(np.sum(r**2, axis=-1))) if len(r) else np.nan


def column(z):
    return dict(zip("R a e q i escape".split(), elements(z)))


def xyz(z):
    return dict(zip("X Y Z VX VY VZ".split(), z))


def w84(q):
    d = q.copy().reset_index(drop=True)
    d["tdb"], obs, v, ok = sky(d.mjd.to_numpy(), d.site.to_numpy())
    d[["ox", "oy", "oz"]] = obs
    assert ok.all()
    return d


def elements_to_vector(R, V):
    a = np.deg2rad(84381.448 / 3600)
    c, s = np.cos(a), np.sin(a)
    E = np.array([[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]])
    return R @ E, V @ E
