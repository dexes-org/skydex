from pathlib import Path
import numpy as np, pandas as pd
from imscore import src


def gaia(f, g):
    # Compare the same-color G=18 source in all frames. Clip crowding and seeing-dependent aperture losses.
    a = pd.read_csv(f)
    a = a[
        a.used
        & a["BP-RP"].between(0.45, 1.95)
        & (a.snr > 30)
        & (a.flux > 0)
        & a.Gmag.between(15.5, 19.85)
    ]
    x = a["BP-RP"].to_numpy() - 1.0
    D = np.stack([x * 0 + 1, x, x * x], 1)
    z = a.Gmag.to_numpy() + 2.5 * np.log10(a.flux.to_numpy())
    keep = np.isfinite(z)
    for _ in range(7):
        c = np.linalg.lstsq(D[keep], z[keep], rcond=None)[0]
        err = np.abs(z - D @ c)
        sig = np.median(err[keep]) * 1.4826
        keep = err < max(0.06, 3.6 * sig)
    if keep.sum() < 8 or sig > 0.25:
        raise ValueError("insufficient reference stars", g.key, keep.sum(), sig)
    return c[0], sig, keep.sum()


def calrow(row, folder):
    f = folder / (src(row)[0].stem + ".csv")
    z, s, n = gaia(f, row)
    # Rough AB color term used to weight expected signals only. Same additive zero point cancels in the differencing within each band.
    dz = {
        "g": 0.38,
        "r": -0.14,
        "i": -0.32,
        "z": -0.36,
        "VR": 0.06,
        "u": 1.46,
        "Y": -0.43,
    }
    return z + dz[row.band], s, n


def rel(g, folder):
    vals = [calrow(r, folder) for r in g.itertuples()]
    x = g.copy()
    x[["relzero", "photmad", "photn"]] = np.asarray(vals)
    return x
