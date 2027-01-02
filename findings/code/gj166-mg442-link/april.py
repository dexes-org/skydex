"""Freeze the centre at each predicted position, register the other nights as blank sky, orthogonalize the stationary image for every Fourier mode."""

from diffmove import *
from drelcal import rel
from scipy.spatial import cKDTree
from scipy.optimize import minimize
from scipy.stats import median_abs_deviation
from scipy.ndimage import map_coordinates
import json

ap = Path("work/results")
ap.mkdir(exist_ok=True, parents=True)


def grid():
    r = np.random.default_rng(761008)
    pts = np.zeros((1537, 2))
    for k in range(1, len(pts)):
        for j in range(10000):
            q = r.uniform(-54.0, 54.0, 2)
            if norm(q) > 9.0 and np.min(np.sum((q - pts[:k]) ** 2, axis=1)) > 1.92**2:
                pts[k] = q
                break
        else:
            raise ValueError
    s, t = np.meshgrid(np.arange(-14, 15) / 4, np.arange(-7, 8) / 2.0)
    zone = np.stack([s, t], -1).reshape(-1, 2)
    zone = zone[norm(zone) <= 3.5]
    return pts, zone


def build(g, f, day, step=0.265, width=(69.0, 69.0)):
    vis = g.date.eq(day).to_numpy()
    center = g.loc[vis, ["std_ra", "std_dec"]].mean().to_numpy()
    corr = 3600 * np.array([np.cos(np.deg2rad(center[1])), 1.0])
    xy = (g[["std_ra", "std_dec"]].to_numpy() - center) * corr
    assert all(norm(xy[~vis]) > 65), xy
    xy[~vis] = 0.0
    img = []
    cal = []
    for k, row in enumerate(g.itertuples()):
        o = Image(row, f)
        o.point = center + xy[k] / corr
        o.deg = corr
        o.mat = o.xy(np.eye(2)) - o.xy(np.zeros(2))
        v, mask, noise, P, sk, sg = grid_image(o, xy[k], step, width)
        img.append((v, mask, P, noise))
        cal.append([o.fw, sk, sg, noise])
        del o
    return dict(
        img=np.array([r[0] for r in img]),
        edge=np.array([r[1] for r in img]),
        psf=np.array([r[2] for r in img]),
        noise=np.array([r[3] for r in img]),
        zpt=g.relzero.to_numpy(),
        mag=np.where(vis, g.m.to_numpy(), 99.0),
        t=g.mjd.to_numpy(),
        filt=g.band.to_numpy(),
        shift=xy,
        ctr=center,
        corr=corr,
        step=step,
        cal=cal,
    )


def source(d):
    a = []
    for j in range(len(d["t"])):
        sh = d["shift"][j] / d["step"]
        pp = fft2(d["psf"][j])
        h, w = pp.shape
        dw = np.exp(
            -2j * np.pi * (fftfreq(h)[:, None] * sh[1] + fftfreq(w)[None, :] * sh[0])
        )
        a.append(
            np.roll(ifft2(pp * dw).real, (h // 2, w // 2), axis=(0, 1))
            * 10 ** (0.4 * (d["zpt"][j] - d["mag"][j]))
        )
    return np.array(a)


def calc():
    g, f = inputs("blind28")
    g = (
        g[[(f / (src(r)[0].stem + ".npz")).is_file() for r in g.itertuples()]]
        .sort_values("mjd")
        .reset_index(drop=True)
    )
    assert g.date.nunique() >= 2
    g = rel(g, f)
    tr, zone = grid()
    tab = []
    g.to_csv(ap / "selected.csv", index=False)
    print(len(g), g.date.value_counts().to_dict())
    for day in g.date.unique():
        sub = g[g.date == day]
        d = build(g, f, day)
        r = spectrum(d)
        a = sub.iloc[0]
        b = np.array([a.std_ux, a.std_uy])
        b *= np.sign(b[0])
        D = np.array(
            [a.std_maj * b, np.hypot(0.08, a.std_min) * np.array([-b[1], b[0]])]
        )
        pat = zone @ D
        y, z = evaluate(d, r, tr[:, None, :] + pat[None, :, :])
        i0 = norm(pat).argmin()
        assert norm(pat[i0]) < 0.001 and np.isfinite(y[0, i0])
        model = spectrum(d, images=source(d))
        u, _ = evaluate(d, model, np.zeros((1, 2)))
        assert abs(u[0] / r["expect"] - 1.0) < 0.001, (u[0], r["expect"])
        best = np.nanargmax(y[0])
        ci = y[1:, i0]
        cen = np.nanmedian(ci)
        sigma = mad(ci)
        print(
            day,
            len(sub),
            "SNR",
            round(y[0, i0], 3),
            "injected",
            round(u[0], 3),
            "raw",
            round(z[0, i0], 2),
            "stronger",
            sum(ci >= y[0, i0]),
            "of",
            sum(np.isfinite(ci)),
            "dispersion",
            round(sigma, 3),
            "peak",
            round(y[0, best], 3),
            pat[best].round(3),
            flush=True,
        )
        tab.append(
            (
                day,
                len(sub),
                r["expect"],
                y,
                z,
                cen,
                sigma,
                D,
                r["motion"],
                r["ordinary"],
                d["ctr"],
            )
        )
        del d
    measure(tab, tr, zone, len(g))


def measure(tab, tr, zone, number):
    days, n, e, ys, z, cen, sig, D, maps, raw, center = [np.array(a) for a in zip(*tab)]
    i0 = norm(zone).argmin()
    np.savez_compressed(
        ap / f"results{number}.npz",
        days=days,
        n=n,
        e=e,
        cen=cen,
        sig=sig,
        D=D,
        tr=tr,
        zone=zone,
        maps=maps,
        raw=raw,
        center=center,
        ys=ys.astype("f4"),
        z=z.astype("f4"),
    )
    results = []

    def score(weights, name):
        mask = weights > 0
        u = np.einsum("i,ijk->jk", weights[mask] / norm(weights), ys[mask])
        used = np.isfinite(u).all(1)
        best = u.argmax(1)[0]
        assert used[0]
        sample = u[used][1:]
        peak = sample.max(1)
        ctl = sample[:, i0]
        b = zone[best] @ D[mask].mean(0)
        row = dict(
            sample=name,
            prediction=u[0, i0],
            controls=len(ctl),
            n_fixed=int((ctl >= u[0, i0]).sum()),
            noise=mad(ctl),
            peak=u[0, best],
            n_peak=int((peak >= u[0, best]).sum()),
            east=b[0],
            north=b[1],
        )
        print(
            name,
            "fixed %.2f (%d/%d, MAD=%.2f) peak %.2f (%d) at "
            % (
                row["prediction"],
                row["n_fixed"],
                len(ctl),
                row["noise"],
                row["peak"],
                row["n_peak"],
            ),
            b.round(3),
            "nightly",
            ys[:, 0, best].round(2),
        )
        results.append(row)
        return best

    best = score(e, "joint")
    for j in range(len(days)):
        score(e * (np.arange(len(days)) == j), days[j])
        k = score(e * (np.arange(len(days)) != j), "-" + days[j])
        print("prediction for omitted night", ys[j, 0, k])
    score(e / (sig**2), "mad-weighted")
    pd.DataFrame(results).to_csv(ap / f"score{number}.csv", index=False)


if __name__ == "__main__":
    calc()
