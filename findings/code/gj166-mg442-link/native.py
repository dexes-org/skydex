"""Alternative centroid test, native pixels, no difference images, fixed circular Gaussian matched to seeing and a fitted plane.
Start the fit at the original predicted location, keep all fitted centroids, including failures.
"""

from details import *
from scipy.optimize import least_squares


def rerun():
    g, f = data()
    h = pd.read_csv(ap / "exposure.csv").set_index("key")
    rows = []
    for r in g.itertuples():
        o = Image(r, f)
        deg = np.array([np.cos(np.deg2rad(r.std_dec)), 1.0]) * 3600.0
        o.deg = deg
        o.point = np.array([r.std_ra, r.std_dec])
        x0, y0 = o.xy(np.zeros(2))
        p, q = np.meshgrid(
            np.arange(-10, 11) + round(x0), np.arange(-10, 11) + round(y0)
        )
        stamp = o.im[q, p].astype("f8")
        a = stamp - np.median(stamp)
        a /= mad(a.ravel())
        sig = o.fw / (2.35482 * o.scale)

        def res(par):
            x, y = o.xy(par[:2])
            amp, z, fx, fy = par[2:]
            return (
                a
                - z
                - fx * (p - x0)
                - fy * (q - y0)
                - amp * np.exp(-0.5 * ((p - x) ** 2 + (q - y) ** 2) / sig**2)
            ).ravel()

        v = least_squares(
            res,
            [0, 0, 4.0, 0.0, 0.0, 0.0],
            bounds=(
                [-2, -2, 0, -np.inf, -np.inf, -np.inf],
                [2, 2, np.inf, np.inf, np.inf, np.inf],
            ),
        )
        err = (np.linalg.pinv(v.jac.T @ v.jac).diagonal()) ** 0.5
        ref = h.loc[r.key, ["east", "north"]].to_numpy(float)
        rows.append(
            [
                r.date,
                r.key,
                r.mjd,
                *v.x[:2],
                v.x[2] / err[2],
                *err[:2],
                *ref,
                norm(v.x[:2] - ref),
                v.cost * 2 / 435,
            ]
        )
    t = pd.DataFrame(
        rows,
        columns="date key mjd east north nominal_snr eerr nerr diff_e diff_n deviation reduced_stat".split(),
    )
    t.to_csv(ap / "native.csv", index=False)
    print(
        t.groupby("date")[["east", "north", "deviation", "nominal_snr", "reduced_stat"]]
        .median()
        .round(3)
    )
    print(t[t.date != "2014-04-23"].deviation.describe())


if __name__ == "__main__":
    rerun()
