"""Look for DSO1025 in five CFHT MegaCam exposures of 9 and 10 September 2013 that its page did not use. Usage:
  python3 precovery2013.py --cache DIR --out DIR
The place is predicted from the page's positions only (2017 to 2021). Writes new_positions.csv, precovery2013.json and maps2013.npz. About 1 minute plus 70 MB of downloads (CADC, MAST)."""
import argparse, json, os, sys, urllib.request, urllib.parse
ap = argparse.ArgumentParser(); ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out"); ap.add_argument("--positions"); A_ = ap.parse_args()
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); C_, O_ = os.path.abspath(A_.cache), os.path.abspath(A_.out); os.makedirs(C_, exist_ok=True); os.makedirs(O_, exist_ok=True)
def get(url, f, data=None):
    f = os.path.join(C_, f)
    if not os.path.exists(f):
        with urllib.request.urlopen(url, data) as u, open(f + ".part", "wb") as o: o.write(u.read())
        os.rename(f + ".part", f)
    return f
os.environ["DE440"] = get("https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp", "de440s.bsp")
from orbit import *
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, median_filter, map_coordinates, maximum_filter, binary_dilation
root = A_.positions or H
while not A_.positions and not os.path.isdir(os.path.join(root, "findings", "code")): root = os.path.dirname(root)
root = root if A_.positions else os.path.join(root, "findings", "code")
# --- orbit from the page's positions
P0 = load("dso1025", root); ep = 2459257.5; m0 = np.array([o[0] for o in P0]); r0, d0, s0 = (np.array([o[k] for o in P0]) for k in (1, 2, 3)); jd, ob = observer(m0, [o[4] for o in P0]); x, cov, *_ = fit(jd, ob, r0, d0, s0, from_elements(39.4085, .22692, 27.1558, 93.8845, 253.688, 51.48536, ep, helio=False), ep)
S = np.vstack([x, np.random.default_rng(4).multivariate_normal(x, cov, 400)])
# exposure: cutout centre for the download, (approximate header pointing error in pixels, found from the stars), zero point per band
EXP = {"1652690": (56.4691448, .46485048, (63, 165)), "1652700": (56.4690562, .46470804, (63, 165)), "1652824": (56.4641816, .45686729, (57, 171)), "1652834": (56.4640983, .45673335, (57, 171)), "1652844": (56.4639864, .45655342, (63, 165))}
ZP = dict(i=25.8, g=26.415, r=25.955); PAGE = dict(i=23.6, g=23.9, r=23.8); SC = .187
GA = json.load(open(get("https://mast.stsci.edu/api/v0/invoke", "gaia2013.json", urllib.parse.urlencode({"request": json.dumps({"service": "Mast.Catalogs.GaiaDR3.Cone", "params": {"ra": 56.466, "dec": .46, "radius": .13}, "format": "json", "pagesize": 5000, "page": 1})}).encode())))["data"]
def gaia(mjd):
    y = (mjd - 57388.)/365.25; G = np.array([[g["ra"], g["dec"], g["pmra"] or 0, g["pmdec"] or 0, g["phot_g_mean_mag"] or 99] for g in GA], float); G = G[(G[:, 4] > 16.5) & (G[:, 4] < 20.8)]
    return np.c_[G[:, 0] + G[:, 2]/3.6e6*y/np.cos(np.radians(G[:, 1])), G[:, 1] + G[:, 3]/3.6e6*y]
def centroid(z, x, y, s):
    """Gaussian-weighted centre; also the squared width of the star."""
    for _ in range(12):
        xi, yi = int(round(x)), int(round(y)); h = 9
        if not (h < xi < z.shape[1] - h - 1 and h < yi < z.shape[0] - h - 1): return None
        c = z[yi-h:yi+h+1, xi-h:xi+h+1]; Y, X = np.mgrid[yi-h:yi+h+1, xi-h:xi+h+1]; b = np.median(np.r_[c[0], c[-1], c[:, 0], c[:, -1]]); W = np.exp(-((X-x)**2 + (Y-y)**2)/2/s**2)*(c - b); t = W.sum()
        if t <= 0: return None
        dx, dy = 2*(W*(X-x)).sum()/t, 2*(W*(Y-y)).sum()/t; x += dx; y += dy
        if abs(dx) + abs(dy) < 1e-3: break
    return x, y, 1/max(1/((W*((X-x)**2 + (Y-y)**2)).sum()/t/2) - 1/s**2, 1e-3)
def prepare(n):
    u = "https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync?" + urllib.parse.urlencode({"ID": f"cadc:CFHT/{n}p.fits.fz", "CIRCLE": "%s %s 0.07" % EXP[n][:2]}); h = fits.open(get(u, n + ".fits")); p = h[0].header; z = h[1].data.astype(float); w = WCS(h[1].header); z[:, :33] = 0   # CCD 2; the first 33 columns are overscan
    t = p["EXPTIME"]; mjd = p["MJD-OBS"] + t/172800; band = p["FILTER"][0]; G = gaia(mjd); P = w.all_world2pix(G, 0)
    b = np.median(z[z > 0]); s = 1.4826*np.median(abs(z[z > 0] - b)); c = gaussian_filter(np.where(z > 0, z - b, 0), 2.); nb = s/(4*np.sqrt(np.pi)); Y, X = np.where((c == maximum_filter(c, 11)) & (c > 12*nb) & (maximum_filter(z, 5) < 55000))
    def basis(q, dg): v = (np.atleast_2d(q) - [700, 1400])/1000; return np.stack([np.ones(len(v)), v[:, 0], v[:, 1]] + ([v[:, 0]**2, v[:, 0]*v[:, 1], v[:, 1]**2] if dg == 2 else []), 1)
    for it, tol in enumerate((14, 6, 3, 2)):
        T = P + np.array(EXP[n][2]) if it == 0 else basis(P, dg)@A; dg = 1 if it < 2 else 2; M = []
        for i, q in enumerate(T):
            d = np.hypot(X - q[0], Y - q[1]); k = d.argmin()
            if d[k] < tol:
                e = centroid(z, float(X[k]), float(Y[k]), 2.)
                if e and np.hypot(e[0] - X[k], e[1] - Y[k]) < 2: M.append((i, *e))
        M = np.array(M); B = basis(P[M[:, 0].astype(int)], dg); k = np.ones(len(M), bool)
        for _ in range(6): A = np.linalg.lstsq(B[k], M[k, 1:3], rcond=None)[0]; r = M[:, 1:3] - B@A; k = np.hypot(*r.T) < max(3*np.sqrt((r[k]**2).sum(1).mean()), .5)
    rms = np.sqrt((r[k]**2).sum(0)/(k.sum() - B.shape[1]))*SC; sg = np.sqrt(np.median(M[k, 3]))
    bad = binary_dilation(z <= 0); zz = np.where(bad, np.nan, z); import warnings; warnings.simplefilter("ignore")
    bc = np.array([[np.nanmedian(zz[a:a+32, c:c+32]) for c in range(0, z.shape[1], 32)] for a in range(0, z.shape[0], 32)]); bc = median_filter(np.where(np.isfinite(bc), bc, np.nanmedian(bc)), 3); yy, xx = np.mgrid[:z.shape[0], :z.shape[1]]
    y = np.where(bad, 0, z - map_coordinates(bc, [(yy - 15.5)/32, (xx - 15.5)/32], order=1, mode="nearest")); den = gaussian_filter((~bad).astype(float), sg/np.sqrt(2)); cv = np.where(den > .5, gaussian_filter(y, sg)/np.maximum(den, .5)*4*np.pi*sg**2, 0); gd = den > .99; md = np.median(cv[gd]); noise = 1.4826*np.median(abs(cv[gd] - md))
    jd, ob = observer(np.array([mjd]), ["568"]); a, d, rr = sky(S, ep, jd, ob); pr = (a[0, 0], d[0, 0]); Cv = np.cov(np.array([(a[0, 1:] - a[0, 0])*np.cos(np.radians(d[0, 0]))*3600, (d[0, 1:] - d[0, 0])*3600])); zp = ZP[band] + 2.5*np.log10(t) - .1*(p["AIRMASS"] - 1); mag = PAGE[band] + 5*np.log10(rr[0, 0]*(rr[0, 0] + .6)/(35.1*35.4))
    return dict(n=n, band=band, mjd=mjd, t=t, z=y, sg=sg, flux=cv - md, sn=np.where(den < .5, 0, (cv - md)/noise*np.sqrt(np.clip(den, .5, 1))), noise=noise, zp=zp, f=lambda ra, de: basis(w.all_world2pix(np.c_[np.ravel(ra), np.ravel(de)], 0), dg)@A, stars=int(k.sum()), rms=rms, pr=pr, C=Cv, mag=mag, expSN=10**(-.4*(mag - zp))/noise)
Q = {n: prepare(n) for n in EXP}; T = list(Q); N1, N2 = T[:2], T[2:]; W = np.array([Q[n]["expSN"] for n in T]); W /= np.sqrt((W**2).sum())
at = lambda M, p: map_coordinates(M, [p[:, 1], p[:, 0]], order=1, mode="constant")
g = np.arange(-2.7, 2.75, .1); X_, Y_ = np.meshgrid(g, g); Ci = np.linalg.inv(Q[T[0]]["C"] + np.eye(2)/36); m = Ci[0, 0]*X_**2 + 2*Ci[0, 1]*X_*Y_ + Ci[1, 1]*Y_**2 < 9; mx, my = X_[m], Y_[m]   # 3-sigma prediction ellipse + 0.5 arcsec
def look(off=(0, 0)):
    """S/N of all exposures in the ellipse, moving with the object, at an offset (arcsec) from it."""
    return np.array([at(Q[n]["sn"], Q[n]["f"](Q[n]["pr"][0] + (off[0] + mx)/3600, Q[n]["pr"][1] + (off[1] + my)/3600)) for n in T])
def other_night(off, e, n_):
    """S/N at the same sky spots on the other night (i and r images); a star or galaxy would still be there."""
    return [float(at(Q[b]["sn"], Q[b]["f"](Q[a]["pr"][0] + (off[0] + e)/3600, Q[a]["pr"][1] + (off[1] + n_)/3600))[0]) for a, b in ((N1[0], N2[1]), (N1[0], N2[2]), (N2[0], N1[0]))]
V = look(); Jn = W@V; k = Jn.argmax(); found = dict(joint_SN=round(float(Jn[k]), 1), each=[round(float(v), 1) for v in V[:, k]], offset_E_N_arcsec=[round(float(mx[k]), 1), round(float(my[k]), 1)], same_spot_other_night=[round(v, 1) for v in other_night((0, 0), mx[k], my[k])])
rng = np.random.default_rng(21); hits = {"joint_SN_7_or_more": 0, "and_2p5_or_more_in_every_exposure": 0, "and_below_3_at_same_spot_on_other_night": 0}; NR = 5000
for _ in range(NR):
    off = (rng.uniform(3, 195), rng.uniform(-225, 215)); v = look(off); j = W@v; q = j.argmax()
    if j[q] >= 7:
        hits["joint_SN_7_or_more"] += 1
        if v[:, q].min() >= 2.5:
            hits["and_2p5_or_more_in_every_exposure"] += 1
            if max(other_night(off, mx[q], my[q])) < 3: hits["and_below_3_at_same_spot_on_other_night"] += 1
rows = []
for n in T:
    q = Q[n]; v = at(q["sn"], q["f"](q["pr"][0] + mx/3600, q["pr"][1] + my/3600)); k = v.argmax(); ra, de = q["pr"][0] + mx[k]/3600, q["pr"][1] + my[k]/3600; p = q["f"](ra, de)[0]; c = centroid(q["z"], p[0], p[1], q["sg"]); B = np.linalg.inv(np.array([q["f"](ra + 1/3600, de)[0] - p, q["f"](ra, de + 1/3600)[0] - p]).T); dv = B@(np.array(c[:2]) - p); ra += dv[0]/3600; de += dv[1]/3600; fl = float(at(q["flux"], q["f"](ra, de))[0]); err = float(np.hypot(q["sg"]*SC/v[k], .03))
    rows.append(dict(exposure=n, mid_mjd_utc=round(q["mjd"], 6), band=q["band"], exptime_s=round(q["t"], 1), ra_deg=round(ra, 6), dec_deg=round(de, 6), err_arcsec=round(err, 3), sn=round(float(v[k]), 1), mag=round(float(q["zp"] - 2.5*np.log10(fl)), 2), mag_err=round(1.086/float(v[k]), 2), expected_mag=round(q["mag"], 2), pred_ra_deg=round(q["pr"][0], 6), pred_dec_deg=round(q["pr"][1], 6), miss_E_arcsec=round((ra - q["pr"][0])*3600, 2), miss_N_arcsec=round((de - q["pr"][1])*3600, 2), stars=q["stars"], star_rms_arcsec=round(float(q["rms"].max()), 3)))
with open(f"{O_}/new_positions.csv", "w") as f: w = csv.DictWriter(f, rows[0]); w.writeheader(); w.writerows(rows)
ax_ = np.sqrt(np.linalg.eigvalsh(Q[T[0]]["C"]))
R = dict(prediction_1sigma_axes_arcsec=[round(float(v), 2) for v in ax_], search_area_arcsec2=round(float(m.sum()*.01), 1), found=found, expected_joint_SN=round(float(np.sqrt(sum(Q[n]["expSN"]**2 for n in T))), 1), random_places=NR, random_hits=hits, exposures=rows)
json.dump(R, open(f"{O_}/precovery2013.json", "w"), indent=1); print(json.dumps({k: v for k, v in R.items() if k != "exposures"}, indent=0)); print(*rows, sep="\n")
# --- small S/N maps for the figure
h = np.arange(-6, 6.01, .1); GX, GY = np.meshgrid(h, h); mp = lambda a, b: at(Q[b]["sn"], Q[b]["f"]((Q[a]["pr"][0] + GX/3600).ravel(), (Q[a]["pr"][1] + GY/3600).ravel())).reshape(GX.shape); I1, R2, I2 = N1[0], N2[1], N2[2]
np.savez_compressed(f"{C_}/maps2013.npz", h=h, C=Q[T[0]]["C"], i1=mp(I1, I1), r2=mp(R2, R2), i2=mp(I2, I2), i1_later=mp(I1, I2), i2_earlier=mp(I2, I1))
