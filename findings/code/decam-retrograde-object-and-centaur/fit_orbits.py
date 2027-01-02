#!/usr/bin/env python3
"""Fit the orbits of OS16 and OS17 to their positions, and leave out one night at a time.

Needs numpy, scipy, astropy and rebound. Positions are barycentric ICRF, in au and days.
states.json holds the Sun and giant planets at the fit epoch and a starting orbit.
"""
import json, pathlib
import numpy as np, rebound
from astropy.coordinates import EarthLocation, get_body_barycentric_posvel
from astropy.time import Time
import astropy.units as u
from astropy.utils import iers
from scipy.optimize import least_squares

iers.conf.auto_download = False
HERE = pathlib.Path(__file__).parent
K = 0.01720209895
MASS = dict(sun=1.0, jupiter=9.547919e-4, saturn=2.858857e-4, uranus=4.366244e-5, neptune=5.151389e-5)
CTIO = EarthLocation.from_geodetic(-70.80653 * u.deg, -30.16967 * u.deg, 2235 * u.m)
LIGHT = 173.1446327
AS = 206264.806


def observer(mjd_utc):
    t = Time(mjd_utc, format="mjd", scale="utc", location=CTIO)
    site = CTIO.get_gcrs_posvel(t)[0].xyz.to_value(u.au).T
    return t.tdb.mjd, get_body_barycentric_posvel("earth", t)[0].xyz.to_value(u.au).T + site


def simulate(x, state):
    sim = rebound.Simulation()
    sim.G = K * K
    sim.t = state["epoch_mjd_tdb"]
    for name, m in MASS.items():
        b = state["bodies"][name]
        sim.add(m=m, x=b[0], y=b[1], z=b[2], vx=b[3], vy=b[4], vz=b[5])
    sim.add(m=0, x=x[0], y=x[1], z=x[2], vx=x[3], vy=x[4], vz=x[5])
    return sim


def predict(x, state, t, obs):
    sim = simulate(x, state)
    out = np.empty((len(t), 2))
    for i in np.argsort(t):
        sim.integrate(t[i])
        p = sim.particles[-1]
        pos, vel = np.array(p.xyz), np.array(p.vxyz)
        d = pos - obs[i]
        for _ in range(3):
            d = pos - vel * np.linalg.norm(d) / LIGHT - obs[i]
        out[i] = np.arctan2(d[1], d[0]), np.arcsin(d[2] / np.linalg.norm(d))
    return out


def residuals(x, state, t, obs, ra, dec):
    p = predict(x, state, t, obs)
    dra = (ra - p[:, 0] + np.pi) % (2 * np.pi) - np.pi
    return np.c_[dra * np.cos(dec), dec - p[:, 1]] * AS


def elements(x, state):
    s = np.array(state["bodies"]["sun"])
    p, v = np.array(x[:3]) - s[:3], np.array(x[3:]) - s[3:]
    eps = np.radians(23.4392911)
    rot = np.array([[1, 0, 0], [0, np.cos(eps), np.sin(eps)], [0, -np.sin(eps), np.cos(eps)]])
    p, v = rot @ p, rot @ v
    r = np.linalg.norm(p)
    a = 1 / (2 / r - v @ v / K**2)
    h = np.cross(p, v)
    e = np.linalg.norm(np.cross(v, h) / K**2 - p / r)
    return np.array([a, e, np.degrees(np.arccos(h[2] / np.linalg.norm(h))), a * (1 - e), r])


def fit(x0, state, t, obs, ra, dec, sig):
    scale = np.r_[[1e-2] * 3, [1e-5] * 3]
    f = lambda z: (residuals(x0 + z * scale, state, t, obs, ra, dec) / sig[:, None]).ravel()
    s = least_squares(f, np.zeros(6), x_scale="jac", diff_step=1e-4, method="trf")
    _, w, vt = np.linalg.svd(s.jac, full_matrices=False)
    cov = (vt.T / w**2) @ vt
    return x0 + s.x * scale, cov * np.outer(scale, scale), 2 * s.cost


if __name__ == "__main__":
    states = json.loads((HERE / "states.json").read_text())
    rng = np.random.default_rng(0)
    for name, state in states.items():
        d = np.genfromtxt(HERE / f"positions_{name.lower()}.csv", delimiter=",", names=True, dtype=None, encoding="utf8")
        t, obs = observer(d["mjd_utc_mid"])
        ra, dec, sig = np.radians(d["ra"]), np.radians(d["dec"]), d["sigma_arcsec"]
        x, cov, chi2 = fit(np.array(state["start"]), state, t, obs, ra, dec, sig)
        res = residuals(x, state, t, obs, ra, dec)
        print(f"\n{name}: {len(t)} positions, chi2 {chi2:.1f}, rms {np.sqrt((res**2).mean()):.2f} arcsec")
        draws = np.array([elements(z, state) for z in rng.multivariate_normal(x, cov, 400)])
        lo, hi = np.percentile(draws, [16, 84], axis=0)
        for k, (lab, v) in enumerate(zip(["a (au)", "e", "i (deg)", "q (au)", "distance (au)"], elements(x, state))):
            print(f"  {lab:14s}{v:9.3f}   68% range {lo[k]:.3f} to {hi[k]:.3f}")
        night = np.floor(d["mjd_utc_mid"] - 0.7).astype(int)
        for n in np.unique(night):
            keep = night != n
            y, _, _ = fit(x, state, t[keep], obs[keep], ra[keep], dec[keep], sig[keep])
            miss = residuals(y, state, t[~keep], obs[~keep], ra[~keep], dec[~keep]).mean(0)
            print(f"  without MJD {n + 1}: that night is {np.hypot(*miss):.2f} arcsec from the prediction, i = {elements(y, state)[2]:.2f}")
