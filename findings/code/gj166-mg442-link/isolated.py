from solve import *
from pathlib import Path

import subprocess


def catalog():
    lo = 26000
    hi = 61395
    date = np.arange(lo, hi + 1, dtype=float)
    t = Time(date, format="mjd", scale="utc").tdb.mjd
    o = (eph[0, 3].compute(t + 2400000.5) + eph[3, 399].compute(t + 2400000.5)).T / au
    b = np.load("work/orbit/joint.npz")
    z = b["z"][list(b["labels"]).index("all")]
    T = float(b["T"])
    u = Motion(T, t, o, step=4.0).path(z)
    np.ascontiguousarray(u).tofile("duo/itfindex.bin")
    Path("work/itf").mkdir(exist_ok=True, parents=True)
    subprocess.run(["./line", str(lo), str(hi), "1"], check=True)
    d = pd.read_csv("work/itf/rawitf.csv")
    print(len(d))
    print(d.sort_values("asec").head(5).to_string(index=False))
    q = d[d.asec < 5].copy()
    if len(q):
        g = w84(q)
        v = Motion(
            T, g.tdb.to_numpy(), g[["ox", "oy", "oz"]].to_numpy(), step=2.0
        ).path(z)
        g["sep"] = norm(v - axes(g.ra.to_numpy(), g.dec.to_numpy())[0]) * sec
        print(g.sort_values("sep").head(5).to_string(index=False))
        g.to_csv("work/itf/hits.csv", index=False)


if __name__ == "__main__":
    catalog()
