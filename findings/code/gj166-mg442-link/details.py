import april as apmod
from april import *
from scipy.interpolate import RectBivariateSpline


def w84(q):
    d = q.copy().reset_index(drop=True)
    d["tdb"], obs, v, ok = sky(d.mjd.to_numpy(), d.site.to_numpy())
    d[["ox", "oy", "oz"]] = obs
    assert ok.all()
    return d


import sys


def data(date="2014-04", kind="blind28"):
    g, f = inputs(kind)
    g = g[g.date.str.startswith(date)].copy()
    g = (
        g[[(f / (src(r)[0].stem + ".npz")).is_file() for r in g.itertuples()]]
        .sort_values("mjd")
        .reset_index(drop=True)
    )
    g = rel(g, f)
    g["day"] = g.mjd.astype(int)
    return g, f


def cache(g, f):
    original = Image
    imgs = {r.key: original(r, f) for r in g.itertuples()}
    apmod.Image = lambda r, f: imgs[r.key]
    return imgs


def peak(im, step=0.265, extent=2.4):
    h, w = im.shape
    q = int(5.0 / step)
    v = np.arange(-q, q + 1)
    func = RectBivariateSpline(
        v * step, v * step, im[h // 2 + v[:, None], w // 2 + v[None, :]].T
    )
    b = func(v * step, v * step)
    b[norm(np.stack(np.meshgrid(v, v), -1)) * step > extent] = -np.inf
    ii = np.unravel_index(np.argmax(b), b.shape)
    x0 = v[list(ii)] * step
    o = minimize(
        lambda x: -func(*x, grid=False).item(), x0, bounds=((-extent, extent),) * 2
    )
    x = o.x
    return x, float(-o.fun), float(func(0, 0, grid=False)), func


def individual(g, d, day):
    vis = g.date.eq(day).to_numpy()
    refs = np.flatnonzero(~vis)
    out = []
    for j in np.flatnonzero(vis):
        a = g.iloc[j]
        sub = np.r_[j, refs]
        r = spectrum(d, select=sub)
        x, snr, fixed, func = peak(r["motion"], extent=1.6)
        cal = d["cal"][j]
        h, w = r["motion"].shape
        raw = r["ordinary"][h // 2, w // 2]
        ratio = snr / r["expect"]
        out.append(
            dict(
                key=a.key,
                date=day,
                mjd=a.mjd,
                fw=cal[0],
                east=x[0],
                north=x[1],
                snr=snr,
                expect=r["expect"],
                fixed=fixed,
                raw=raw,
                ratio=ratio,
                ra=a.std_ra + x[0] / d["corr"][0],
                dec=a.std_dec + x[1] / 3600.0,
                pra=a.std_ra,
                pde=a.std_dec,
                site="W84",
                day=int(a.mjd),
            )
        )
    return out


def cycle(g, f):
    imgs = cache(g, f)
    a = []
    b = []
    tests = []
    trail = []
    for day in g.date.unique():
        d = build(g, f, day, width=(16.0, 16.0))
        sub = np.flatnonzero(g.date.eq(day))
        ref = np.flatnonzero(g.date.ne(day))
        r = spectrum(d)
        x, snr, zero, _ = peak(r["motion"])
        print(
            day,
            "common centroid",
            x.round(3),
            "diff, fixed",
            round(snr, 2),
            round(zero, 2),
            flush=True,
        )
        shots = pd.DataFrame(individual(g, d, day))
        b.extend(shots.to_dict("records"))
        print(
            shots[
                ["key", "fw", "east", "north", "snr", "expect", "fixed", "raw", "ratio"]
            ]
            .round(3)
            .to_string(index=False),
            flush=True,
        )
        m = g.iloc[sub]
        t = m.mjd.to_numpy().mean()
        a.append(
            dict(
                key="joint_" + day,
                site="W84",
                date=day,
                day=int(t),
                mjd=t,
                snr=snr,
                fixed=zero,
                expect=r["expect"],
                ratio=snr / r["expect"],
                east=x[0],
                north=x[1],
                ra=d["ctr"][0] + x[0] / d["corr"][0],
                dec=d["ctr"][1] + x[1] / 3600.0,
                pra=d["ctr"][0],
                pde=d["ctr"][1],
            )
        )
        for label, sel, scale in [
            ("expected", None, 1.0),
            ("stationary", None, 0.0),
            ("reverse", None, -1.0),
            ("same night", sub, 1.0),
            ("same night reverse", sub, -1.0),
            *[(str(omit), np.delete(np.arange(len(g)), omit), 1.0) for omit in sub],
        ]:
            use = spectrum(d, select=sel, offsets=d["shift"] * scale)
            off, p, fi, _ = peak(use["motion"])
            tests.append(
                dict(
                    date=day,
                    label=label,
                    east=off[0],
                    north=off[1],
                    snr=p,
                    fixed=fi,
                    expect=use["expect"],
                )
            )
        np.savez_compressed(
            ap / (day + ".npz"),
            **d,
            motion=r["motion"],
            static=r["ordinary"],
            science=sub,
            templates=ref,
            offset=x
        )
    for name, records in [("night", a), ("exposure", b), ("scans", tests)]:
        q = pd.DataFrame(records)
        if name != "scans":
            q = w84(q)
        q.to_csv(ap / (name + ".csv"), index=False)


if __name__ == "__main__":
    cycle(*data())
