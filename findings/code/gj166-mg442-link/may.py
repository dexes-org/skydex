from details import *
from scipy.ndimage import map_coordinates

day = "2015-05-25"
u = pd.read_csv(Path("duo/apr28/forecast.csv"))
u = u[u.label.eq("all")].set_index("key")
g, f = data(day, "full28")
g["std_ra"] += g.key.map(u.dE) / (3600.0 * np.cos(np.deg2rad(g.std_dec)))
g["std_dec"] += g.key.map(u.dN) / 3600
g["date"] = np.where(g.mjd % 1 < 0.5, "early", "late")
print(g[["key", "date", "band", "m", "std_ra", "std_dec", "relzero"]].round(6))
g.to_csv(ap / "may2015.csv", index=False)
tr, zone = grid()
results = []
for tm in g.date.unique():
    d = build(g, f, tm, width=(70.0, 70.0))
    o = g.date.eq(tm)
    for tag, mask in [
        ("all", o | ~o),
        ("noref", o),
        *[(k, g.band.eq(k)) for k in ["r", "g"]],
    ]:
        if sum(mask) < 2 or not (mask & o).any():
            continue
        s = spectrum(d, select=np.flatnonzero(mask))
        y, z = evaluate(d, s, tr)
        p, pk, fi, _ = peak(s["motion"], extent=1.3)
        n = int((y[1:] >= y[0]).sum())
        ok = np.isfinite(y).sum() - 1
        results.append(
            dict(
                time=tm,
                sample=tag,
                images=sum(mask & o),
                template=sum(mask & ~o),
                fixed=y[0],
                expected=s["expect"],
                stronger=n,
                controls=ok,
                mad=mad(y[np.isfinite(y)]),
                peak=pk,
                east=p[0],
                north=p[1],
                raw=z[0],
            )
        )
print(pd.DataFrame(results).round(3).to_string(index=False))
pd.DataFrame(results).to_csv(ap / "may2015scores.csv", index=False)
