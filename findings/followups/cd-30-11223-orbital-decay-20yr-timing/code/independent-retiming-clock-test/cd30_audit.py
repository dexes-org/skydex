#!/usr/bin/env python3
"""CD-30 11223: re-time the orbit from raw SuperWASP, Gaia DR4 and TESS photometry, re-measure the SuperWASP
clock on EC 10246-2707, and refit the orbital decay under different clock assumptions.
Downloads the archived raw light curves (pinned commit of the parent author's repository) into --cache.
Needs numpy, astropy, matplotlib.   python3 cd30_audit.py --cache cache --out out"""
import argparse, csv, gzip, io, json, os, re, urllib.request, warnings
import numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation
import astropy.units as u
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
warnings.simplefilter("ignore"); p = argparse.ArgumentParser(); p.add_argument("--cache", default="cache"); p.add_argument("--out", default="out"); A = p.parse_args()
os.makedirs(A.cache, exist_ok=True); os.makedirs(A.out, exist_ok=True)
URL = "https://raw.githubusercontent.com/Belzedar94/cd-30-11223-orbital-decay-20yr-timing/accce58a842d65de9eca1a2af6b9fcd572471eef/bundle_p2_v2/data/"
def get(n):
    f = os.path.join(A.cache, n)
    if not os.path.exists(f): urllib.request.urlretrieve(URL + n, f + ".part"); os.replace(f + ".part", f)
    return f
PER, REF, DAY = 0.04897906818, 2459347.839240, 86400.   # period only folds within a season; cycle counts use the same value
SAAO = EarthLocation.from_geodetic(20.81*u.deg, -32.38*u.deg, 1760*u.m); rng = np.random.default_rng(3); MAD = lambda r: 1.4826 * np.median(np.abs(r - np.median(r)))
def hjd_to_bjd(h, c):
    j = h.copy()
    for _ in range(2): j = h - Time(j, format="jd", scale="utc", location=SAAO).light_travel_time(c, "heliocentric", ephemeris="builtin").jd
    t = Time(j, format="jd", scale="utc", location=SAAO); return t.tdb.jd + t.light_travel_time(c, "barycentric", ephemeris="builtin").jd
def wasp(n, c):
    d = fits.open(get(n))[1].data; i = np.array(d["IMAGEID"]); y, e = d["TAMFLUX2"].astype(float), d["TAMFLUX2_ERR"].astype(float); t = hjd_to_bjd(2453005.5 + d["TMID"] / DAY, c)
    g = np.isfinite(y) & (y > 0) & (e > 0) & np.array([s[:3] == "223" for s in i]); return t[g], y[g], e[g], np.array([int(s[3:7]) for s in i])[g]
def design(t, t0, nh=4): ph = 2*np.pi*(t - t0)/PER; return np.column_stack([f(k*ph) for k in range(1, nh+1) for f in (np.cos, np.sin)])
def delay(c): return np.arctan2(-c[3], -c[2]) / (4*np.pi) * PER * DAY      # minimum of the twice-per-orbit wave, s
# ---- 1. epochs
def timing(t, y, e, blk, order, clip):
    """order = polynomial degree removed per night (None: one constant for everything, Gaia). Blocks are resampled for the error."""
    E0 = np.round((np.average(t, weights=1/e**2) - REF)/PER); t0 = REF + E0*PER; w = 1/e
    def project(Z):
        Z = Z.copy()
        for k in ([np.arange(len(t))] if order is None else [np.where(blk == b)[0] for b in np.unique(blk)]):
            x = t[k] - t[k].mean(); n = 0 if order is None else min(order, len(k)//12); Q = np.linalg.qr(np.vander(x/max(np.ptp(x), 1e-9), n+1)*w[k][:, None])[0]; Z[k] -= Q @ (Q.T @ Z[k])
        return Z
    for it in range(8):
        X = project(design(t, t0)*w[:, None]); Y = project(y*w); c = np.linalg.lstsq(X, Y, rcond=None)[0]; r = Y - X@c; s = MAD(r); k = np.abs(r) < clip*s
        if order is None: bad = [b for b in np.unique(blk) if abs(np.median(r[blk == b])) > 4*s]; k &= ~np.isin(blk, bad)   # whole Gaia transits that sit off the curve
        if k.all() or it == 7: break
        t, y, w, blk = t[k], y[k], w[k], blk[k]
    U = np.unique(blk); XX = np.array([X[blk == b].T @ X[blk == b] for b in U]); XY = np.array([X[blk == b].T @ Y[blk == b] for b in U]); q = rng.integers(len(U), size=(1000, len(U)))
    bs = np.array([delay(np.linalg.solve(XX[i].sum(0), XY[i].sum(0))) for i in q]); cv = np.linalg.inv(X.T@X)*r.var(); formal = np.sqrt(cv[3, 3])/abs(c[2])/(4*np.pi)*PER*DAY
    err = [formal, MAD(bs)]; bias = None
    if order == 1:    # SuperWASP: roll each night's residuals, put the known wave back, time it again
        P = np.linalg.pinv(X); ix = [np.where(blk == b)[0] for b in U]; sim = []
        for _ in range(300):
            z = r.copy()
            for k in ix: z[k] = np.roll(r[k], rng.integers(len(k)))*rng.choice([-1, 1])
            sim.append(delay(c + P @ project(z)))
        err.append(np.std(sim)); bias = float(np.mean(sim) - delay(c))
    return dict(cycle=int(E0), t_bjd_tdb=t0 + delay(c)/DAY, err_s=float(max(err)), n=len(t), blocks=len(U), amp_percent=float(100*np.hypot(c[2], c[3])), injection_bias_s=bias)
EP = {}; star = SkyCoord(212.8173*u.deg, -30.8844*u.deg); t, y, e, yr = wasp("cd30_superwasp_1SWASPJ141116.15-305303.7.fits.gz", star)
for Y_ in (2006, 2007, 2008): k = yr == Y_; EP[f"SuperWASP {Y_}"] = timing(t[k], y[k]/np.median(y[k]), e[k]/np.median(y[k]), np.floor(t[k]).astype(int), 1, 4)
num = lambda s: [float(x) if x.strip().lower() not in ("nan", "", "null") else np.nan for x in re.sub(r"[()\[\]]", "", s).split(",")]
G = np.array([(a, b, c, i) for i, r in enumerate(csv.DictReader(io.StringIO(gzip.open(get("cd30_gaia_dr4_epoch_phot_ccd.csv.gz"), "rt").read()))) for a, b, c in zip(num(r["af_obs_time"]), num(r["af_flux"]), num(r["af_flux_error"])) if np.isfinite([a, b, c]).all()])
f = G[:, 1]/np.median(G[:, 1]); EP["Gaia DR4"] = timing(Time(2455197.5 + G[:, 0], format="jd", scale="tcb").tdb.jd, f, np.hypot(G[:, 2]/np.median(G[:, 1]), .003), G[:, 3].astype(int), None, 5)
for s, fn in ((11, "lc"), (38, "fast-lc"), (64, "fast-lc"), (102, "fast-lc")):
    d = fits.open(get(f"cd30_tess_s{s:03d}_{fn}.fits.gz"))[1].data; k = (d["QUALITY"] == 0) & np.isfinite(d["PDCSAP_FLUX"]) & np.isfinite(d["TIME"]); t = d["TIME"][k] + 2457000.; f = d["PDCSAP_FLUX"][k].astype(float); e = d["PDCSAP_FLUX_ERR"][k].astype(float)/np.median(f); f = f/np.median(f); mid = (t[0] + t[-1])/2
    for h, k in (("a", t < mid), ("b", t >= mid)): EP[f"TESS S{s}{h}"] = timing(t[k], f[k], e[k], np.floor(2*t[k]).astype(int), 2, 4)
# ---- 2. SuperWASP clock from EC 10246-2707 (same camera, same seasons) against the Barlow et al. 2013 eclipse times
bt = np.array([float(r["bjd_tdb"]) for r in csv.DictReader(open(get("ctrl_ec10246_barlow2013_eclipse_times.csv")))]); Ec = np.round((bt - 2455680.56216)/0.118507993); pf = np.polyfit(Ec, bt, 1); r = bt - np.polyval(pf, Ec); k = np.abs(r) < 4*MAD(r); pf = np.polyfit(Ec[k], bt[k], 1)
tE, yE, eE, yrE = wasp("ctrl_ec10246_superwasp_1SWASPJ102656.50-272256.7.fits.gz", SkyCoord(156.7354*u.deg, -27.3824*u.deg)); grid = np.arange(-120, 121, 4.)
def control(k, NH=14):
    """Eclipse light curve symmetric about the eclipse (14 cosines); the time shift that fits best."""
    t, y, e = tE[k], yE[k]/np.median(yE[k]), eE[k]/np.median(yE[k]); t0 = np.polyval(pf, np.round((t.mean() - pf[1])/pf[0]))
    def res(s): ph = 2*np.pi*(t - t0 - s/DAY)/pf[0]; X = np.column_stack([np.ones(len(t))] + [np.cos(j*ph) for j in range(1, NH+1)])/e[:, None]; return y/e - X @ np.linalg.lstsq(X, y/e, rcond=None)[0]
    s0 = grid[np.argmin([(res(s)**2).sum() for s in grid])]
    for _ in range(3): r = res(s0); k = np.abs(r) < 4*MAD(r); t, y, e = t[k], y[k], e[k]
    U, inv = np.unique(np.floor(t).astype(int), return_inverse=True); N = np.array([np.bincount(inv, res(s)**2, len(U)) for s in grid])
    def mn(v): i = np.clip(v.argmin(), 3, len(v)-4); q = np.polyfit(grid[i-3:i+4], v[i-3:i+4], 2); return -q[1]/2/q[0]
    return dict(offset_s=float(mn(N.sum(1))), err_s=float(np.std([mn(N[:, rng.integers(len(U), size=len(U))].sum(1)) for _ in range(500)])), n=len(t), nights=len(U))
CT = {"all": control(yrE > 0), **{str(Y_): control(yrE == Y_) for Y_ in (2006, 2007, 2008)}}
# ---- 3. decay rate
names = list(EP); E = np.array([EP[n]["cycle"] for n in names], float); T = np.array([EP[n]["t_bjd_tdb"] - 2455000 for n in names]); S = np.array([EP[n]["err_s"] for n in names]); SW = np.array([n.startswith("Super") for n in names])
def decay(clock=6., mu=0., each=0., drop=(), period=None, future=None):
    k = np.array([not any(n.startswith(d) for d in drop) for n in names]); e, t, s, sw = E[k], T[k] - mu/DAY*SW[k], S[k], SW[k]
    if future is not None: e = np.r_[e, future]; t = np.r_[t, np.zeros(len(future))]; s = np.r_[s, np.full(len(future), .7)]; sw = np.r_[sw, np.zeros(len(future), bool)]
    C = np.diag(s**2 + each**2*sw) + clock**2*np.outer(sw, sw); X = np.c_[np.ones(len(e)), e, e**2]
    if period: X = np.vstack([X, [0, 1, 2*period[2]]]); t = np.r_[t, period[0]]; C = np.pad(C, (0, 1)); C[-1, -1] = (period[1]*DAY)**2
    iC = np.linalg.inv(C/DAY**2); cv = np.linalg.inv(X.T@iC@X); b = cv@X.T@iC@t; r = t - X@b; q = 2/PER
    return dict(pdot_1e12=float(b[2]*q*1e12), err=float(np.sqrt(cv[2, 2])*q*1e12), sigma=float(abs(b[2])/np.sqrt(cv[2, 2])), chi2=float(r@iC@r), dof=len(t)-3), b
c = CT["all"]; ce = float(np.hypot(c["err_s"], 3.))   # 3 s added for the reference ephemeris and method
GEIER = (0.0489790724, 1.8e-9, (2454838.0 - REF)/PER)  # Geier et al. 2013 Table 1 period; baseline midpoint ~2009.0
cases = {"SuperWASP clock perfect": decay(0), "Shared 6 s clock error (the finding's choice)": decay(6), "Shared 10 s clock error": decay(10), "Clock set by my EC 10246-2707 offset": decay(ce, c["offset_s"]),
         "Same, plus 5 s of scatter per season": decay(ce, c["offset_s"], 5.), "Clock set by Lohr+2014 EC 10246-2707 offset, 11.9 +- 4.2 s": decay(4.2, 11.9), "SuperWASP clock offset free": decay(1e5), "Geier+2013 period + Gaia + TESS": decay(0, drop=("Super",), period=GEIER),
         "Gaia + TESS": decay(0, drop=("Super",)), "TESS only": decay(0, drop=("Super", "Gaia")), **{f"6 s, without {d}": decay(6, drop=(d,)) for d in ("SuperWASP 2006", "SuperWASP 2007", "SuperWASP 2008", "TESS S11", "TESS S102")}}
mus = np.arange(-60, 41, 1.); pm = np.array([decay(0, m)[0]["pdot_1e12"] for m in mus]); pe = decay(0)[0]["err"]; zero = float(np.interp(0, -pm[::1], mus)) if pm[0] > pm[-1] else float(np.interp(0, pm, mus))
yrs = np.arange(2027, 2045, .25); fe = [decay(1e5, future=[((y_ - 2000)*365.25 + 2451544.5 - REF)/PER])[0]["err"] for y_ in yrs]; best = abs(cases["Shared 6 s clock error (the finding's choice)"][0]["pdot_1e12"]); clockfree = float(yrs[np.argmax(best/np.array(fe) > 5)])
R = dict(epochs=EP, clock_control_EC10246=CT, clock_prior_s=[c["offset_s"], ce], decay={k: v[0] for k, v in cases.items()}, superwasp_offset_that_gives_no_decay_s=zero, year_when_one_more_TESS_half_sector_gives_5_sigma_with_free_clock=clockfree)
json.dump(R, open(f"{A.out}/results.json", "w"), indent=1)
b = cases["Shared 6 s clock error (the finding's choice)"][1]; tangent = b[0] + b[1]*E; oc = (T - tangent)*DAY; year = 2000 + (T + 2455000 - 2451544.5)/365.25
with open(f"{A.out}/epochs.csv", "w") as f:
    f.write("epoch,year,cycle,t_bjd_tdb,err_s,oc_s\n"); [f.write(f"{n},{yy:.3f},{int(a)},{EP[n]['t_bjd_tdb']:.7f},{s:.2f},{o:.2f}\n") for n, yy, a, s, o in zip(names, year, E, S, oc)]
for n, yy, o in zip(names, year, oc): print(f"{n:15s} {yy:.2f} {EP[n]['t_bjd_tdb']:.7f} +- {EP[n]['err_s']:.2f} s  O-C {o:+.1f}  n={EP[n]['n']} amp {EP[n]['amp_percent']:.2f}% bias {EP[n]['injection_bias_s']}")
for k, v in CT.items(): print("clock", k, v)
for k, (v, _) in cases.items(): print(f"{k:62s} {v['pdot_1e12']:+.3f} +- {v['err']:.3f}  {v['sigma']:.1f} sigma  chi2 {v['chi2']:.1f}/{v['dof']}")
print("offset that gives zero decay", zero, "clock-free 5 sigma", clockfree)
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 200}); fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.2), layout="constrained")
ee = np.linspace(-125000, 45000, 300); ax[0].plot(2000 + (REF + ee*PER - 2451544.5)/365.25, b[2]*ee**2*DAY, color="#C2410C", lw=1, label="Steady decay, fitted"); ax[0].axhline(0, color="#888888", lw=.8, ls=":", label="Constant period (2021 value)")
for m, k, mk in (("SuperWASP", SW, "s"), ("Gaia DR4", np.array([n.startswith("Gaia") for n in names]), "D"), ("TESS", np.array([n.startswith("TESS") for n in names]), "o")): ax[0].errorbar(year[k], oc[k], S[k], fmt=mk, ms=4, lw=1, label=m, color={"s": "#1D4ED8", "D": "#15803D", "o": "#111111"}[mk])
ax[0].set(xlabel="Year", ylabel="Arrival time minus constant period (s)", ylim=(-48, 30)); ax[0].legend(frameon=False, fontsize=7, loc="upper left", ncols=2); ax[0].set_title("a  My re-timed epochs", loc="left", fontsize=8)
ax[1].fill_between(mus, pm - pe, pm + pe, color="#C2410C", alpha=.25, lw=0); ax[1].plot(mus, pm, color="#C2410C", lw=1, label="Decay rate from all data"); q = cases["SuperWASP clock offset free"][0]
ax[1].axhspan(q["pdot_1e12"] - q["err"], q["pdot_1e12"] + q["err"], color="#DDDDDD", zorder=0, label="Clock offset left free"); ax[1].axhline(0, color="#888888", lw=.8, ls=":")
for (k, v), yy in zip(CT.items(), (-2.65, -2.9, -3.15, -3.4)): ax[1].errorbar(v["offset_s"], yy, xerr=v["err_s"], fmt="s" if k == "all" else "o", ms=4, lw=1, color="#1D4ED8"); ax[1].text(-59, yy, "Control star, " + ("2006-08" if k == "all" else k), fontsize=7, va="center")
ax[1].set(xlabel="Assumed SuperWASP clock offset (s, positive = late)", ylabel="Orbital period derivative (10⁻¹² s/s)", ylim=(-3.6, 1.4), xlim=(-62, 42)); ax[1].legend(frameon=False, fontsize=7, loc="upper right"); ax[1].set_title("b  What the SuperWASP clock does to the result", loc="left", fontsize=8)
fig.savefig(f"{A.out}/figure.png"); plt.close(fig)
