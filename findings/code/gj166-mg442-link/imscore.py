"""Pixel-level tests of predicted motions using instrument stars and sky from the same field."""

from imcal import *
from scipy.ndimage import (
    gaussian_filter,
    maximum_filter,
    spline_filter,
    map_coordinates,
)
from scipy.signal import oaconvolve


def deterministic(s):
    return int(hashlib.sha256(s.encode()).hexdigest()[:8], 16)


class Image:
    def __init__(self, r, folder):
        self.r = r
        path, cat = src(r)
        f = np.load(folder / (path.stem + ".npz"))
        self.stat = json.loads(str(f["stat"]))
        self.C = f["C"]
        self.tpl = f["tpl"]
        self.uv = f["uv"]
        self.uv0 = self.uv + self.C[0]
        with fits.open(path, memmap=False) as h:
            assert (
                self.stat["sha"]
                == hashlib.file_digest(open(path, "rb"), "sha256").hexdigest()
            )
            self.w = WCS(h[1].header)
            self.header = h[0].header
            self.im = h[1].data.astype("f4")
        self.zero = self.stat["zero"]
        self.fw = self.stat["fw"]
        self.scale = self.stat["scale"]
        self.sigma = self.fw / 2.35482
        self.mjd = r.mjd
        self.point = np.array([r.pra, r.pde])
        self.deg = np.array([np.cos(np.deg2rad(r.pde)), 1]) * 3600
        self.mat = np.stack([self.xy(o) for o in np.eye(2)]) - self.uv0

    def xy(self, offset):
        pos = np.asarray(offset)
        g = self.point + pos.reshape(-1, 2) / self.deg
        u = self.w.all_world2pix(g, 0)
        shape = np.column_stack([np.ones(len(u)), (u - self.uv[None, :]) / 800.0])
        return (u + shape @ self.C).reshape(pos.shape)

    def grid(self, x):
        if not hasattr(self, "map"):
            self.make()
        px = self.xy(x)
        return self.read(px)

    def make(self):
        a = self.im
        bad = ~np.isfinite(a)
        if bad.any():
            a = a.copy()
            a[bad] = np.nanmedian(a[::6, ::6])
        self.sky = np.median(a[::5, ::5])
        noise = mad(a[::5, ::5])
        t = self.tpl.astype("f8")
        h = t.shape[0] // 2
        u, v = np.mgrid[-h : h + 1, -h : h + 1]
        disk = np.hypot(u, v) <= max(9.0, min(14.0, 2.8 * self.fw / self.scale))
        X = np.column_stack([np.ones(disk.sum()), u[disk], v[disk]])
        kernel = np.zeros_like(t)
        kernel[disk] = t[disk] - X @ np.linalg.lstsq(X, t[disk], rcond=None)[0]
        kernel /= np.sum(kernel * t)
        self.kernel = kernel
        y = oaconvolve(a - self.sky, kernel[::-1, ::-1].astype("f4"), mode="same")
        use = y[30:-30:4, 30:-30:4]
        bias = np.nanmedian(use)
        # No centering correction to flux. Take larger global empty-sky scatter or nominal instrumental white-noise error.
        self.bg = noise
        self.bias = float(bias)
        self.ferr = max(0.1, noise * norm(kernel.ravel()), mad(use))
        self.map = spline_filter(y, order=3, output=np.float32)
        self.mask = maximum_filter(bad, size=2 * h + 1) if bad.any() else None

    def read(self, px):
        x = px.reshape(-1, 2)
        out = map_coordinates(
            self.map, x.T[::-1], order=3, mode="constant", cval=np.nan, prefilter=False
        )
        ok = (
            (x.min(1) > 18)
            & (x[:, 0] < self.im.shape[1] - 19)
            & (x[:, 1] < self.im.shape[0] - 19)
        )
        if self.mask is not None:
            ok &= ~map_coordinates(
                self.mask, x.T[::-1], order=0, mode="constant", cval=1
            )
        out[~ok] = np.nan
        return out.reshape(px.shape[:-1]) / self.ferr
