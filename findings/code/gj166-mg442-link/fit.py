"""Fit the two catalog arcs, additions and omissions. Print a,e,q,i, fit RMS and residuals for 2014, 2023 and 2026."""

from solve import *
import sys

F = Path("duo/GJ")
source = Path("work/results") if "--reduced" in sys.argv else Path("duo/apr28")
out = Path("work/orbit")
out.mkdir(parents=True, exist_ok=True)


def comparison():
    h = pd.read_csv(source / "night.csv")
    hh = pd.read_csv(source / "exposure.csv")
    g = pd.read_csv(F / "obs.csv")
    z0 = np.array(
        [
            -10.197241959508778,
            -25.5964972598462,
            -8.42604716806271,
            0.0033465694314605,
            -0.001248122304424,
            -0.0005803831421536,
        ]
    )
    prior = pd.read_csv("duo/full28.csv")
    prior = w84(prior.assign(ra=prior.std_ra, dec=prior.std_dec))
    # Freeze weights before doing orbital fits. April 23 is a bright blend and excluded entirely by default.
    main = h[h.date != "2014-04-23"].copy()
    each = hh[hh.date != "2014-04-23"].copy()
    rows = []
    checks = []
    pred = []
    ZZ = []
    meas = []
    old = g[g.source == "MPC"]

    def one(label, g0, extra, eps=0.10, night=0.06, systematic=0.04):
        a = extra.copy()
        a["source"] = "2014"
        a["object"] = "2014"
        x = pd.concat([g0, a], ignore_index=True)
        S = errmodel(x)
        if len(a):
            S[-len(a) :, -len(a) :] = sigma(a, eps, night) + systematic**2
        z, e, M, info = estimate(x, T, z0, S, step=2.0)
        ZZ.append((label, z, M))
        dt = dict(
            label=label,
            n=len(x),
            rms=rms(e),
            peak=norm(e).max(),
            **column(z),
            **xyz(z),
            **info
        )
        r = x.copy()
        r["label"] = label
        r[["eastOC", "northOC"]] = e
        r["radial"] = norm(e)
        meas.append(r)
        for obj, d in [
            ("DC23", g[g.object == "DC23"]),
            ("X05", g[g.object == "X05"]),
            ("Apr14", main),
            ("Apr23", h[h.date == "2014-04-23"]),
            ("GJ", g[g.object == "2002 GJ166"]),
            ("MG", g[g.object == "2025 MG442"]),
        ]:
            v, A = predict(d, T, z, M, step=2.0)
            checks.append(
                dict(
                    label=label,
                    sample=obj,
                    rms=rms(v),
                    max=norm(v).max(),
                    east=v[:, 0].mean(),
                    north=v[:, 1].mean(),
                    major=np.linalg.svd(A, compute_uv=False)[0, 0],
                )
            )
            dt[obj] = rms(v)
        v, A = predict(prior, T, z, M)
        y = prior[["key", "mjd", "date", "band", "std_ra", "std_dec"]].copy()
        y[["dE", "dN"]] = -v
        y[["major", "minor"]] = np.linalg.svd(A, compute_uv=False)
        y["label"] = label
        pred.append(y)
        rows.append(dt)
        print(
            label,
            len(x),
            np.round(
                [dt[k] for k in ("a", "e", "q", "i", "rms", "Apr14", "DC23", "X05")], 5
            ),
            flush=True,
        )

    none = main.iloc[:0]
    one("endpoints", old, none)
    one("previous", g, none)
    one("2014+MPC", old, main)
    one("2014+2002+2025+2023", g[g.object != "X05"], main)
    one("all", g, main)
    one("all_exposures", g, each, 0.135, 0.07)
    one("all_loose", g, main, 0.20, 0.12, 0.08)
    one("all_tight", g, main, 0.055, 0.03, 0.03)
    one("with_blend", g, h)
    one("2014+2025", old[old.object == "2025 MG442"], main)
    one("2014+2002", old[old.object == "2002 GJ166"], main)
    one("2014+2025+2023", g[g.object.isin(["2025 MG442", "DC23"])], main)
    for day in main.date:
        one("minus_" + day, g, main[main.date != day])
    for obj in ["2002 GJ166", "2025 MG442", "DC23"]:
        one("drop_" + obj, g[g.object != obj], main)
    pd.DataFrame(rows).to_csv(out / "orbit.csv", index=False)
    pd.concat(meas).to_csv(out / "residuals.csv", index=False)
    pd.DataFrame(checks).to_csv(out / "checks.csv", index=False)
    pd.concat(pred).to_csv(out / "forecast.csv", index=False)
    np.savez(
        out / "joint.npz",
        T=T,
        labels=[x[0] for x in ZZ],
        z=[x[1] for x in ZZ],
        M=[x[2] for x in ZZ],
    )


if __name__ == "__main__":
    comparison()
