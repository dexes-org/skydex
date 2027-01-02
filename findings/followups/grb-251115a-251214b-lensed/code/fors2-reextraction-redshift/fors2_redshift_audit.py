#!/usr/bin/env python3
"""Re-extract the public VLT/FORS2 spectrum of the GRB 251115A / 251214B galaxy and test its redshift.

Needs numpy, scipy, astropy, matplotlib and gzip. Downloads about 110 MB of public ESO files and one
Redrock template file into --cache, then writes redshift_scan.csv, spectrum.csv, results.json and figure.webp.

  python3 fors2_redshift_audit.py --cache DIR --out DIR

Steps
 1. FORS2: three 920 s wavelength-calibrated 2D frames with the sky still in. At the galaxy's row, fit the sky
    locally (straight line over +-18 rows, |row|>8, other sources masked), extract with a Gaussian profile,
    reject cosmic rays against the other exposures.
 2. Noise: scatter of the same extraction at source-free rows of the same frames.
 3. Redshift: six galaxy types (medians of Redrock archetypes, sorted by 4000 A break) x cubic polynomial.
 4. Controls: the same search on blank rows, and fakes added to the 2D frames before sky subtraction.
 5. Template amplitude at each redshift, on top of a free featureless continuum.
 6. The same on the public X-shooter VIS spectrum of 2025-12-15.
 7. Slit position from the FORS2 acquisition image and the through-slit image.
"""
import argparse, hashlib, json, os, subprocess, urllib.request, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage, optimize, signal
warnings.filterwarnings("ignore")

ESO = "https://dataportal.eso.org/dataPortal/file/"
F2D = ["ADP.2026-05-06T09:59:03.075", "ADP.2026-05-06T09:59:03.077", "ADP.2026-05-06T09:59:03.079"]
F1D = "ADP.2026-05-06T09:59:03.073"
XSH = "ADP.2026-01-19T10:49:15.200"
ACQ, SLITIM = "FORS2.2026-04-23T08:40:10.234", "FORS2.2026-04-23T08:45:29.893"
TPL = ("https://raw.githubusercontent.com/desihub/redrock-templates/"
       "96dc3efbe6fe57e95444c0cbaf06fb4aa49e1ee3/rrtemplate-GALAXY-None-v2.6.fits")
TPL_SHA = "4b723c70d0c4a09cfe213701a85d625778bf7860781aabd5d9c796ce7ce2ee48"

ap = argparse.ArgumentParser()
ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out")
arg = ap.parse_args()
os.makedirs(arg.cache, exist_ok=True); os.makedirs(arg.out, exist_ok=True)
R = {}  # everything quoted in the write-up


def get(url, name):
    p = os.path.join(arg.cache, name)
    if not os.path.exists(p):
        with urllib.request.urlopen(url, timeout=300) as r, open(p + ".part", "wb") as o:
            o.write(r.read())
        os.replace(p + ".part", p)
    return p


def eso(dp):
    p = get(ESO + dp, dp.replace(":", "_"))
    if open(p, "rb").read(2) == b"\x1f\x9d":  # raw frames come as unix .Z
        q = p + ".fits"
        if not os.path.exists(q):
            with open(q, "wb") as o:
                subprocess.run(["gzip", "-dc"], stdin=open(p, "rb"), stdout=o, check=True)
        p = q
    return p


mad = lambda x, ax=None: 1.4826 * np.nanmedian(np.abs(x - np.nanmedian(x, ax, keepdims=True)), ax)

# ---------------------------------------------------------------- 1. FORS2 extraction
CUBE = np.array([np.nan_to_num(fits.getdata(eso(n), 0).astype(float)) for n in F2D])
w = 6101.4 + 2.8 * np.arange(CUBE.shape[2])                     # air wavelength
s2 = (1e4 / w) ** 2
wv = w * (1 + 5.792105e-2 / (238.0185 - s2) + 1.67917e-3 / (57.362 - s2))
fit = (w > 6200) & (w < 8940)
MASKS = [(6860, 6960), (7160, 7340), (7590, 7720), (8120, 8350)]
for a, b in MASKS:
    fit &= ~((w > a) & (w < b))
GAL, HALF, EXCL, SIG = 112, 18, 8, 2.87                         # row, sky window, object mask, profile sigma
ctr = np.poly1d(np.polyfit([6600, 7480, 8600, 9150], [0.907, 0.241, -0.257, -0.713], 1))  # measured trace tilt
yy = np.arange(-HALF, HALF + 1)
PROF = np.exp(-.5 * ((yy[:, None] - ctr(w)) / SIG) ** 2) / np.sqrt(2 * np.pi) / SIG

sel = np.zeros(len(w), bool)
for a, b in ((6350, 6850), (6980, 7200), (7400, 7560), (8050, 8250), (9000, 9300)):
    sel |= (w > a) & (w < b)
stack = np.mean([np.mean(np.clip(d - ndimage.median_filter(d, size=(81, 1), mode="nearest"), -.05, .05)[:, sel], 1)
                 for d in CUBE], 0)
ss = ndimage.gaussian_filter1d(stack, 1.5)
SRC = [112, 277, 273, 437, 750, 840, 853, 901, 909, 940, 954] + [int(i) for i in signal.find_peaks(ss, height=4 * mad(ss))[0]]


def extract(row, cube=CUBE):
    m = np.abs(yy) > EXCL
    for a in SRC:
        if a != row:
            m &= np.abs(yy + row - a) > 6
    X = np.vander(yy / HALF, 2); P = np.linalg.pinv(X[m]); st = cube[:, row - HALF:row + HALF + 1]
    c = np.einsum("ij,kjl->kil", P, st[:, m]); r = st - np.einsum("ij,kjl->kil", X, c)
    sg = 1.4826 * np.median(np.abs(r[:, m]), 1, keepdims=True)
    c = np.einsum("ij,kjl->kil", P, np.where(np.abs(r) > 4 * sg, st - r, st)[:, m])
    r = st - np.einsum("ij,kjl->kil", X, c)
    sg = ndimage.median_filter(1.4826 * np.median(np.abs(r[:, m]), 1), (1, 3))
    good = (np.abs(yy) <= 9)[None, :, None] & (r - np.median(r, 0) < 6 * sg[:, None])
    den = (PROF ** 2 * good).sum(1); f = (PROF * r * good).sum(1) / den; v = sg ** 2 / den
    return (f / v).sum(0) / (1 / v).sum(0), 1 / np.sqrt((1 / v).sum(0))


f, _ = extract(GAL)
cand = [r for r in range(40, 915, 8) if min(abs(r - a) for a in SRC) > 18]
ex = [extract(r) for r in cand]; BF = np.array([e[0] for e in ex])
lev = np.median(BF[:, fit], 1); keep = np.abs(lev - np.median(lev)) < 3 * mad(lev)
BK = np.nan_to_num(BF[keep]); brow = [r for r, k in zip(cand, keep) if k]
formal = np.median(np.array([e[1] for e in ex])[keep], 0)
N = np.maximum(ndimage.median_filter(mad(BK, 0), 3), formal)    # empirical noise
POLY = np.vander((w - 7600) / 1400, 4)
cont = POLY @ np.linalg.lstsq(POLY[fit] / N[fit, None], f[fit] / N[fit], rcond=None)[0]
t = fits.open(eso(F1D))[1].data; arch = np.array(t["FLUX"][0], float)
hp = lambda q: mad((q - ndimage.median_filter(q, 31))[fit])
R["blank_rows"] = len(BK); R["snr_per_pixel"] = np.median((f / N)[fit]); R["noise_over_formal"] = np.median((N / formal)[fit])
R["pixel_scatter_archive_over_this"] = hp(arch) / hp(f); R["flux_ratio_archive_over_this"] = np.nanmedian(arch[fit]) / np.median(f[fit])

# ---------------------------------------------------------------- 2. templates
p = get(TPL, "rrtemplate-GALAXY-None-v2.6.fits")
assert hashlib.sha256(open(p, "rb").read()).hexdigest() == TPL_SHA, "template file differs"
h = fits.open(p); B = h[0].data; AC = np.array(h[1].data, float)
lr = h[0].header["CRVAL1"] + h[0].header["CDELT1"] * np.arange(B.shape[1]); n = B.shape[1] // 10
B1 = B[:, :n * 10].reshape(len(B), n, 10).mean(2).astype(float); l1 = lr[:n * 10].reshape(n, 10).mean(1)
mean = lambda a, b: (AC @ B1[:, (l1 > a) & (l1 < b)]).mean(1)
d4 = mean(4001, 4101) / mean(3851, 3951); ok = (mean(4150, 4250) > 0) & (d4 > .5) & (d4 < 3)
WG = np.arange(6000, 9500, 1.0)


def template(lo, hi, zs):
    s = AC[ok & (d4 > lo) & (d4 < hi)] @ B1
    t = np.median(s / s[:, (l1 > 4150) & (l1 < 4250)].mean(1)[:, None], 0)
    return np.array([np.interp(wv, WG, ndimage.gaussian_filter1d(np.interp(WG, l1 * (1 + z), t), 7600 / 680 / 2.355)) for z in zs])


TYPES = [(1.0, 1.1), (1.1, 1.2), (1.2, 1.35), (1.35, 1.5), (1.5, 1.7), (1.7, 2.1)]
z = np.round(np.arange(0.40, 1.0001, 0.001), 3); M = np.array([template(a, b, z) for a, b in TYPES])
PZ = (z >= .635) & (z <= .769)                                  # parent's photo-z 0.702 +- 0.067
at = lambda v: int(np.argmin(np.abs(z - v)))


def prep(err, mask=fit):
    return mask, err, np.array([np.linalg.qr(M[j][:, mask, None] * POLY[mask] / err[mask][None, :, None])[0] for j in range(6)])


def chi(f, pre):
    k, err, Q = pre; y = f[k] / err[k]
    return y @ y - (np.einsum("jzlk,l->jzk", Q, y) ** 2).sum(-1)


def summ(C):
    c = C.min(0); i = c.argmin(); far = np.abs(z - z[i]) > .01
    return dict(z=z[i], type=TYPES[C[:, i].argmin()], chi2=c[i], runner_up=z[far][c[far].argmin()], d_runner_up=c[far].min() - c[i],
                d_at_0702=c[at(.702)] - c[i], min_d_photoz_range=c[PZ].min() - c[i])


# ---------------------------------------------------------------- 3. FORS2 redshift scan and robustness
pre = prep(N); C = chi(f, pre); c2 = C.min(0); R["fors2"] = dict(summ(C), dof=int(fit.sum()) - 4)
R["robust"] = {lab: summ(chi(f, prep(N, fit & m))) for lab, m in {
    "without <6300 A": w > 6300, "without >8400 A": w < 8400, "without >7600 A": w < 7600, "without <6600 A": w > 6600,
    "without 6380-6480 A": ~((w > 6380) & (w < 6480))}.items()}

# ---------------------------------------------------------------- 4. amplitude over a featureless continuum; false alarms
za = np.round(np.arange(0.30, 1.2001, 0.0005), 4)
AT = {"passive": template(1.7, 3, za), "intermediate": template(1.35, 1.5, za), "starforming": template(0, 1.2, za)}


def scan(f, err):
    """Best chi2 gain from adding one template (amplitude > 0) to a cubic continuum."""
    k = fit; y = f[k] / err[k]; Q = np.linalg.qr(POLY[k] / err[k, None])[0]; g = np.zeros(len(za))
    for T in AT.values():
        T = T[:, k] / err[k]; T = T - (T @ Q) @ Q.T; u = T @ y; g = np.maximum(g, np.where(u > 0, u ** 2 / (T ** 2).sum(1), 0))
    return g


g = scan(f, N); nmax = np.array([scan(x + cont, N).max() for x in BK])
R["false_alarm"] = dict(z=za[g.argmax()], gain=g.max(), blanks_reaching_it=int((nmax >= g.max()).sum()), blanks=len(BK))


def amplitude(f, err, blanks=None):
    out = {}
    for nm, T in AT.items():
        k = fit; Q = np.linalg.qr(POLY[k] / err[k, None])[0]; y = f[k] / err[k]; cf = (Q @ (Q.T @ y)) * err[k]
        T = T[:, k] * (np.median(cf) / np.median(T[:, k], 1))[:, None] / err[k]; T = T - (T @ Q) @ Q.T; d = (T ** 2).sum(1)
        s = 1 / np.sqrt(d)
        if blanks is not None:
            b = (blanks[:, k] / err[k]) @ T.T / d; lo = (b - np.median(b, 0)) <= (T @ y / d - 1)
            j = (za >= .635) & (za <= .769)     # blank rows that would hide a full-strength galaxy this well
            R.setdefault("blanks_hiding_galaxy", {})[nm] = dict(at_0702=int(lo[:, np.argmin(np.abs(za - .702))].sum()), worst_in_range=int(lo[:, j].sum(0).max()))
            s = np.maximum(s, mad((blanks[:, k] / err[k]) @ T.T / d, 0))
        out[nm] = (T @ y / d, s)
    return out


A = amplitude(f, N, BK); pr = (za >= .635) & (za <= .769); ia = lambda v: int(np.argmin(np.abs(za - v)))
R["amplitude_fors2"] = {nm: {str(v): [a[ia(v)], s[ia(v)]] for v in (.6165, .702)} | {"min_sigma_from_1_in_photoz_range": ((1 - a) / s)[pr].min()}
                        for nm, (a, s) in A.items()}

# ---------------------------------------------------------------- 5. fakes in the 2D frames
rng = np.random.default_rng(7); I = []
for r in brow:
    for j in range(6):
        zt = rng.uniform(.45, .95); tm = M[j][at(zt)]
        sp = tm * (POLY @ np.linalg.lstsq(tm[fit, None] * POLY[fit] / N[fit, None], cont[fit] / N[fit], rcond=None)[0])
        cu = np.zeros_like(CUBE); cu[:, r - HALF:r + HALF + 1] = CUBE[:, r - HALF:r + HALF + 1] + PROF * sp
        q = chi(extract(r, cu)[0], pre); c = q.min(0); u = summ(q); I.append((zt, u["z"], u["d_runner_up"], c[at(zt)] - c.min(), r))
I = np.array(I); right = np.abs(I[:, 0] - I[:, 1]) < .005; inr = (I[:, 0] > .635) & (I[:, 0] < .769); hi = I[:, 2] >= 15
R["fakes"] = dict(n=len(I), right=right.mean(), right_if_runner_up_ge15=right[hi].mean(), true_z_in_photoz_range=int(inr.sum()),
                  worst_d_at_true_z=I[:, 3].max(), true_z_penalised_as_much_as_photoz_range=int((I[:, 3] >= R["fors2"]["min_d_photoz_range"]).sum()),
                  same_within_photoz_range=int((inr & (I[:, 3] >= R["fors2"]["min_d_photoz_range"])).sum()),
                  rows_of_those={str(int(r)): int(((I[:, 4] == r) & (I[:, 3] >= R["fors2"]["min_d_photoz_range"])).sum()) for r in brow
                                 if ((I[:, 4] == r) & (I[:, 3] >= R["fors2"]["min_d_photoz_range"])).any()},
                  right_by_row_median=float(np.median([right[I[:, 4] == r].mean() for r in brow])),
                  photoz_range_fakes_landing_within_001_of_best=int((inr & (np.abs(I[:, 1] - R["fors2"]["z"]) < .01)).sum()))

# ---------------------------------------------------------------- 6. X-shooter VIS (afterglow + galaxy, 2025-12-15)
h = fits.open(eso(XSH)); H = h[0].header; d = h[0].data.astype(float); e = h[1].data.astype(float)
lam = 10 * (H["CRVAL1"] + np.arange(d.shape[1]) * H["CDELT1"]); y = H["CRVAL2"] + np.arange(d.shape[0]) * H["CDELT2"]
iv = np.where((h[2].data == 0) & np.isfinite(d) & (e > 0), 1 / e ** 2, 0); nb = d.shape[1] // 14
rb = lambda q: q[:, :nb * 14].reshape(len(y), nb, 14).sum(2)
den = rb(iv); D2 = rb(np.nan_to_num(d) * iv) / den; lb = lam[:nb * 14].reshape(nb, 14).mean(1)


def xext(y0):
    p = np.exp(-.5 * ((y - y0) / (.95 / 2.355)) ** 2); p /= p.sum(); g = np.isfinite(D2)
    q = (p[:, None] * np.nan_to_num(D2)).sum(0) / (p[:, None] ** 2 * g).sum(0); j = np.isfinite(q); return np.interp(w, lb[j], q[j])


xf = xext(-2.35); xb = np.array([xext(v) for v in (-.2, .6)]); q = 1 / np.sqrt(den[np.argmin(np.abs(y + 2.35))]); j = np.isfinite(q)
xe = np.interp(w, lb[j], q[j]); xe *= 1.4826 * np.median(np.abs(xb[:, fit])) / np.median(xe[fit])
q = xf[fit] / xe[fit]; Q = np.linalg.qr(POLY[fit] / xe[fit, None])[0]; xe *= np.sqrt((q @ q - ((Q.T @ q) ** 2).sum()) / fit.sum())
CX = chi(xf, prep(xe)); cx = CX.min(0); R["xshooter"] = dict(summ(CX), d_at_fors2_best=cx[at(R["fors2"]["z"])] - cx.min())
AX = amplitude(xf, xe)
R["amplitude_xshooter"] = {nm: {str(v): [a[ia(v)], s[ia(v)]] for v in (.6165, .702)} for nm, (a, s) in AX.items()}

# ---------------------------------------------------------------- 7. where the slit was
acq = fits.open(eso(ACQ))[0]; W = WCS(acq.header); im = acq.data.astype(float); sl = fits.open(eso(SLITIM))[0].data.astype(float)
sub = im[105:135, 917:947] - np.median(im[80:170, 880:960]); Y, X = np.mgrid[105:135, 917:947]
p = optimize.least_squares(lambda p: (p[0] * np.exp(-.5 * ((X - p[1]) ** 2 + (Y - p[2]) ** 2) / p[3] ** 2) + p[4] - sub).ravel(), [sub.max(), 931, 119, 2, 0]).x
xg, yg = p[1], p[2]; c = sl[115:125, 926:938].mean(0) - np.median(sl); xs = (np.arange(926, 938) * c).sum() / c.sum()


def pa(x0, y0, x1, y1):
    q = W.all_pix2world([[x0, y0], [x1, y1]], 0); dx = (q[1, 0] - q[0, 0]) * np.cos(np.radians(q[0, 1])); dy = q[1, 1] - q[0, 1]
    return np.degrees(np.arctan2(dx, dy)) % 360, 3600 * np.hypot(dx, dy)


PIX = pa(xg, yg, xg, yg + 100)[1] / 100; POS = dict(galaxy=(330.210673, -9.162828), afterglow=(330.210578, -9.162929), image1=(330.210637, -9.162631))
px = {k: W.all_world2pix([v], 0)[0] for k, v in POS.items()}
off = {k: (v - px["galaxy"] + [xg - xs, 0]) * PIX for k, v in px.items()}   # catalogue offsets from the galaxy, hung on its measured centroid
R["slit"] = dict(pa_deg=pa(xg, yg, xg, yg + 100)[0], header_posang=acq.header["HIERARCH ESO ADA POSANG"], pixel=PIX,
                 offset_across_slit={k: abs(v[0]) for k, v in off.items()}, offset_along_slit={k: v[1] for k, v in off.items()},
                 neighbour_check=dict(zip(("pa", "sep"), pa(xg, yg, 969, 105.5))), neighbour_catalogue="PA 298, 10.1 arcsec")

# ---------------------------------------------------------------- output
js = lambda o: {k: js(v) for k, v in o.items()} if isinstance(o, dict) else [js(v) for v in o] if isinstance(o, (list, tuple)) else \
    float("%.4g" % o) if isinstance(o, (float, np.floating)) else int(o) if isinstance(o, np.integer) else o
json.dump(js(R), open(os.path.join(arg.out, "results.json"), "w"), indent=1); print(json.dumps(js(R), indent=1))
np.savetxt(os.path.join(arg.out, "redshift_scan.csv"), np.c_[z, c2 - c2.min(), cx - cx.min()], "%.3f,%.2f,%.2f",
           header="z,dchi2_fors2,dchi2_xshooter", comments="")
bz, b7 = at(R["fors2"]["z"]), at(.702)


def model(i):
    T = M[C[:, i].argmin(), i]; X = T[:, None] * POLY; return X @ np.linalg.lstsq(X[fit] / N[fit, None], f[fit] / N[fit], rcond=None)[0]


m1, m7 = model(bz), model(b7); k = (w > 6150) & (w < 9000)
np.savetxt(os.path.join(arg.out, "spectrum.csv"), np.c_[w, f, N, m1, m7, fit][k], "%.1f,%.5f,%.5f,%.5f,%.5f,%d",
           header="wavelength_air_A,flux_1e-16_cgs,noise,model_best_z,model_z0.702,used_in_fit", comments="")

# ---------------------------------------------------------------- figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 8, "axes.labelsize": 8, "axes.titlesize": 9, "axes.titlelocation": "left", "xtick.labelsize": 7,
                     "ytick.labelsize": 7, "legend.fontsize": 7, "legend.frameon": False, "axes.spines.top": False, "axes.spines.right": False})
BLUE, RED, GREY = "#1f5fa8", "#c2461f", "#6B6B6B"
fig = plt.figure(figsize=(7.2, 5.7), layout="constrained"); gs = fig.add_gridspec(2, 3, height_ratios=[1.1, 1], width_ratios=[1.15, 1.15, 1])
ax = fig.add_subplot(gs[0, :]); nb = 5; n5 = len(w) // nb * nb
b = lambda q: np.nanmean(np.where(fit, q, np.nan)[:n5].reshape(-1, nb), 1)
wb = w[:n5].reshape(-1, nb).mean(1)
ax.errorbar(wb, 100 * b(f), 100 * np.sqrt(b(N ** 2) / nb), fmt="o", ms=2.2, lw=.5, color="0.45", label="FORS2, 14 Å bins")
msk = lambda q: np.where((w > 6200) & (w < 8940), 100 * q, np.nan)
ax.plot(w, msk(m1), color=BLUE, lw=1.6, label="best fit, z = %.3f" % z[bz]); ax.plot(w, msk(m7), color=RED, lw=1.3, ls="--", label="best fit at z = 0.702")
for a, c in MASKS:
    ax.axvspan(a, c, color="0.92", lw=0, label="telluric bands, not fitted" if a == 6860 else None)
ax.set_ylim(0, 6.2); ax.set_xlim(6180, 8960)
for zz, col in ((z[bz], BLUE), (.702, RED)):
    x = 4000 * (1 + zz); ax.annotate("4000 Å break\nif z = %.3f" % zz, (x, 1.35 if zz > .65 else 1.0), (x, .12), ha="center", color=col, fontsize=7, arrowprops=dict(arrowstyle="-", color=col, lw=.8))
ax.set_xlabel("Observed wavelength (Å)"); ax.set_ylabel("Flux (10$^{-18}$ erg s$^{-1}$ cm$^{-2}$ Å$^{-1}$)")
ax.legend(loc="upper left", ncols=2); ax.set_title("a  Galaxy spectrum, re-extracted with local sky subtraction")

ax = fig.add_subplot(gs[1, 0]); ax.axvspan(.635, .769, color="#f3ddd5", lw=0)
ax.plot(z, c2 - c2.min(), color=BLUE, lw=1.1, label="FORS2"); ax.plot(z, cx - cx.min(), color="0.5", lw=.9, ls="--", label="X-shooter"); ax.set_ylim(-8, 320); ax.set_xlim(.4, 1)
ax.text(.702, 272, "photo-z ±1σ", ha="center", fontsize=7, color="#9c3616"); ax.legend(loc="upper left", ncols=2, borderaxespad=0)
ax.set_xlabel("Redshift"); ax.set_ylabel("Δχ² above best fit"); ax.set_title("b  Redshift scan")

ax = fig.add_subplot(gs[1, 1]); ax.axvspan(.635, .769, color="#f3ddd5", lw=0); a, s = A["passive"]; q = (za >= .4) & (za <= 1)
ax.fill_between(za[q], (a - s)[q], (a + s)[q], color=BLUE, alpha=.3, lw=0); ax.plot(za[q], a[q], color=BLUE, lw=1)
ax.axhline(1, color="k", lw=.8, ls="--"); ax.axhline(0, color="0.6", lw=.6); ax.text(.41, 1.05, "pure passive galaxy", fontsize=7); ax.text(.41, -.95, "band: ±1σ from blank sky", fontsize=7, color=BLUE)
ax.set_ylim(-1.05, 1.3); ax.set_xlim(.4, 1); ax.set_xlabel("Redshift"); ax.set_ylabel("Passive-galaxy share of light"); ax.set_title("c  Strength of passive template")

ax = fig.add_subplot(gs[1, 2]); r = 14
cut = im[int(yg) - r:int(yg) + r + 1, int(round(xs)) - r:int(round(xs)) + r + 1]
x0, y0 = (int(round(xs)) - r - .5 - xs) * PIX, (int(yg) - r - .5 - yg) * PIX
ax.imshow(ndimage.gaussian_filter(cut, .6), origin="lower", extent=[x0, x0 + (2 * r + 1) * PIX, y0, y0 + (2 * r + 1) * PIX], cmap="gray_r",
          vmin=np.percentile(cut, 5), vmax=cut.max() * 1.02)
for v in (-.5, .5):
    ax.axvline(v, color=BLUE, lw=1)
for nm, mk, col, tx in (("afterglow", "o", "#e08a00", (1.0, -1.9)), ("image1", "s", "#b0268a", (1.0, 1.6))):
    v = off[nm]; ax.plot(*v, mk, ms=5, mfc="none", mec=col, mew=1.4)
    ax.annotate({"afterglow": "afterglow", "image1": "candidate\nImage 1"}[nm], v, tx, fontsize=7, va="center", arrowprops=dict(arrowstyle="-", lw=.6, shrinkB=4))
ax.text(-.62, 2.2, "1″ slit", color=BLUE, fontsize=7, ha="right", va="center"); L = 2.6; ax.set_xlim(-L, L); ax.set_ylim(-L, L)
ax.set_xlabel("Across slit (″)"); ax.set_ylabel("Along slit, PA +50° (″)"); ax.set_title("d  Measured slit position")
fig.savefig(os.path.join(arg.out, "figure.webp"), dpi=220, pil_kwargs=dict(quality=82, method=6))
