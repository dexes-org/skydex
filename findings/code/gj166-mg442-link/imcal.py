"""Empirical DECam PSF and affine calibration against Gaia DR3."""

from geom import *
import json, io, sys, warnings, hashlib
from astropy.io import fits
from astropy.wcs import WCS, FITSFixedWarning
from scipy.ndimage import distance_transform_edt, map_coordinates
from scipy.optimize import least_squares
from scipy.spatial import cKDTree

warnings.simplefilter("ignore", category=FITSFixedWarning)


def cent(img, x, y, fw):
    n = 10
    m = int(np.round(x))
    o = int(np.round(y))
    if min(m, o, img.shape[0] - o, img.shape[1] - m) <= n:
        return [np.nan] * 7
    p = img[o - n : o + n + 1, m - n : m + n + 1].astype(float)
    X, Y = np.meshgrid(np.arange(m - n, m + n + 1) - x, np.arange(o - n, o + n + 1) - y)
    p -= np.nanmedian(p)
    err = 1.4826 * np.nanmedian(abs(p))
    if not np.isfinite(p).all() or err == 0:
        return [np.nan] * 7
    width = fw / 2.355
    init = [0.0, 0.0, 1.0, np.max(p[np.hypot(X, Y) < 3]), 0.0]

    def calc(z):
        dx, dy, rel, amp, level = z
        return (
            amp * np.exp(-0.5 * ((X - dx) ** 2 + (Y - dy) ** 2) / (width * rel) ** 2)
            + level
            - p
        ).ravel() / err

    fit = least_squares(
        calc,
        init,
        bounds=([-4, -4, 0.55, -np.inf, -np.inf], [4, 4, 1.75, np.inf, np.inf]),
    )
    dx, dy, rel, amp, bg = fit.x
    return [
        x + dx,
        y + dy,
        np.hypot(dx, dy),
        rel,
        amp / err,
        amp * np.sqrt(np.pi) * width * rel / err,
        np.std(fit.fun),
    ]


def mad(x):
    return 1.4826 * np.nanmedian(abs(x - np.nanmedian(x)))


def refs(fname):
    t = [
        x for x in fname.read_text().splitlines() if not x.startswith("#") and x.strip()
    ]
    return pd.read_csv(
        io.StringIO("\n".join(t[:1] + t[3:])), sep="\t", dtype=str
    ).apply(pd.to_numeric, errors="coerce")


def geometry(cat, mjd, sub, obs="W84"):
    g = refs(cat)
    valid = (
        (g.RUWE < 1.4) & g.Gmag.between(15.4, 19.95) & g.pmRA.notna() & g.pmDE.notna()
    )
    g = g[valid].copy().reset_index(drop=True)
    t, ob, _, ok = sky(np.array([mjd]), [obs])
    assert ok.all()
    dt = (mjd - 57388.5) / 365.25
    ra = g.RA_ICRS.to_numpy()
    dc = g.DE_ICRS.to_numpy()
    h, e, n = axes(ra, dc)
    plx = np.clip(g.Plx.fillna(0.0).to_numpy(), 0, 1000)
    ra = ra + (g.pmRA.to_numpy() * dt - plx * (e @ ob[0])) / 3.6e6 / np.cos(
        np.deg2rad(dc)
    )
    dc = dc + (g.pmDE.to_numpy() * dt - plx * (n @ ob[0])) / 3.6e6
    g["ra"], g["dec"] = ra, dc
    return g


def reference(im, head, ph, w, r, cat, uv):
    # Trim anomalous WCS projections and detector edges before invoking the PSF fitter.
    s = geometry(cat, r.mjd, uv)
    xy = w.all_world2pix(s[["ra", "dec"]].to_numpy(), 0)
    ii = np.all(np.isfinite(xy), 1) & (np.abs(xy).max(1) < 1.0e5)
    xy = xy[ii]
    s = s[ii].reset_index(drop=True)
    fwhm = float(head.get("FWHM", ph.get("SEEING", 1.15) / 0.263))
    if not 1.5 < fwhm < 12.0:
        fwhm = 4.7
    sep = cKDTree(xy).query(xy, k=2)[0][:, 1]
    keep = (
        (sep > max(17.0, fwhm * 3.0))
        & (norm(xy - uv) > 35)
        & (xy.min(1) > 21)
        & (xy[:, 0] < im.shape[1] - 22)
        & (xy[:, 1] < im.shape[0] - 22)
    )
    cand = np.flatnonzero(keep)
    if len(cand) > 280:
        cand = np.random.default_rng(59).choice(cand, size=280, replace=False)
    rows = []
    for i in cand:
        x, y = xy[i]
        xx, yy, d, rel, pk, sn, sc = cent(im, x, y, fwhm)
        if not (d < 3.9 and sn > 27 and 0.57 < rel < 1.62 and sc < 7.0 and pk < 240.0):
            continue
        rows.append([i, x, y, xx - x, yy - y, rel, pk, sn, sc])
    if len(rows) < 10:
        raise ValueError(
            ("too few Gaia references", len(rows), len(cand), len(s), r.key)
        )
    a = np.array(rows)
    d = a[:, 3:5]
    X = np.column_stack([np.ones(len(d)), (a[:, 1:3] - uv) / 800.0])
    ix = np.arange(len(a))
    test = ix % 5 == 1

    def robust(f):
        ok = f & (norm(d - np.median(d[f], axis=0)) < 1.55)
        for _ in range(6):
            C = np.linalg.lstsq(X[ok], d[ok], rcond=None)[0]
            err = norm(d - X @ C)
            ok = f & (err < np.clip(np.median(err[f]) * 3.4, 0.18, 1.45))
        return C, ok, err

    cv, good, ep = robust(~test)
    C, ok, er = robust(np.ones(len(a), bool))
    if np.sum(ok) < 8:
        raise ValueError("low Gaia overlap")
    scale = 3600 * np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))
    sig = np.sqrt(np.mean(er[ok] ** 2)) * scale
    loo = np.median(ep[test]) * scale
    # Estimate an isolated empirical PSF from subpixel-registered stars.
    n = 14
    Y, Xs = np.mgrid[-n : n + 1, -n : n + 1]
    rad = np.hypot(Xs, Y)
    pos = a[ok, 1:3] + d[ok]
    xx, yy = pos.T
    patches = map_coordinates(
        im.astype(float), [yy[:, None, None] + Y, xx[:, None, None] + Xs], order=3
    )
    patches -= np.median(patches[:, rad > 11], axis=1)[:, None, None]
    patches *= np.clip(12.0 - rad, 0.0, 1.0)[None, :, :]
    flux = np.nansum(patches, axis=(1, 2))
    keep = np.isfinite(patches).all((1, 2)) & (flux > 0)
    tmp = np.median(patches[keep] / flux[keep, None, None], axis=0)
    tmp /= tmp.sum()
    v = s.iloc[a[:, 0].astype(int)][
        ["Source", "Gmag", "BP-RP", "ra", "dec"]
    ].reset_index(drop=True)
    v["x"] = a[:, 1]
    v["y"] = a[:, 2]
    v[["dx", "dy"]] = d
    v[["resx", "resy"]] = d - X @ C
    v["echeck"] = ep
    v["hold"] = test
    v["used"] = ok
    v["flux"] = np.nan
    v.loc[ok, "flux"] = flux
    v["snr"] = a[:, 7]
    v["fw"] = a[:, 5] * fwhm
    v["key"] = r.key
    stat = dict(
        ncat=len(s),
        nfit=len(a),
        nused=int(ok.sum()),
        nth=int(test.sum()),
        err=sig,
        hold50=loo,
        dx=C[0, 0],
        dy=C[0, 1],
        scale=scale,
        fwhmp=np.median(a[ok, 5]) * fwhm,
        fw=np.median(a[ok, 5]) * fwhm * scale,
    )
    return C, tmp, v, stat


def src(r):
    actual = Path(r.root) / (r.key + "-" + str(int(r.hdu)) + ".fits")
    return actual, Path(r.tsv)


def runone(r, folder):
    imfile, tpath = src(r)
    if not imfile.exists() or not tpath.exists():
        return "missing"
    name = folder / (imfile.stem + ".npz")
    if name.exists():
        return "cached"
    with fits.open(imfile) as h:
        p, v = h[0].header, h[1].header
        dt = (p["MJD-OBS"] - r.mjd) * 86400 + p["EXPTIME"] / 2.0
        assert abs(dt) < 0.05
        if v["CCDNUM"] != r.ccd:
            return "wrong_chip " + str(v["CCDNUM"])
        w = WCS(v)
        uv = w.all_world2pix([[r.pra, r.pde]], 0)[0]
        im = h[1].data
        if min(*uv, im.shape[0] - uv[1], im.shape[1] - uv[0]) < 0:
            return "off_chip"
        C, tpl, star, stat = reference(im, v, p, w, r, tpath, uv)
        stat.update(
            dict(
                key=r.key,
                ccd=int(r.ccd),
                obj=r.obj,
                night=r.date,
                x=uv[0],
                y=uv[1],
                xsize=im.shape[1],
                ysize=im.shape[0],
                mjd=r.mjd,
                dt=dt,
                exposure=p["EXPTIME"],
                exponum=p["EXPNUM"],
                plver=p.get("PLVER", ""),
                zero=p.get("MAGZERO", np.nan),
                phot=p.get("PHOTFLAG", -1),
                band=r.band,
                airmass=p.get("AIRMASS", -1),
                skyrms=mad(im[::12, ::12]),
                sha=hashlib.file_digest(open(imfile, "rb"), "sha256").hexdigest(),
            )
        )
        star.to_csv(name.with_suffix(".csv"), index=False)
        np.savez_compressed(
            name, stat=json.dumps(stat, default=float), C=C, tpl=tpl, uv=uv
        )
        return "%d %.3f %.3f %.3f" % (
            stat["nused"],
            stat["err"],
            stat["hold50"],
            stat["fw"],
        )


def inputs(name):
    a = pd.read_csv("duo/" + name + ".csv")
    a["root"] = "duo/chips"
    a["tsv"] = "duo/refs/" + a.ref + ".tsv"
    o = Path("work/cal")
    o.mkdir(parents=True, exist_ok=True)
    return a, o


def run(name):
    m, folder = inputs(name)
    for r in m.itertuples():
        try:
            s = runone(r, folder)
        except Exception as e:
            s = repr(e)[:165]
        if s not in ["missing", "cached"]:
            print(r.obj, r.date, r.key, r.hdu, s, flush=True)
    stats = [json.loads(str(np.load(p)["stat"])) for p in folder.glob("*.npz")]
    if stats:
        pd.DataFrame(stats).sort_values(["obj", "mjd"]).to_csv(
            folder / "diagnostic.csv", index=False
        )


if __name__ == "__main__":
    for name in ["full28", "gjref"]:
        run(name)
