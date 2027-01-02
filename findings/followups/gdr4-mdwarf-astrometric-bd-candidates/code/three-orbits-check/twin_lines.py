"""953-day star: do its 23 Gaia spectra fit one star or an equal twin whose line separations are fixed by the sky orbit? Needs numpy, a few seconds."""
import csv, pathlib, numpy as np
H = pathlib.Path(__file__).resolve().parent; rd = lambda n: list(csv.DictReader(open(H / n))); R = rd("spectra_953.csv"); P = rd("predicted_line_split.csv")
col = lambda k: np.array([float(r[k]) if r[k] else np.nan for r in R]); lw = np.log(col("wavelength_nm")); tpl = col("template"); x = (col("wavelength_nm") - 858) / 11
V = [(col(f"f{i}"), col(f"e{i}")) for i in range(1, 24)]; sh = lambda v: np.interp(lw - v / 299792.458, lw, tpl); inner = (lw > lw[8]) & (lw < lw[-9])
def chi(g, split):
    c = 0
    for (f, e), s in zip(V, split):
        k = inner & np.isfinite(f + e) & (e > 0); m = .5 * (sh(g - s / 2) + sh(g + s / 2)); A = (np.column_stack([x ** 0, x, x * x]) * (m / e)[:, None])[k]; y = (f / e)[k]
        c += ((y - A @ np.linalg.lstsq(A, y, rcond=None)[0]) ** 2).sum()
    return c
best = lambda s: min(chi(g, s) for g in np.arange(10, 24.1, .5)); c0 = best(np.zeros(23))
for k in [k for k in P[0] if k.startswith("split")]: print(f"twin on the sky orbit, {k[6:]}: fits better than one star by {c0 - best(np.array([float(r[k]) for r in P])):.1f} in chi-square")
print("same broadening at every date (a rotating single star):", round(max(c0 - best(np.full(23, float(s))) for s in range(4, 25, 2)), 1))
Q = rd("twin_line_comparison.csv"); g = lambda r, k: float(r[k]); print(len(Q), "similar stars:", sum(g(r, "twin_gain") >= 10 for r in Q), "gain 10 or more from doubled lines;", sum(g(r, "twin_gain") >= 10 and g(r, "diff") > 0 for r in Q), "of those prefer the orbit's split to constant broadening")
