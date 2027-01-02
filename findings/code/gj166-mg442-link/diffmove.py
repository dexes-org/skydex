"""Null a constant sky by projecting its PSF-convolved Fourier mode out of aligned exposures. Real CCD noise requires empirical controls."""

from imscore import *
from scipy.fft import fft2, ifft2, fftfreq, next_fast_len
from scipy.ndimage import binary_erosion
from scipy.special import expit
import time


def grid_image(o, pix, step, width):
    # Sample native grid by bicubic interpolation. Input images are well sampled (>= 2.7 pixels FWHM).
    qx = next_fast_len(int(np.ceil(2 * width[0] / step)) + 2)
    qy = next_fast_len(int(np.ceil(2 * width[1] / step)) + 2)
    xx = np.arange(qx) - qx // 2
    yy = np.arange(qy) - qy // 2
    dx, dy = np.meshgrid(xx * step, yy * step)
    off = np.stack([dx, dy], axis=2) - pix
    # Evaluate the CCD WCS locally on a low-degree grid, then interpolate the smooth inverse.
    from scipy.interpolate import RectBivariateSpline

    U = np.linspace(dx.min(), dx.max(), 16)
    V = np.linspace(dy.min(), dy.max(), 16)
    uv = o.xy(np.stack(np.meshgrid(U, V), axis=-1) - pix)
    pos = np.stack(
        [
            RectBivariateSpline(V, U, uv[:, :, k])(yy * step, xx * step)
            for k in range(2)
        ],
        axis=2,
    )
    # Cross-check the interpolation error before projecting.
    mid = pos[::149, ::133] - o.xy(off[::149, ::133])
    if norm(mid).max() > 0.003:
        raise ValueError("warp tolerance")
    ix1, iy1 = np.floor(pos.min((0, 1))).astype(int) - 8
    ix2, iy2 = np.ceil(pos.max((0, 1))).astype(int) + 9
    ix1 = max(ix1, 0)
    iy1 = max(iy1, 0)
    sub = o.im[iy1:iy2, ix1:ix2].copy()
    mask = ~np.isfinite(sub)
    if mask.any():
        sub[mask] = np.nanmedian(sub)
    pixmap = np.stack([pos[:, :, 1] - iy1, pos[:, :, 0] - ix1])
    im = map_coordinates(sub, pixmap, order=3, mode="constant", cval=np.nan)
    bad = ~np.isfinite(im)
    if mask.any():
        bad |= map_coordinates(mask, pixmap, order=0, cval=1)
    # Guard malformed, missing and clipped pixels. No sigma-clipping in a target aperture.
    sky = np.nanmedian(im[::3, ::3])
    im -= sky
    im[bad] = 0
    sig = mad(im[~bad])
    if sig <= 0 or not np.isfinite(sig):
        raise ValueError("no data")
    edge = np.minimum.reduce(
        [
            pos[:, :, 0],
            pos[:, :, 1],
            o.im.shape[1] - 1 - pos[:, :, 0],
            o.im.shape[0] - 1 - pos[:, :, 1],
            qx / 2 - abs(dx / step),
            qy / 2 - abs(dy / step),
        ]
    ).astype("f")
    if bad.any():
        edge = np.minimum(edge, distance_transform_edt(~bad))
    apod = np.sin(np.clip(edge / 22, 0, 1) * np.pi / 2) ** 2
    # Normalized empirical fixed-point PSF in the common projection.
    rad = 22
    gx, gy = np.meshgrid(
        np.arange(-rad, rad + 1) * step, np.arange(-rad, rad + 1) * step
    )
    loc = np.stack([gx, gy], axis=-1) @ o.mat
    cen = o.tpl.shape[0] // 2
    P = map_coordinates(
        o.tpl,
        np.stack([loc[:, :, 1], loc[:, :, 0]]) + cen,
        order=3,
        mode="constant",
        cval=0.0,
    )
    P /= P.sum()
    kernel = np.zeros_like(im)
    kernel[np.arange(-rad, rad + 1)[:, None], np.arange(-rad, rad + 1)] = P
    fac = (step / o.scale) ** 2
    noise = float(o.stat["skyrms"] * np.sqrt(fac))
    return im * fac * apod, edge, noise, kernel, float(sky), float(sig)


def spectrum(d, select=None, offsets=None, images=None):
    # Model in pixel units: F_j P_j(k) exp(-i k·u_j) for a moving point and F_j P_j(k) B(k) for the sky.
    if select is None:
        select = np.arange(len(d["img"]))
    use = np.asarray(select)
    if offsets is None:
        offsets = d["shift"]
    if images is None:
        images = d["img"]
    sh = offsets[use] / d["step"]
    base = images[use]
    h, w = base.shape[1:]
    kx = fftfreq(w)[None, None, :]
    ky = fftfreq(h)[None, :, None]
    filt = fft2(d["psf"][use], axes=(-2, -1))
    A = filt * (10 ** (0.4 * (d["zpt"][use] - 24.0)) / d["noise"][use])[:, None, None]
    change = np.exp(
        -2j * np.pi * (kx * sh[:, 0, None, None] + ky * sh[:, 1, None, None])
    )
    J = fft2(base, axes=(-2, -1)) / d["noise"][use][:, None, None]
    # Singular projection in each independent band, never mix bands in the static background.
    e = np.zeros((h, w), complex)
    raw = e.copy()
    inf = inf0 = 0.0
    runs = []
    for band in set(d["filt"][use]):
        active = d["filt"][use] == band
        if active.sum() < 2:
            continue
        F = A[active]
        data = J[active]
        U = change[active]
        R = F * U * 10 ** (-0.4 * (d["mag"][use][active, None, None] - 24.0))
        P = (np.conj(F) * F).real.sum(0)
        C = (np.conj(F) * R).sum(0) / np.maximum(P, 1.0e-18 * P.max())
        M = R - F * C
        # The projected filter is already orthogonal to the unknown stationary sky.
        e += (np.conj(M) * data).sum(0)
        raw += (np.conj(R) * data).sum(0)
        I = (np.abs(M) ** 2).sum(0).mean()
        I0 = (np.abs(R) ** 2).sum(0).mean()
        inf += I
        inf0 += I0
        runs.extend(use[active])
    if not runs or inf < 1.0e-5:
        raise ValueError("no motion information")
    score = ifft2(e).real / np.sqrt(inf)
    ref = ifft2(raw).real / np.sqrt(inf0)
    return dict(
        motion=score,
        ordinary=ref,
        expect=np.sqrt(inf),
        raw=np.sqrt(inf0),
        use=np.array(runs),
    )


def evaluate(d, r, pattern):
    step = d["step"]
    h, w = r["motion"].shape
    row = pattern.reshape(-1, 2) / step + np.array([w // 2, h // 2])
    px = row.T[::-1]
    good = np.ones(len(row), bool)
    for a in r["use"]:
        ok = (
            map_coordinates(
                d["edge"][a],
                px + (d["shift"][a, ::-1] / step)[:, None],
                order=1,
                cval=0.0,
            )
            > 25
        )
        good &= ok

    def e(k):
        v = map_coordinates(r[k], px, order=3, cval=np.nan)
        v[~good] = np.nan
        return v.reshape(pattern.shape[:-1])

    return e("motion"), e("ordinary")
