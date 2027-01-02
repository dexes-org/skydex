"""Remeasure both 2023 positions with the empirical PSF using the MPC + 2014 orbit as the local start."""

from imscore import Image, inputs, pd, np, norm, Path
from scipy.optimize import minimize

g, f = inputs("full28")
q = pd.read_csv("duo/apr28/forecast.csv")
q = q[q.label.eq("2014+MPC")].set_index("key")
old = pd.read_csv("duo/GJ/input.csv").set_index("key")
out = []
for r in g[g.date.eq("2023-06-16")].itertuples():
    a = q.loc[r.key]
    o = Image(r, f)
    origin = np.array([r.pra, r.pde])
    off = (np.array([a.std_ra, a.std_dec]) - origin) * o.deg + [a.dE, a.dN]
    z = minimize(
        lambda x: -o.grid(x[None, :])[0],
        off,
        method="Nelder-Mead",
        bounds=list(zip(off - 0.71, off + 0.71)),
        options=dict(xatol=0.0002, fatol=1e-6),
    )
    fit = origin + z.x / o.deg
    oc = z.x - off
    delta = norm((fit - old.loc[r.key, ["ra", "dec"]].to_numpy(float)) * o.deg)
    out.append([r.key, *fit, -z.fun, *oc, delta])
df = pd.DataFrame(out, columns="key ra dec snr east north change_arcsec".split())
print(df.to_string(index=False))
df.to_csv("work/check2023.csv", index=False)
