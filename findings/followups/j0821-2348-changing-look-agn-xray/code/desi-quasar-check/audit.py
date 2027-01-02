"""Recompute the numbers in this follow-up from the attached tables. Needs numpy. Run from anywhere."""
import csv
from math import exp
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
rows = lambda n: list(csv.DictReader((HERE / n).open()))

# 1. DESI spectrum: brightness on 2021-11-03, in AB magnitudes
s = np.array([[float(x) for x in r.values()] for r in rows("desi_spectrum.csv")])
w, f = s[:, 0], s[:, 1]
for band, a, b in (("g", 4000, 5480), ("r", 5620, 6890)):
    m = (w > a) & (w < b)
    print(f"DESI {band} = {-2.5*np.log10(np.sum(f[m]*w[m])/np.sum(1/w[m])/2.998e18*1e-17)-48.6:.2f}")

# 2. [O III] against other quasars: first row is J0821, the rest are comparison quasars
c = rows("narrow_line_comparison.csv")
L, O, F, E = (np.array([float(r[k]) for r in c]) for k in ("logL5100", "logLoiii", "f5100", "f_oiii"))
p = np.polyfit(L[1:], O[1:], 1)
res = O[1:] - np.polyval(p, L[1:])
print(f"{len(res)} comparison quasars, scatter {res.std():.2f} dex")
# Faint continuum at 5100 A rest frame: Pan-STARRS z = 19.97 less the [O III] light, and y = 20.02
flam = lambda m, lam: 10 ** (-0.4 * (m + 48.6)) * 2.998e18 / lam**2 * 1e17
oiii_obs = E[0] * 1.70123 * (1 + 1 / 2.98)
fz, fy = flam(19.97, 8668) - oiii_obs / 1030, flam(20.02, 9613)
faint = max(fz, fy)
print(f"faint continuum {fz:.2f} (z), {fy:.2f} (y); now {F[0]:.2f}: {F[0]/faint:.1f} times brighter")
for name, l in (("now", L[0]), ("faint level", L[0] + np.log10(faint / F[0]))):
    d = O[0] - np.polyval(p, l)
    print(f"[O III] for the {name}: {10**d:.1f} times the average, {d/res.std():+.1f} sigma, matched by {(res >= d).sum()} of {len(res)}")
    k = abs(L[1:] - l) < 0.15
    print(f"   quasars of that luminosity: {k.sum()}, with as much [O III]: {(O[1:][k] >= O[0]).sum()}")

# 3. Swift X-ray counts, 0.3 to 10 keV
q = rows("swift_counts.csv")
for r in q + [dict(obsid="all four", counts_in_35arcsec=sum(int(r["counts_in_35arcsec"]) for r in q), expected_background=sum(float(r["expected_background"]) for r in q))]:
    n, b, t, tail = int(r["counts_in_35arcsec"]), float(r["expected_background"]), 1.0, 0.0
    for k in range(1, n + 200):
        t *= b / k
        tail += t if k >= n else 0
    print(f"Swift {r['obsid']}: {n} counts, {b:.1f} expected by chance, probability {tail*exp(-b):.0e}")

# 4. Old plates put on the Sloan scale: linear fit in plate magnitude and g - r, clipped
P = rows("plate_neighbours.csv")
for plate in dict.fromkeys(r["plate"] for r in P):
    R = [r for r in P if r["plate"] == plate]
    me = next(float(r["plate_mag"]) for r in R if r["role"] == "target")
    band = R[0]["sdss_band"]
    A = np.array([[float(r["plate_mag"]), float(r["sdss_g"]), float(r["sdss_r"])] for r in R if r["role"] != "target"])
    ref, color = (A[:, 1] if band == "g" else A[:, 2]), A[:, 1] - A[:, 2]
    M = np.c_[np.ones(len(A)), A[:, 0] - me, color - 0.19]
    near = abs(A[:, 0] - me) < 1.2
    k = near
    for _ in range(15):
        q = np.linalg.lstsq(M[k], ref[k], rcond=None)[0]
        d = ref - M @ q
        sc = 1.4826 * np.median(abs(d[k]))
        k = near & (abs(d) < 3.5 * sc)
    sloan = 21.08 if band == "g" else 20.90
    print(f"{plate}: {band} = {q[0]:.2f} +- {sc:.2f}; Sloan {sloan:.2f}; neighbours misjudged by that much: {(d[near] >= sloan - q[0]).sum()} of {near.sum()}")

# 5. Infrared color of DESI galaxies at 0.65 < z < 0.75
g = np.array([float(r["W1_minus_W2_vega"]) for r in rows("galaxy_infrared_colors.csv")])
print(f"{len(g)} galaxies at this redshift: median W1-W2 = {np.median(g):.2f}, as red as J0821 (1.00): {(g >= 1).sum()}")
