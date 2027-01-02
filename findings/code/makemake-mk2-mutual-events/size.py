"""Diameter of MK2 from the depth of the dips. Needs numpy and check.py; takes a few seconds.

    python3 size.py

Every diameter from 0 to 450 km is tried on 400 orbits that fit MK2's Hubble positions. mk2_paths.csv holds how far MK2 (disk) and its shadow lie
from the middle of Makemake's disk on each night. Each body hides the light of the part it covers, and the same fit as in check.py removes Makemake's
normal brightness. The likelihood is averaged over the orbits, with every diameter taken as equally likely beforehand.
"""
import numpy as np

from check import Nights, measured_scatter, table

MAKEMAKE = 715.                       # km, radius
DIAMETERS = np.arange(0, 452, 4.)     # km
ORBITS = 400
MASS = 5.2e18                         # kg, Haden Wasserbaech, skydex.org/makemake-moon-mass
MAG_DIFFERENCE, ALBEDO = 7.8, .82     # MK2 against Makemake (Parker et al. 2016), and Makemake's geometric albedo


def hidden(apart, diameter, darkening):
    """Share of Makemake's light behind a small disk. Brightness falls to the edge as cosine**darkening: 0 is an even disk, 1 a matt white ball."""
    if diameter == 0:
        return np.zeros_like(apart)
    small, steps = diameter/2, 24
    r = small*np.sqrt((np.arange(steps)+.5)/steps)
    turn = 2*np.pi*(np.arange(48)+.5)/48
    x, y = np.outer(r, np.cos(turn)).ravel(), np.outer(r, np.sin(turn)).ravel()
    grid = np.linspace(0, MAKEMAKE+small, 400)
    height = 1-((grid[:, None]+x)**2+y**2)/MAKEMAKE**2
    light = np.where(height > 0, np.clip(height, 1e-12, None)**(darkening/2), 0.).mean(1)
    return np.interp(apart, grid, light, right=0.)*(small/MAKEMAKE)**2*(darkening+2)/2


def losses(n, darkening=0., bodies=("disk_km", "shadow_km")):
    """Magnitudes lost for every orbit, diameter and night."""
    rows = table("mk2_paths.csv")
    orbit, night = (np.array([int(r[k]) for r in rows]) for k in ("orbit", "night"))
    out = np.zeros((ORBITS, len(DIAMETERS), len(n.rows)))
    for body in bodies:
        apart = np.array([float(r[body] or np.inf) for r in rows])
        for j, d in enumerate(DIAMETERS):
            out[orbit, j, night] += hidden(apart, d, darkening)
    return -2.5*np.log10(1-out)


def size(n, scatter, loss, keep):
    """Median, 68% and 95% ranges of the diameter."""
    B = n.base[keep]
    W = np.linalg.inv(n.covariance(scatter)[np.ix_(keep, keep)])
    M = W-W@B@np.linalg.pinv(B.T@W@B)@B.T@W
    left = n.mag[keep]-loss[:, :, keep]
    misfit = ((left@M)*left).sum(2)
    chance = np.exp(-(misfit-misfit.min())/2).mean(0)
    below = np.cumsum(chance/chance.sum())
    return [int(DIAMETERS[np.searchsorted(below, x)]) for x in (.5, .16, .84, .025, .975)]


def show(title, s):
    print(f"{title:44s} {s[0]} km, 68% {s[1]}-{s[2]}, 95% {s[3]}-{s[4]}")


def main():
    n = Nights("nights.csv")
    scatter, even = measured_scatter(n, n.mag), losses(n)
    answer = size(n, scatter, even, n.every)
    show("all nights", answer)
    show("three new events alone", size(n, scatter, even, n.fresh))
    for k in np.where(n.deep)[0]:
        show("without "+n.date[k], size(n, scatter, even, np.arange(len(n.rows)) != k))
    show("without 2013-04-30", size(n, scatter, even, np.array(n.date) != "2013-04-30"))
    for darkening in (.2, .4, 1.):
        show(f"edge darkening, cosine**{darkening}", size(n, scatter, losses(n, darkening), n.every))
    for body, title in (("disk_km", "MK2 alone, no shadow"), ("shadow_km", "shadow alone, no MK2")):
        show(title, size(n, scatter, losses(n, bodies=(body,)), n.every))
    for d in answer[:3]:
        print(f"{d} km: albedo {ALBEDO*10**(-.4*MAG_DIFFERENCE)*(2*MAKEMAKE/d)**2:.3f}, density {MASS/(np.pi/6*(d*1e3)**3)/1e3:.2f} g/cm3")


if __name__ == "__main__":
    main()
