from details import *

day = "2015-06-12"
u = pd.read_csv(Path("duo/apr28/forecast.csv"))
u = u[u.label.eq("all")].set_index("key")
g, f = data(day, "full28")
ref, _ = inputs("gjref")
ref = ref[ref.night.eq(day)]
ref = ref[
    [(f / (src(r)[0].stem + ".npz")).is_file() for r in ref.itertuples()]
].reset_index(drop=True)
ref = rel(ref, f)
ref["std_ra"] = g.std_ra.mean() + 1.0
ref["std_dec"] = g.std_dec.mean() + 1.0
print(g.groupby("band").size(), ref[["date", "key", "band"]])
g["std_ra"] += g.key.map(u.dE) / (3600.0 * np.cos(np.deg2rad(g.std_dec)))
g["std_dec"] += g.key.map(u.dN) / 3600
r = pd.concat([g, ref], ignore_index=True)
r.to_csv(ap / "june2015.csv", index=False)
tr, zone = grid()
d = build(r, f, day, width=(70.0, 70.0))
o = r.date.eq(day)
results = []
for tag, mask in [
    ("all", o | ~o),
    ("noref", o),
    *[(k, r.band.eq(k)) for k in ["r", "g", "z"]],
    *[(k + " no ref", o & r.band.eq(k)) for k in ["r", "g", "z"]],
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
pd.DataFrame(results).to_csv(ap / "june2015scores.csv", index=False)
