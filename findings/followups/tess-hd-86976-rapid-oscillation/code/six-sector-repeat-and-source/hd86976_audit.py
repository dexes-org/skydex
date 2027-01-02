#!/usr/bin/env python3
"""HD 86976: does the 1170 uHz signal repeat in TESS sectors 62, 63, 89, 90, is it one steady
frequency, and which star does it come from? Downloads public MAST data into --cache (about 330 MB).
Needs numpy, scipy, astropy, matplotlib.   python3 hd86976_audit.py --cache cache --out out"""
import argparse, csv, glob, json, os, urllib.request, zipfile
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
p = argparse.ArgumentParser(); p.add_argument("--cache", default="cache"); p.add_argument("--out", default="out")
p.add_argument("--neighbours", default="findings/code/tess-hd-86976-rapid-oscillation/data/neighbours.csv")
p.add_argument("--sims", type=int, default=200); A = p.parse_args(); os.makedirs(A.cache, exist_ok=True); os.makedirs(A.out, exist_ok=True)
RA, DEC, TIC = 150.26533535958936, -40.866318449228864, "0000000286760054"
API = "https://mast.stsci.edu/api/v0.1/Download/file/?uri=mast:"
hl = lambda k, s: {"qlp": f"HLSP/qlp/s{s:04d}/0000/0002/8676/0054/hlsp_qlp_tess_ffi_s{s:04d}-{TIC}_tess_v01_llc.fits",
                   "spoc": f"HLSP/tess-spoc/s{s:04d}/target/0000/0002/8676/0054/hlsp_tess-spoc_tess_phot_{TIC}-s{s:04d}_tess_v1_lc.fits"}[k]
# (sector, product, MAST path, flux column, exposure s, role)
SETS = [(36, "SPOC 120 s", f"TESS/product/tess2021065132309-s0036-{TIC}-0207-s_lc.fits", "PDCSAP_FLUX", 120),
        (62, "TESS-SPOC 200 s", hl("spoc", 62), "PDCSAP_FLUX", 200), (62, "QLP 200 s", hl("qlp", 62), "SAP_FLUX", 200),
        (63, "TESS-SPOC 200 s", hl("spoc", 63), "PDCSAP_FLUX", 200), (63, "QLP 200 s", hl("qlp", 63), "SAP_FLUX", 200),
        (89, "QLP 200 s", hl("qlp", 89), "SAP_FLUX", 200), (90, "QLP 200 s", hl("qlp", 90), "SAP_FLUX", 200),
        (99, "SPOC 120 s", f"TESS/product/tess2026005125623-s0099-{TIC}-0300-s_lc.fits", "PDCSAP_FLUX", 120)]
USE = [(36, "SPOC 120 s"), (62, "QLP 200 s"), (63, "QLP 200 s"), (89, "QLP 200 s"), (90, "QLP 200 s"), (99, "SPOC 120 s")]
def get(url, name):
    f = os.path.join(A.cache, name)
    if not os.path.exists(f):
        urllib.request.urlretrieve(url, f + ".part"); os.replace(f + ".part", f)
    return f
def clean(t, y, win=.25):
    """Segmented running-median + Gaussian high-pass (0.25 d), 5 sigma clip, ppm."""
    dt = np.median(np.diff(t)); y = y / np.median(y); O, T = [], []
    for s in np.split(np.arange(len(t)), np.where(np.diff(t) > .15)[0] + 1):
        if len(s) * dt < .5: continue
        n = int(win / dt) | 1; x = y[s]; b = ndimage.median_filter(x, n, mode="nearest"); r = x - b
        m = np.abs(r) < 5 * 1.4826 * np.median(np.abs(r)); b = ndimage.gaussian_filter1d(np.where(m, x, b), n / 4, mode="nearest")
        e = int(.05 / dt); m[:e] = m[-e:] = False; T.append(t[s][m]); O.append((x / b - 1)[m])
    T, o = np.concatenate(T), np.concatenate(O); k = np.abs(o) < 5 * 1.4826 * np.median(np.abs(o)); return T[k], (o[k] - o[k].mean()) * 1e6
def spec(t, y, f):
    z = np.empty(len(f), complex)
    for i in range(0, len(f), 100): z[i:i+100] = 2 / len(t) * (np.exp(-2j * np.pi * np.outer(f[i:i+100] * .0864, t - t.mean())) @ y)
    return z
R = {"repeat_test": []}; LC = {}; SP = {}; F = np.arange(1000, 1340, .05)
# 1. Repeat test, rule fixed before sectors 62-90 were opened: maximum within 1170.1+-0.35 uHz beaten by <1% of equal windows
for s, lab, path, col, ex in SETS:
    d = fits.open(get(API + path, os.path.basename(path)))[1].data; t, y = np.array(d["TIME"], float), np.array(d[col], float)
    g = np.isfinite(t) & np.isfinite(y) & (y != 0) & (np.array(d["QUALITY"]) == 0); t, y = clean(t[g], y[g]); LC[s, lab] = (t, y)
    a = np.abs(spec(t, y, F)); SP[s, lab] = a; w = np.abs(F - 1170.1) < .36; far = np.abs(F - 1170.1) > 3
    win = ndimage.maximum_filter1d(a, 15)[far][::14]; mx = a[w].max()
    R["repeat_test"].append(dict(sector=s, product=lab, n=len(t), noise_ppm=round(float(np.sqrt(np.mean(a[far]**2) / 2)), 2), peak_ppm=round(float(mx), 1),
        peak_uHz=round(float(F[w][a[w].argmax()]), 2), control_windows_as_high=int((win >= mx).sum()), control_windows=len(win)))
    print(R["repeat_test"][-1])
# 2. Frequency and amplitude per sector; one frequency with free phases; one steady sinusoid
P0 = 854.6; T0 = 3200.; EX = {(s, l): e for s, l, _, _, e in SETS}; TW, Y = [], []
for k in USE:
    t, y = LC[k]; y = y / np.sinc(EX[k] / P0); TW.append((t, 1 / np.var(y))); Y.append(y)
DG = np.arange(1169.6, 1170.6, .002)
KERN = {id(t): np.exp(-2j * np.pi * .0864 * np.outer(DG, t - t.mean())) for t, _ in TW}   # kept in memory: reused by every simulation
def cs(t, w, y): return w * (KERN[id(t)] @ y)
def tests(Ys):
    Z = [cs(t, w, y) for (t, w), y in zip(TW, Ys)]; G = np.array([2 * np.abs(z)**2 / (w * len(t)) for z, (t, w) in zip(Z, TW)])
    fg = np.arange(1169.8, 1170.4, .0001); num = sum((np.interp(fg, DG, z.real) + 1j * np.interp(fg, DG, z.imag)) * np.exp(-2j * np.pi * fg * .0864 * (t.mean() - T0)) for z, (t, w) in zip(Z, TW))
    c = 2 * np.abs(num)**2 / sum(w * len(t) for t, w in TW); return Z, G, fg[c.argmax()], c.max()
Z, G, fc, gc = tests(Y); tot = G.sum(0); i = tot.argmax(); ok = DG[tot > tot.max() - 1]; rows = []
for (s, l), g, z, (t, w) in zip(USE, G, Z, TW):
    k = g.argmax(); q = DG[g > g.max() - 1]; rows.append(dict(sector=s, product=l, mid_BTJD=round(float(t.mean()), 2), year=round(float(2000 + (t.mean() + 2457000 - 2451544.5) / 365.25), 3), f_uHz=round(float(DG[k]), 3), f_err=round(float(np.ptp(q) / 2), 3),
        amp_ppm=round(float(2 * abs(z[k]) / (w * len(t))), 1), amp_err=round(float(np.sqrt(2 / (w * len(t)))), 1)))
    print(rows[-1])
fs, sf, am, sa = (np.array([r[k] for r in rows]) for k in ("f_uHz", "f_err", "amp_ppm", "amp_err")); wf = np.average(fs, weights=sf**-2); wa = np.average(am, weights=sa**-2)
rng = np.random.default_rng(1); loss = []
for _ in range(A.sims):
    f, ph = rng.uniform(1170, 1170.15), rng.uniform(0, 2 * np.pi)
    _, g, _, c = tests([wa * np.cos(2 * np.pi * f * .0864 * (t - T0) + ph) + rng.normal(size=len(t)) / np.sqrt(w) for t, w in TW]); loss.append(g.sum(0).max() - c)
far = np.arange(1000, 1340, .1); far = far[np.abs(far - 1170.1) > 2]; H = sum(len(LC[k][0]) / 2 / np.var(LC[k][1]) * np.abs(spec(*LC[k], far))**2 for k in USE)
FROT = 1e6 / 86400 / 3.9805; side = {}
for m in (-2, -1, 1, 2):
    a = np.array([np.abs(spec(*LC[k], np.arange(1170.076 + m * FROT - .15, 1170.076 + m * FROT + .16, .05))) / np.sinc(EX[k] / P0) for k in USE]); side[m] = round(float(np.sqrt((a**2).mean(0).max())), 1)
R["six_sectors"] = dict(rows=rows, common_f_uHz=round(float(DG[i]), 3), common_f_range=[round(float(ok.min()), 3), round(float(ok.max()), 3)], summed_chi2_gain=round(float(tot[i]), 1),
    highest_elsewhere_1000_1340=round(float(H.max()), 1), mean_amp_ppm=round(float(wa), 1), mean_amp_err=round(float((sa**-2.).sum()**-.5), 1), amp_chi2=round(float((((am - wa) / sa)**2).sum()), 1),
    f_chi2=round(float((((fs - wf) / sf)**2).sum()), 1), dof=5, rms_sideband_ppm=side)
R["steady_test"] = dict(chi2_lost_by_one_steady_sinusoid=round(float(tot[i] - gc), 1), simulated_median=round(float(np.median(loss)), 1), simulated_max=round(float(max(loss)), 1), n_sims=A.sims)
def phase(k, t0, f=1170.076): t, y = LC[k]; return np.angle((y * np.exp(-2j * np.pi * f * .0864 * (t - t0))).sum()) / 2 / np.pi
R["steady_test"]["phase_QLP_minus_TESS-SPOC_cycles"] = {s: round(float((phase((s, "QLP 200 s"), LC[s, "QLP 200 s"][0].mean()) - phase((s, "TESS-SPOC 200 s"), LC[s, "QLP 200 s"][0].mean()) + .5) % 1 - .5), 3) for s in (62, 63)}
print(R["six_sectors"], R["steady_test"])
# 3. Position: fit star image + its two gradients to the pixels at 1170.07 uHz; errors from 332 other frequencies
ctrl = np.r_[np.arange(1000, 1166, 1.), np.arange(1174, 1340, 1.)]; pos = []; IV = np.zeros((2, 2)); V = np.zeros(2)
def detrend(t, X, win=.25):
    o = np.full_like(X, np.nan); seg = np.r_[0, np.where(np.diff(t) > .1)[0] + 1, len(t)]
    for a, b in zip(seg[:-1], seg[1:]):
        if b - a < 60: continue
        n = max(2, int((t[b-1] - t[a]) / win) + 1); e = np.linspace(t[a], t[b-1] + 1e-6, n + 1); j = np.digitize(t[a:b], e) - 1; c = (e[1:] + e[:-1]) / 2
        med = np.array([np.median(X[a:b][j == k], 0) if (j == k).sum() > 5 else np.full(X.shape[1], np.nan) for k in range(n)]); g = np.isfinite(med[:, 0])
        if g.sum() > 1:
            for q in range(X.shape[1]): o[a:b, q] = X[a:b, q] - np.interp(t[a:b], c[g], med[g, q])
    return o
for s in (62, 63, 89, 90, 99):
    zf = get(f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={RA}&dec={DEC}&y=11&x=11&units=px&sector={s}", f"cut_s{s}.zip")
    with zipfile.ZipFile(zf) as z: n = [q for q in z.namelist() if q.endswith(".fits")][0]; h = fits.open(z.open(n))
    d = h[1].data; w = WCS(h[2].header); px, py = (float(v) for v in w.all_world2pix(RA, DEC, 0)); g = (d["QUALITY"] == 0) & np.isfinite(d["TIME"])
    t = d["TIME"][g].astype(float); X = d["FLUX"][g].astype(float); ny, nx = X.shape[1:]; X = X.reshape(len(t), -1); g = np.isfinite(X).all(1) & (X.sum(1) > 0); t, X = t[g], X[g]
    bg = np.median(X[:, np.argsort(np.median(X, 0))[:20]], 1); g = bg < np.median(bg) + 6 * 1.48 * np.median(abs(bg - np.median(bg))); t, X = t[g], X[g] - bg[g][:, None]
    D = detrend(t, X); g = np.isfinite(D).all(1); t, D, X = t[g], D[g], X[g]; yy, xx = np.mgrid[:ny, :nx]; m = np.hypot(xx - px, yy - py) < 3.6
    T = np.median(X, 0).reshape(ny, nx); Ty, Tx = np.gradient(T); W = 1 / np.sqrt(np.maximum(T, 0) + 200)[m]
    S = (D[:, m.ravel()] * W) @ np.linalg.pinv(np.c_[T[m], Tx[m], Ty[m]] * W[:, None]).T; g = np.ones(len(t), bool)
    for c in range(3): z = S[:, c] - np.median(S[:, c]); g &= np.abs(z) < 5 * 1.48 * np.median(abs(z))
    t, S = t[g], S[g]; C = lambda f: 2 * (S * np.exp(-2j * np.pi * f * .0864 * (t - t.mean()))[:, None]).mean(0)
    c0 = C(1170.07); sg = np.sqrt((np.abs([C(f) for f in ctrl])**2).mean(0) / 2); dp = -(c0[1:] * np.conj(c0[0])).real / abs(c0[0])**2
    r0, rx, ry = (np.array(w.all_pix2world(px + a, py + b, 0)) for a, b in ((0, 0), (1, 0), (0, 1))); cd = np.cos(np.radians(DEC))
    J = 3600 * np.array([[(rx - r0)[0] * cd, (ry - r0)[0] * cd], [(rx - r0)[1], (ry - r0)[1]]]); o = J @ dp; cov = J @ np.diag((sg[1:] / abs(c0[0]))**2) @ J.T
    IV += np.linalg.inv(cov); V += np.linalg.inv(cov) @ o; pos.append(dict(sector=s, east=round(float(o[0]), 1), north=round(float(o[1]), 1), east_err=round(float(cov[0, 0]**.5), 1), north_err=round(float(cov[1, 1]**.5), 1)))
    print(pos[-1])
CV = np.linalg.inv(IV); mu = CV @ V; seen = {}
for r in csv.DictReader(open(A.neighbours)):
    q = np.array([(float(r["ra"]) - RA) * 3600 * np.cos(np.radians(DEC)), (float(r["dec"]) - DEC) * 3600]); gm = float(r["phot_g_mean_mag"]); need = wa * 1e-4 * 10**(.4 * (gm - 8.38861))
    seen[r["source_id"]] = dict(gaia=r["source_id"], G=round(gm, 2), bp_rp=r["bp_rp"][:5], sep=round(float(np.hypot(*q)), 1), east=round(float(q[0]), 1), north=round(float(q[1]), 1), amplitude_needed_percent=round(float(need), 1) if gm > 9 else 0.0034, chi2=round(float((q - mu) @ IV @ (q - mu)), 1))
N = sorted(seen.values(), key=lambda r: r["sep"]); L99 = 9.21
R["position"] = dict(per_sector=pos, east=round(float(mu[0]), 1), north=round(float(mu[1]), 1), east_err=round(float(CV[0, 0]**.5), 1), north_err=round(float(CV[1, 1]**.5), 1), chi2_target=N[0]["chi2"],
    allowed_99pct_and_below_100pct_amplitude=[r for r in N if r["chi2"] < L99 and r["amplitude_needed_percent"] < 100], gaia_sources=len(N)); print(json.dumps(R["position"], indent=0))
json.dump(R, open(f"{A.out}/results.json", "w"), indent=1)
with open(f"{A.out}/sectors.csv", "w", newline="") as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
# Figure
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 200}); fig, ax = plt.subplots(1, 3, figsize=(7.2, 3.5), layout="constrained", width_ratios=[1.15, 1, 1])
new = {62, 63, 89, 90}; zf = np.arange(1155, 1185, .03)
for j, k in enumerate(USE):
    ax[0].plot(zf, np.abs(spec(*LC[k], zf)) + 45 * (5 - j), lw=.7, color="#C2410C" if k[0] in new else "#555555"); ax[0].text(1155.3, 45 * (5 - j) + 27, f"Sector {k[0]}" + (" (new)" if k[0] in new else ""), fontsize=7)
ax[0].set(xlabel="Frequency (µHz)", ylabel="Amplitude (ppm), offset by 45 per sector", xlim=(1155, 1185), ylim=(-3, 275)); ax[0].set_title("a  Spectra around 1170 µHz", loc="left", fontsize=8)
yr = 2000 + (np.array([r["mid_BTJD"] for r in rows]) + 2457000 - 2451544.5) / 365.25
for j, r in enumerate(rows): ax[1].errorbar(yr[j], r["f_uHz"], r["f_err"], fmt="o" if r["sector"] in new else "s", ms=4, lw=1, color="#C2410C" if r["sector"] in new else "#555555", label={62: "Sectors 62, 63, 89, 90 (new)", 36: "Sectors 36, 99"}.get(r["sector"]))
ax[1].axhspan(*R["six_sectors"]["common_f_range"], color="#DDDDDD", zorder=0); ax[1].set(xlabel="Year", ylabel="Fitted frequency (µHz)", ylim=(1169.88, 1170.34)); ax[1].ticklabel_format(useOffset=False); ax[1].legend(frameon=False, fontsize=7, loc="upper left"); ax[1].set_title("b  Frequency by sector", loc="left", fontsize=8)
th = np.linspace(0, 2 * np.pi, 200); ev, U = np.linalg.eigh(CV)
for q, ls in ((2.30, "-"), (L99, "--")): e = mu[:, None] + U @ (np.sqrt(ev * q)[:, None] * np.array([np.cos(th), np.sin(th)])); ax[2].plot(e[0], e[1], ls, color="#C2410C", lw=1, label="Signal position, " + ("68%" if q < 3 else "99%"))
for r in N[1:]: ax[2].plot(r["east"], r["north"], "o", ms=max(1.5, 7 - (r["G"] - 14.5) * 1.2), mfc="#1D4ED8" if r["chi2"] < L99 and r["amplitude_needed_percent"] < 100 else "none", mec="#1D4ED8" if r["chi2"] < L99 and r["amplitude_needed_percent"] < 100 else "#888888", mew=.7)
ax[2].plot([], [], "o", ms=4, color="#1D4ED8", label="Neighbor not excluded"); ax[2].plot([], [], "o", ms=4, mfc="none", mec="#888888", label="Neighbor excluded"); ax[2].plot(0, 0, "k*", ms=9, label="HD 86976")
ax[2].set(xlim=(62, -62), ylim=(-62, 110), xlabel="East offset (arcsec)", ylabel="North offset (arcsec)", aspect="equal"); ax[2].legend(frameon=False, fontsize=7, loc="upper left"); ax[2].set_title("c  Source position", loc="left", fontsize=8)
fig.savefig(f"{A.out}/figure.png"); plt.close(fig)
