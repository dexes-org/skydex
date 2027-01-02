"""Checks the eight finds from the attached points.
  python3 recompute.py            depth of the dips (TESS, ZTF, Gaia) and odd against even dips
  python3 recompute.py --pair     also fits a planet, two equal stars and two stars with unequal dips
                                  at twice the period (needs scipy and batman-package, about a minute)
  python3 recompute.py --chart    writes chart.csv, the folded light curve of TIC 411234288 (needs batman-package)"""
import csv, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def stars():
    return list(csv.DictReader(open(os.path.join(HERE, "candidates.csv"))))


def points(tic):
    rows = list(csv.DictReader(open(os.path.join(HERE, f"TIC_{tic}.csv"))))
    name = np.array([r["set"] for r in rows])
    return name, *(np.array([float(r[c]) for r in rows]) for c in ("bjd_tdb_minus_2400000", "flux", "err", "exp_min"))


def group(name):
    return "TESS" if name[0] == "T" else "Gaia" if name == "Gaia" else "ZTF"


def depths(s):
    name, t, f, e, _ = points(s["tic"])
    P, t0, T = float(s["period_d"]), float(s["t0_bjd_tdb"]) - 2400000, float(s["duration_h"]) / 24
    n = np.round((t - t0) / P)
    d = abs(t - t0 - n * P)
    inside, outside = d < 0.35 * T, d > 0.6 * T
    G = np.array([group(x) for x in name])
    f = f.copy()
    for x in set(name):  # level of each data set from the points beside the dip
        m, o = name == x, (name == x) & outside
        if o.sum() > 2 and x != "Gaia":
            f[m] /= np.average(np.clip(f[o], 1 - 4 * np.median(e[o]), 1 + 4 * np.median(e[o])), weights=1 / e[o] ** 2)
    out = {}
    for g in ("TESS", "ZTF", "Gaia"):
        for lab, sel in (("all", n == n), ("even", n % 2 == 0), ("odd", n % 2 == 1)):
            m = (G == g) & inside & sel
            if m.any():
                w = 1 / e[m] ** 2
                out[g, lab] = (100 * (1 - (w * f[m]).sum() / w.sum()), 100 * w.sum() ** -0.5, int(m.sum()), len(set(n[m])))
    return out


def relation(mk):
    """Radius and mass of a red dwarf from its absolute K magnitude (Mann et al. 2015, 2019)."""
    x = mk - 7.5
    return 1.9515 - 0.3520 * mk + 0.0168 * mk**2, 10 ** (-0.642 - 0.208 * x - 8.43e-4 * x**2 + 7.87e-3 * x**3 + 1.42e-4 * x**4 - 2.13e-4 * x**5)


def fit(job):
    s, mode, start, steps, tol = job
    import batman
    from scipy.optimize import minimize
    R, M, P0 = float(s["star_radius_rsun"]), float(s["star_mass_msun"]), float(s["period_d"])
    T0 = float(s["t0_bjd_tdb"]) - 2400000
    grid = np.linspace(4, 10, 3000)
    R2, M2 = relation(grid[abs(relation(grid)[0] - R).argmin()] + 0.753)  # two stars, half the light each
    name, t, f, e, ex = points(s["tic"])
    sets = [(x, *(a[name == x] for a in (t, f, e)), ex[name == x][0] / 1440) for x in sorted(set(name)) if x != "Gaia"]
    limb = {"g": (0.55, 0.25), "r": (0.45, 0.28), "i": (0.3, 0.28), "T": (0.25, 0.28)}
    third = {"g": 0.045, "r": 0.06, "i": 0.10, "T": 0.12} if s["tic"] == "298905989" else {}  # light of the companion at 0.51"
    bm = batman.TransitParams()
    bm.ecc, bm.w, bm.limb_dark = 0, 90, "quadratic"
    pair = mode != "planet"

    def chi2(v):
        k, b, lr, scale = v[2], abs(v[3]), v[4], v[5]
        a = v[6] if len(v) > 6 else 0.0
        P, t0 = P0 * (1 + v[0] * 1e-5), T0 + v[1] * 0.01
        if not ((0.78 < k < 1) if pair else (0.05 < k < 0.45)) or b >= 1 + k or not 0.5 < scale < 1.6 or abs(a) > 0.6:
            return 1e9
        Q = 2 * P if pair else P
        ar = 4.2066 * (np.exp(lr) * (2 * M2 / R2**3 if pair else M / R**3)) ** (1 / 3) * Q ** (2 / 3)
        bm.t0, bm.per, bm.rp, bm.a, bm.inc = 0.0, Q, k, ar, np.degrees(np.arccos(min(1, b / ar)))
        c = (lr / 0.15) ** 2 + ((scale - 1) / 0.12) ** 2
        for x, tt, ff, ee, h in sets:
            bm.u = limb[x[0]]
            d = tt - t0
            n = np.round(d / P)
            m = batman.TransitModel(bm, d - P * n, supersample_factor=9 if h > 0.004 else 1, exp_time=h, max_err=5.0).light_curve(bm) - 1
            if pair:
                m = m / 2 * (1 + a * np.where(n % 2 == 1, 1, -1))
            m = 1 + m * (scale if x[0] == "T" else 1) * (1 - third.get(x[0], 0))
            w = 1 / ee**2
            level = (w * np.clip(ff / m, 0.7, 1.3)).sum() / w.sum()
            c += (np.clip((ff - level * m) / ee, -4, 4) ** 2).sum()
        return c

    x = np.array(start, float)
    step = np.array([0.4, 0.2, -0.03 if pair else 0.03, 0.08, 0.08, 0.08, 0.08])[: len(x)]
    m = minimize(chi2, x, method="Nelder-Mead", options=dict(maxiter=steps, xatol=tol, fatol=tol * 50, initial_simplex=np.vstack([x, x + np.diag(step)])))
    return s["tic"], mode, m.fun, m.x


def starts(mode):
    if mode == "planet":
        return [[0, 0, k, b, 0, 1] for k in (0.17, 0.25, 0.35) for b in (0.1, 0.6)]
    if mode == "pair":
        return [[0, 0, k, b, 0, 1] for k in (0.85, 0.97) for b in (1.0, 1.3, 1.55, 1.7)]
    return [[0, 0, 0.9, b, 0, 1, a] for b in (1.0, 1.3, 1.55, 1.7) for a in (-0.1, 0.1)]


def chart(s, bin_h=1 / 6):
    """Folded light curve: TESS averaged in 10-minute steps, every Gaia DR4 point, and the planet model."""
    import batman
    name, t, f, e, _ = points(s["tic"])
    P, t0 = float(s["period_d"]), float(s["t0_bjd_tdb"]) - 2400000
    h = (t - t0 - P * np.round((t - t0) / P)) * 24
    best = min((fit((s, "planet", v, 900, 1e-4)) for v in starts("planet")), key=lambda q: q[2])[3]
    R, M = float(s["star_radius_rsun"]), float(s["star_mass_msun"])
    bm = batman.TransitParams()
    bm.ecc, bm.w, bm.limb_dark, bm.u = 0, 90, "quadratic", (0.25, 0.28)
    bm.a = 4.2066 * (np.exp(best[4]) * M / R**3) ** (1 / 3) * P ** (2 / 3)
    bm.t0, bm.per, bm.rp, bm.inc = 0.0, P, best[2], np.degrees(np.arccos(abs(best[3]) / bm.a))
    model = lambda x: batman.TransitModel(bm, np.atleast_1d(x) / 24, supersample_factor=9, exp_time=10 / 1440, max_err=5.0).light_curve(bm)
    rows, T = [], float(s["duration_h"])
    tess = np.array([group(x) == "TESS" for x in name])
    f = f.copy()
    for x in set(name[tess]):
        o = (name == x) & (abs(h) > 0.6 * T)
        f[name == x] /= np.average(f[o], weights=1 / e[o] ** 2)
    b = np.floor(h / bin_h)
    for k in np.unique(b[tess & (abs(h) < 4)]):
        m = tess & (b == k)
        w = 1 / e[m] ** 2
        x = (w * h[m]).sum() / w.sum()
        rows.append((x, 100 * (w * f[m]).sum() / w.sum(), 100 * w.sum() ** -0.5, "", 100 * model(x)[0]))
    for x, y in zip(h[name == "Gaia"], f[name == "Gaia"]):
        if abs(x) < 4:
            rows.append((x, "", "", 100 * y, 100 * model(x)[0]))
    for x in np.arange(-4, 4.001, 0.05):
        rows.append((x, "", "", "", 100 * model(x)[0]))
    with open(os.path.join(HERE, "chart.csv"), "w") as o:
        o.write("hours,tess,tess_err,gaia,model\n")
        for r in sorted(rows, key=lambda r: r[0]):
            o.write(",".join("" if v == "" else f"{v:.3f}" for v in r) + "\n")


if __name__ == "__main__":
    S = stars()
    if "--chart" in sys.argv:
        sys.exit(chart(next(s for s in S if s["tic"] == "411234288")))
    print("Mean depth in the middle 70 % of the dip, in percent (points, crossings)")
    for s in S:
        o = depths(s)
        print(f"TIC {s['tic']:>9}  " + "  ".join(f"{g} {o[g,'all'][0]:.2f} +- {o[g,'all'][1]:.2f} ({o[g,'all'][2]}, {o[g,'all'][3]})" for g in ("TESS", "ZTF", "Gaia") if (g, "all") in o)
              + "  TESS " + ", ".join(f"{q} {o['TESS',q][0]:.2f} +- {o['TESS',q][1]:.2f}" for q in ("even", "odd") if ("TESS", q) in o))
    if "--pair" in sys.argv:
        os.environ["OMP_NUM_THREADS"] = "1"
        from multiprocessing import Pool
        modes = ("planet", "pair", "uneven")
        with Pool(min(4, os.cpu_count() or 1)) as pool:
            first = pool.map(fit, [(s, m, v, 500, 1e-3) for s in S for m in modes for v in starts(m)], chunksize=1)
            best = {(s["tic"], m): min((q for q in first if q[:2] == (s["tic"], m)), key=lambda q: q[2]) for s in S for m in modes}
            last = pool.map(fit, [(s, m, best[s["tic"], m][3], 900, 1e-4) for s in S for m in modes], chunksize=1)
        c = {q[:2]: q for q in last}
        print("\nChi-square of two stars at twice the period minus that of a planet")
        for s in S:
            p = c[s["tic"], "planet"]
            print(f"TIC {s['tic']:>9}  equal stars {c[s['tic'],'pair'][2]-p[2]:.1f}, unequal dips {c[s['tic'],'uneven'][2]-p[2]:.1f}, best planet fit {p[3][2]*float(s['star_radius_rsun'])/0.1028:.2f} R_Jup, impact {abs(p[3][3]):.2f}")
