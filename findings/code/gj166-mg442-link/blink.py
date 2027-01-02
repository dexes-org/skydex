"""Scientific data plot, each panel is a registered DECam cutout at a fixed sky location.
North up, east left. Retrieve instcal detector data, resample once, smooth with a common 0.17" sigma Gaussian.
No synthetic source, subtraction, or image warping beyond astrometric reprojection. Stretches shared between frames.
"""

from pathlib import Path
import numpy as np, pandas as pd, sys

ap = Path("duo/apr28")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image as Raster
from io import BytesIO
from astropy.time import Time
from scipy.ndimage import gaussian_filter
import json


def extract():
    from details import inputs, Image, mad, map_coordinates

    a = pd.read_csv(ap / "exposure.csv")
    b = pd.read_csv("duo/GJ/input.csv")
    b["date"] = "2023-06-16"
    g, f = inputs("full28")
    p = pd.concat([a, b], ignore_index=True)
    extra = []
    mat = []
    for day, part in p[~p.date.eq("2014-04-23")].groupby("date"):
        w = 16.0 if day.startswith("2023") else 9.0
        part = part.iloc[[0, -1]]
        center = part[["ra", "dec"]].mean().to_numpy()
        deg = 3600 * np.array([np.cos(np.radians(center[1])), 1.0])
        grid = (np.arange(144) - 71.5) * w / 144
        shift = np.stack(np.meshgrid(-grid, grid), -1)
        for row in part.itertuples():
            x = g[g.key.eq(row.key)]
            r = next(x.itertuples())
            o = Image(r, f)
            o.point = center
            o.deg = deg
            xy = o.xy(shift)
            x0, y0 = xy.min((0, 1)).astype(int) - 16
            x1, y1 = np.ceil(xy.max((0, 1))).astype(int) + 17
            sam = o.im[y0:y1, x0:x1].astype("f8")
            m = np.nanmedian(sam)
            if not np.isfinite(sam).all():
                raise ValueError()
            sigma = mad(sam.ravel())
            src2 = gaussian_filter((sam - m) / sigma, 0.17 / o.scale)
            v = map_coordinates(
                src2, (xy - [x0, y0])[:, :, ::-1].transpose(2, 0, 1), order=3
            )
            a, b = (np.array([row.ra, row.dec]) - center) * deg
            extra.append(
                [
                    day,
                    row.key,
                    row.mjd,
                    Time(row.mjd, format="mjd").isot[11:19],
                    -a,
                    b,
                    w,
                    center[0],
                    center[1],
                ]
            )
            mat.append(v)
    pd.DataFrame(
        extra,
        columns="date key mjd clock west north width center_ra center_dec".split(),
    ).to_csv(ap / "cutouts.csv", index=False)
    for i, a in enumerate(mat):
        np.savetxt(ap / f"field{i}.csv", a.astype("f4"), delimiter=",", fmt="%.8g")


def render():
    im = np.array([np.loadtxt(ap / f"field{i}.csv", delimiter=",") for i in range(8)])
    info = pd.read_csv(ap / "cutouts.csv")
    cc = LinearSegmentedColormap.from_list(
        "photons",
        ["#040813", "#071122", "#14283f", "#476582", "#80a5c4", "#ecf7ff", "#ffffff"],
        N=512,
    )
    frames = []
    for k in range(2):
        fig = plt.figure(figsize=(5.12, 5.12), dpi=110, facecolor="#080f1c")
        for j, i in enumerate(range(k, 8, 2)):
            row = info.iloc[i]
            left = 0.007 + (j % 2) * 0.50
            bottom = 0.008 + (1 - j // 2) * 0.498
            ax = fig.add_axes([left, bottom, 0.486, 0.445])
            w = row.width
            h = w * 0.445 / 0.486
            ax.imshow(
                im[i],
                vmin=-1.25,
                vmax=2.35,
                cmap=cc,
                extent=(-w / 2, w / 2, -w / 2, w / 2),
                origin="lower",
                interpolation="bilinear",
            )
            ax.set(ylim=(-h / 2, h / 2), xlim=(-w / 2, w / 2))
            ax.set_axis_off()
            ax.text(
                0.0,
                1.027,
                Time(row.mjd, format="mjd").strftime("%d %b %Y")
                + "   "
                + ("r" if j == 3 else "VR"),
                color="#f1f6fb",
                fontsize=9.2,
                fontweight="bold",
                transform=ax.transAxes,
            )
            ax.text(
                1.0,
                1.027,
                row.clock + " UTC",
                fontsize=8.4,
                ha="right",
                color="#8eafc2",
                transform=ax.transAxes,
            )
            b = -0.43 * h
            r = 0.41 * w
            le = 2.0 if j == 3 else 1.0
            ax.plot([r - le, r], [b, b], lw=2, color="#f9f3dc")
            ax.text(
                r - le - 0.025 * w,
                b,
                str(int(le)) + "″",
                ha="right",
                va="center",
                fontsize=8,
                color="#f9f3dc",
            )
            x, y = row.west, row.north
            ax.plot([x, x], [y + 1.0, y + 1.4], color="#ffce73", lw=1.2)
            ax.plot([x, x], [y - 1.4, y - 1.0], color="#ffce73", lw=1.2)
        file = BytesIO()
        fig.savefig(file, format="png", dpi=100)
        plt.close(fig)
        file.seek(0)
        frames.append(Raster.open(file).convert("RGB"))
    frames[0].save(
        "blink.webp",
        save_all=True,
        append_images=frames[1:],
        duration=[1100, 1100],
        loop=0,
        quality=93,
        method=6,
    )


if __name__ == "__main__":
    if "--extract" in sys.argv:
        extract()
    render()
