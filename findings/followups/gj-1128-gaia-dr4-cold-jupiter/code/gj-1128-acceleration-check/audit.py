"""GJ 1128: refit of the Gaia DR4 acceleration from raw per-CCD data averaged per passage (transits.csv), and the control-star counts."""
import csv, pathlib, numpy as np
H = pathlib.Path(__file__).resolve().parent
R = list(csv.DictReader(open(H / "transits.csv")))
g = lambda k: np.array([float(r[k]) for r in R])
t, p, f, y, e, fov, cl, col = map(g, ("t_yr", "psi_rad", "parallax_factor", "al_mas", "al_err_mas", "fov", "window_class", "colour_factor"))
S, C = np.sin(p), np.cos(p)
B = np.column_stack([S, C, f, t * S, t * C]); A = np.column_stack([t * t / 2 * S, t * t / 2 * C])
def fit(M, m):
    best = None
    for j in np.r_[0, np.geomspace(.01, 3, 28)]:
        v = e[m] ** 2 + j * j; L = M[m] / np.sqrt(v)[:, None]; z = y[m] / np.sqrt(v)
        x = np.linalg.lstsq(L, z, rcond=None)[0]; l = -.5 * ((z - L @ x) ** 2).sum() - .5 * np.log(v).sum()
        if best is None or l > best[0]: best = (l, x, np.linalg.pinv(L.T @ L), j)
    return best
def show(name, m, E=None):
    X = B if E is None else np.column_stack([B, E]); a = fit(np.column_stack([X, A]), m); b = fit(X, m); k = X.shape[1]
    print(f"{name:30s} n={m.sum():3d} east {a[1][k]:+.3f}+-{a[2][k,k]**.5:.3f} north {a[1][k+1]:+.3f}+-{a[2][k+1,k+1]**.5:.3f} gain {2*(a[0]-b[0])-2*np.log(m.sum()):.1f}")
al = np.ones(len(y), bool); c = (cl == 0) * 1.
show("all passages", al); show("window class 0 only", cl == 0); show("window class 1 only", cl == 1)
show("telescope 1", fov == 0); show("telescope 2", fov == 1)
show("class offset + colour term", al, np.column_stack([c, col])); show("scan-angle terms", al, np.column_stack([np.sin(2*p), np.cos(2*p), np.sin(3*p), np.cos(3*p)]))
K = [r for r in csv.DictReader(open(H / "controls.csv"))]
q = [r for r in K if float(r["j0"]) < .3]
print("quiet control stars", len(q), "with gain >= target:", sum(float(r["D_acc"]) >= 24.7 for r in q), [r["GJ"] for r in q if float(r["D_acc"]) >= 24.7])
