"""LP 655-48: refit of the Gaia DR4 orbit from per-passage data, leave-one-block-out prediction, and image-shape comparison with real tight pairs."""
import csv, pathlib, numpy as np
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: list(csv.DictReader(open(H / n))); R = rd("transits.csv"); g = lambda k: np.array([float(r[k]) for r in R])
t, p, f, y, e = map(g, ("t_yr", "psi_rad", "parallax_factor", "al_mas", "al_err_mas")); S, C = np.sin(p), np.cos(p)
B = np.column_stack([S, C, f, t * S, t * C]); J = np.r_[0, np.geomspace(.01, 3, 28)]
def fit(M, m, js=J):
    best = None
    for j in js:
        v = e[m] ** 2 + j * j; L = M[m] / np.sqrt(v)[:, None]; z = y[m] / np.sqrt(v)
        x = np.linalg.lstsq(L, z, rcond=None)[0]; l = -.5 * ((z - L @ x) ** 2).sum() - .5 * np.log(v).sum()
        if best is None or l > best[0]: best = (l, x, np.linalg.pinv(L.T @ L), j)
    return best
def orb(P, ec=0., tp=0.):
    M = 2 * np.pi * (t * 365.25 - tp) / P; E = M + ec * np.sin(M)
    for _ in range(40): E -= (E - ec * np.sin(E) - M) / (1 - ec * np.cos(E))
    X, Y = np.cos(E) - ec, np.sqrt(1 - ec * ec) * np.sin(E); return np.column_stack([B, X * C, X * S, Y * C, Y * S])
al = np.ones(len(y), bool); b0 = fit(B, al)
b = max(((fit(orb(P, ec, h * P), al, [.1])[0], P, ec, h * P) for P in range(900, 1501, 20) for ec in (0, .15, .3, .4, .5, .6, .7) for h in np.arange(12) / 12), key=lambda q: q[0])
r = fit(orb(*b[1:]), al); a, bb, ff, gg = r[1][5:]; u = (a*a + bb*bb + ff*ff + gg*gg) / 2; v = a * gg - bb * ff; a0 = (u + (u*u - v*v) ** .5) ** .5
m = a0 / 102.596 / (.0931 * (b[1] / 365.25) ** 2) ** (1/3) * .0931 * 1047.57
print(f"orbit: P {b[1]} d, e {b[2]}, size {a0:.2f} mas, gain {2*(r[0]-b0[0])-7*np.log(len(y)):.0f}, dark-companion mass {m:.2f} MJup")
tot = 0
for k in np.array_split(np.argsort(t), 8):
    tr = al.copy(); tr[k] = False; P = max(range(800, 1700, 25), key=lambda P: fit(orb(P), tr, [.1])[0]); s = []
    for X in (orb(P), B):
        q = fit(X, tr); d = y[k] - X[k] @ q[1]; w = e[k] ** 2 + q[3] ** 2 + np.einsum("ij,jk,ik->i", X[k], q[2], X[k]); s.append(-.5 * (d * d / w + np.log(w)).sum())
    tot += s[0] - s[1]
print(f"eight left-out time blocks: orbit predicts them better by dlnL {tot:.0f} in total")
q = [r for r in rd("controls.csv") if float(r["j0"]) < .3]; print("quiet control stars", len(q), "with orbit gain >= 78:", sum(float(r["D_orb"]) >= 78 for r in q))
hg = np.array([float(r["ipd_frac_high_gof"]) for r in q]); am = np.array([float(r["ipd_gof_harmonic_amplitude"]) for r in q])
print(f"image shape, LP 655-48: amplitude 0.149 (above {100*np.mean(am<.1495):.0f}% of quiet controls), poor-fit share 14% (above {100*np.mean(hg<14):.0f}%)")
for r in rd("tight_pairs.csv"): print("  known pair", r["Name"], "amplitude", r["ipd_gof_harmonic_amplitude"][:5], "poor-fit %", r["ipd_frac_high_gof"], "two-peak %", r["ipd_frac_multi_peak"])
