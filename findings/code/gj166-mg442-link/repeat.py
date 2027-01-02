"""Exploratory analyses added after seeing the 17-image and 13-image primary results.
Compare the signal carried by the weakest night at each common offset. Reconstruct
2014-only motion likelihoods with stationary light projected out within one night."""

from details import *
from itertools import combinations


def robust(file):
    with np.load(file) as t:
        tr, zone, ys, D, n, e = [t[k] for k in ("tr", "zone", "ys", "D", "n", "e")]
    m0 = norm(zone).argmin()
    allchecks = []
    for ix in [[0, 1, 2, 3], [1, 2, 3], [1, 2], [1, 3], [2, 3]]:
        a = ys[ix]
        sumsc = np.einsum("i,ijk->jk", e[ix] / norm(e[ix]), a)
        dd = sumsc.argmax(axis=-1)
        mm = a.min(0)
        trial = ["+".join(str(i + 23) for i in ix)]
        for key, u in [("sum", sumsc), ("minimum", mm)]:
            k = u[0].argmax()
            local = u[:, m0]
            hi = u.max(1)
            delta = zone[k] @ D[ix].mean(0)
            allchecks.append(
                (
                    trial[0],
                    key,
                    len(local) - 1,
                    local[0],
                    sum(local[1:] >= local[0]),
                    hi[0],
                    sum(hi[1:] >= hi[0]),
                    *delta,
                )
            )
        if len(ix) == 3:
            dt = pd.DataFrame(
                dict(
                    i=np.arange(len(dd)),
                    dx=tr[:, 0],
                    dy=tr[:, 1],
                    peak=sumsc.max(1),
                    fixed=sumsc[:, m0],
                    weakest=mm.max(1),
                )
            )
            dt[["apr24", "apr25", "apr26"]] = a[:, np.arange(len(dd)), dd].T
            dt.sort_values("peak", ascending=False).to_csv(
                ap / "ranked.csv", index=False
            )
            print(dt.nlargest(12, "peak").round(2).to_string(index=False), flush=True)
    table = pd.DataFrame(
        allchecks,
        columns="dates statistic controls fixed count_fixed peak count_peak east north".split(),
    )
    table.to_csv(ap / "repeat.csv", index=False)
    print(table.round(3).to_string(index=False), flush=True)


def motion():
    # Alternate test with raw unfiltered pixels at uncorrelated epochs: detect the motion in the same-night frames only.
    g, f = data()
    g = g[g.date != "2014-04-23"].reset_index(drop=True)
    tr, zone = grid()
    rows = []
    audit = []
    results = {}
    for day, part in g.groupby("date"):
        d = build(part, f, day, width=(69.0, 69.0))
        a = part.iloc[0]
        b = np.array([a.std_ux, a.std_uy])
        b *= np.sign(b[0])
        D = np.array(
            [a.std_maj * b, np.hypot(0.08, a.std_min) * np.array([-b[1], b[0]])]
        )
        pat = zone @ D
        i0 = norm(pat).argmin()
        for sign in [1, -1]:
            r = spectrum(d, offsets=sign * d["shift"])
            y, _ = evaluate(d, r, tr[:, None, :] + pat[None, :, :])
            s = y.max(1)
            results.setdefault(sign, []).append(y)
            rows.append(
                [
                    day,
                    sign,
                    r["expect"],
                    y[0, i0],
                    sum(y[1:, i0] >= y[0, i0]),
                    s[0],
                    sum(s[1:] >= s[0]),
                    *(pat[y[0].argmax()]),
                ]
            )
        ph = pd.read_csv(ap / "exposure.csv")
        h = ph[ph.date.eq(day)].copy()
        skycoords = h[["ra", "dec"]].to_numpy() * d["corr"]
        t = (h.mjd.to_numpy() - h.mjd.mean()) * 24
        for k in range(2):
            rate = np.polyfit(t, skycoords[:, k], 1)[0]
            goal = np.polyfit(t, d["shift"][:, k], 1)[0]
            se = np.std(skycoords[:, k] - t * rate, ddof=2) / norm(t)
            audit.append([day, "EN"[k], rate, goal, se, np.ptp(t) * 60])
        print(day, rows[-2:], flush=True)
    for sign, v in results.items():
        x = np.stack(v, axis=0)
        m = x.min(0)
        s = x.sum(0) / np.sqrt(len(x))
        for name, a in [("minimum", m), ("sum", s)]:
            hi = a.max(1)
            rows.append(
                [
                    name,
                    sign,
                    np.nan,
                    a[0, i0],
                    sum(a[1:, i0] >= a[0, i0]),
                    hi[0],
                    sum(hi[1:] >= hi[0]),
                    *(pat[a[0].argmax()]),
                ]
            )
    print(rows[-4:])
    pd.DataFrame(
        rows, columns="test scale expect fixed fixed_n peak peak_n east north".split()
    ).to_csv(ap / "intranight.csv", index=False)
    pd.DataFrame(
        audit, columns="date axis observed predicted regression_stderr minutes".split()
    ).to_csv(ap / "motion.csv", index=False)


if __name__ == "__main__":
    robust(ap / "results17.npz")
    motion()
