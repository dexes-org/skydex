"""Refits the three orbits from per-passage Gaia DR4 positions and compares them with distant stars. Needs numpy only, about 20 s."""
import csv, pathlib, numpy as np
H = pathlib.Path(__file__).resolve().parent; rd = lambda n: list(csv.DictReader(open(H / n)))
T = rd("transits.csv"); K = rd("comparison_stars.csv"); num = lambda r, k: float(r[k]) if r[k] else np.nan
STAR = {"1730546884538726656": ("124-day", 124., .210, 13.0), "6073242571576880128": ("153-day", 154., .200, 10.2), "1261796967786112": ("953-day", 980., .473, 11.67)}
JIT = np.r_[0, np.geomspace(.02, .5, 12)]
def fit(M, y, e, js=JIT):
    best = None
    for j in js:
        v = e * e + j * j; w = 1 / np.sqrt(v); x = np.linalg.lstsq(M * w[:, None], y * w, rcond=None)[0]; l = -.5 * (((y - M @ x) * w) ** 2).sum() - .5 * np.log(v).sum()
        if best is None or l > best[0]: best = (l, x, j)
    return best
def orb(t, p, P, e, ph):
    M = 2 * np.pi * (t * 365.25 / P - ph); E = M + e * np.sin(M)
    for _ in range(60): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    X, Y = np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E); s, c = np.sin(p), np.cos(p); return np.column_stack([X * c, X * s, Y * c, Y * s])
near = [r for r in K if r["beside_star"] != "magellanic"]; clean = lambda r: num(r, "ipd_frac_multi_peak") <= 2 and not num(r, "ipd_gof_harmonic_amplitude") > .3
for sid, (nm, P0, M1, plx) in STAR.items():
    t, p, f, y, e = np.array([[float(r[k]) for k in ("t_yr_from_J2017.5", "psi_rad", "parallax_factor", "al_mas", "al_err_mas")] for r in T if r["source_id"] == sid]).T
    s, c = np.sin(p), np.cos(p); B = np.column_stack([s, c, f, t * s, t * c]); l0 = fit(B, y, e)[0]; top = 0; print(f"\n{nm} star, {len(y)} passages")
    for ec in (0, .2, .4, .6, .8):
        g = lambda P, ph, js: fit(np.column_stack([B, orb(t, p, P, ec, ph)]), y, e, js)
        q = max(((g(P, ph, [.03])[0], P, ph) for P in P0 * np.linspace(.94, 1.06, 13) for ph in np.arange(30) / 30))[1:]
        for k in (1, .4, .15): q = max((g(q[0] * (1 + a * k * .006), q[1] + b * k * .02, [.03])[0], q[0] * (1 + a * k * .006), q[1] + b * k * .02) for a in range(-2, 3) for b in range(-2, 3))[1:]
        r = g(*q, JIT); a, b, F, G = r[1][5:]; u = (a*a + b*b + F*F + G*G) / 2; v = a * G - b * F; a0 = (u + max(u*u - v*v, 0) ** .5) ** .5; m = .02
        for _ in range(60): m = a0 / plx * (M1 + m) ** (2/3) / (q[0] / 365.25) ** (2/3)
        D = 2 * (r[0] - l0); top = max(top, D); print(f"  e={ec:.1f}: gain {D:6.1f}  P {q[0]:7.1f} d  size {a0:.3f} mas  companion {m*1047.57:5.1f} MJup if dark")
    N = [r for r in near if r["beside_star"] == sid]; cl = [r for r in N if clean(r)]; sh = [r for r in cl if num(r, "period_d") < 400]; hi = lambda L: sum(num(r, "gain_2dlnL") >= top for r in L)
    print(f"  distant stars beside it with a gain this large: {hi(N)} of {len(N)}; clean images {hi(cl)} of {len(cl)}; clean images and best period < 400 d {hi(sh)} of {len(sh)}")
m = np.array([num(r, "gain_2dlnL") for r in K if r["beside_star"] == "magellanic"]); print(f"\nMagellanic Cloud stars: {len(m)}, largest gain {m.max():.0f}")
q = np.array([(float(r["abs_G"]), float(r["gaia_dr3_source_id"] == "1261796967786112")) for r in rd("same_colour_metallicity.csv")]); M = q[q[:, 1] == 1, 0][0]
print(f"953-day star: absolute G {M:.2f}, median of {len(q)-1} stars of the same colour and metallicity {np.median(q[:,0]):.2f}; {100*np.mean(q[:,0] < M):.0f}% are brighter")
