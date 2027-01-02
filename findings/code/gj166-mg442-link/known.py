"""Screen nominal ephemerides. Use the dated Distant.txt snapshot specified in the README."""

from solve import *
from datetime import datetime
import gzip, hashlib

gm = gmasses


class Fixed(Motion):
    data = {}

    def __init__(self, t, obs, step=12.0, anch=None):
        lo0 = 46000.0
        if step not in Fixed.data:
            tm = np.arange(lo0, 62000 + step, step / 2.0)
            Fixed.data[step] = np.ascontiguousarray(
                np.stack(
                    [
                        eph[0, p].compute(tm + 2400000.5).T / au
                        for p in [10, 1, 2, 3, 4, 5, 6, 7, 8]
                    ],
                    axis=1,
                ).reshape(len(tm), 27)
            )
        i = int(np.floor(((np.min(t) if anch is None else anch) - lo0) / step))
        self.T = lo0 + i * step
        self.step = step
        self.t = np.ascontiguousarray(np.array(t) - self.T, dtype="f8")
        self.obs = np.ascontiguousarray(obs, dtype="f8")
        self.lo = int(np.floor(min(self.t.min() - 7.0, 0.0) / step))
        self.hi = int(np.ceil(max(self.t.max() + 1.0, 0.0) / step))
        self.planets = Fixed.data[step][2 * (i + self.lo) : 2 * (i + self.hi) + 1]
        assert len(self.planets) == 2 * (self.hi - self.lo) + 1


def epoch(s):
    return (
        datetime((ord(s[0]) - 55) * 100 + int(s[1:3]), int(s[3], 36), int(s[4], 36))
        - datetime(1858, 11, 17)
    ).days


def start(d):
    t = d.epoch.values
    M, w, O, i = np.deg2rad(d[["M", "w", "Om", "inc"]].to_numpy().T)
    a, e = d.a.values, d.e.values
    M = (M + np.pi) % (2 * np.pi) - np.pi
    E = np.where(M > 0, np.pi, -np.pi)
    for _ in range(24):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    c, s = np.cos, np.sin
    ob = np.deg2rad(84381.448 / 3600)
    rot = np.array([[1, 0, 0], [0, c(ob), s(ob)], [0, -s(ob), c(ob)]])
    P = (
        np.column_stack(
            [
                c(w) * c(O) - s(w) * s(O) * c(i),
                c(w) * s(O) + s(w) * c(O) * c(i),
                s(w) * s(i),
            ]
        )
        @ rot
    )
    Q = (
        np.column_stack(
            [
                -s(w) * c(O) - c(w) * s(O) * c(i),
                -s(w) * s(O) + c(w) * c(O) * c(i),
                c(w) * s(i),
            ]
        )
        @ rot
    )
    x0, v0 = eph[0, 10].compute_and_differentiate(t + 2400000.5)
    x = (
        (a * (c(E) - e))[:, None] * P
        + (a * np.sqrt(1 - e * e) * s(E))[:, None] * Q
        + x0.T / au
    )
    v = (
        np.sqrt(gm[0] / a)[:, None]
        * (-s(E)[:, None] * P + (np.sqrt(1 - e * e) * c(E))[:, None] * Q)
        / (1 - e * c(E))[:, None]
        + v0.T / au
    )
    return x, v


def readmpc(file):
    rows = []
    n = skipped = 0
    ok = False
    with gzip.open(file, "rt", errors="replace") as fp:
        for line in fp:
            if line.startswith("------"):
                ok = True
                continue
            if not ok or not line.strip():
                continue
            n += 1
            try:
                a = float(line[92:103])
                e = float(line[70:79])
                if a * (1.0 + e) < 12.0:
                    continue
                M, w, O, i, e, nmean, a1 = map(float, line[26:103].split())
                assert abs(a - a1) < 0.01
                t = epoch(line[20:25])
                if not (0 <= e < 1 and 0 < a and 26000 < t < 65500):
                    raise ValueError("unreadable")
                try:
                    h = float(line[8:13])
                except:
                    h = np.nan
            except Exception:
                skipped += 1
                if skipped <= 3:
                    print("exclude", line[:128], flush=True)
                continue
            rows.append(
                [
                    line[:7].strip(),
                    line[166:194].strip(),
                    t,
                    a,
                    e,
                    i,
                    w,
                    O,
                    M,
                    line[194:].strip(),
                    line[105:106],
                    line[117:126].strip(),
                    line[127:136].strip(),
                    h,
                ]
            )
    print("read", n, len(rows), skipped)
    return pd.DataFrame(
        rows, columns="packed name epoch a e inc w Om M last qual nobs arc H".split()
    )


def project(a, t, obs, step=4.0):
    z = a[["x", "y", "z", "vx", "vy", "vz"]].to_numpy()
    out = np.empty((len(a), len(t), 3))
    for ep, ix in a.reset_index(drop=True).groupby("epoch").groups.items():
        p = (
            Motion(float(ep), t, obs, step)
            if ep < 46040 or ep % step != 0
            else Fixed(t, obs, step, anch=float(ep))
        )
        out[ix] = np.array([p.path(q) for q in z[ix]])
    return out


Path("work").mkdir(exist_ok=True)
file = Path("Distant.txt")
assert (
    hashlib.file_digest(open(file, "rb"), "sha256").hexdigest()
    == "a343e5878039afc8c8b19651d3816ed593e712a3996988e93e1567f74ff74571"
)
with gzip.open("duo/Distant.gz", "wb") as f:
    f.write(b"-----------\n" + file.read_bytes())
a = readmpc("duo/Distant.gz")
a[["x", "y", "z", "vx", "vy", "vz"]] = np.column_stack(start(a))
d = pd.read_csv("duo/GJ/obs.csv")
d["tag"] = d.object
h = pd.read_csv("duo/full28.csv")
h = h[
    h.date.isin(["2014-04-23", "2014-04-24", "2014-04-25", "2014-04-26", "2015-06-12"])
]
h = w84(h.groupby("date").head(1))
h["ra"] = h.std_ra
h["dec"] = h.std_dec
h["tag"] = h.date
g = (
    pd.concat([d.groupby("object").head(1), h], ignore_index=True)
    .sort_values("mjd")
    .reset_index(drop=True)
)
u = project(a, g.tdb.to_numpy(), g[["ox", "oy", "oz"]].to_numpy())
d = norm(u - axes(g.ra.to_numpy(), g.dec.to_numpy())[0]) * sec
a[g.tag.to_list()] = d
a["best2014"] = d[:, 1:5].min(axis=1)
a["any"] = d.min(axis=1)
print(
    a.sort_values("best2014")[["name", "nobs", "arc", *g.tag]]
    .head()
    .round(2)
    .to_string(index=False)
)
a[a["any"] < 3600].sort_values("best2014").to_csv("work/known.csv", index=False)
