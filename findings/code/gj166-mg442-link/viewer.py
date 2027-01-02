"""Transform the barycentric solution to a heliocentric J2000 ecliptic osculating orbit at the fit epoch."""

from solve import *
import json


def orbit(z, t):
    p, v = eph[0, 10].compute_and_differentiate(t + 2400000.5)
    x, y = elements_to_vector(z[:3] - p / au, z[3:] - v / au)
    r = norm(x)
    gm = gmasses[0]
    a = 1 / (2 / r - y @ y / gm)
    h = np.cross(x, y)
    Evec = np.cross(y, h) / gm - x / r
    e = norm(Evec)
    inc = np.degrees(np.arccos(unit(h)[2]))
    f = unit(np.cross([0, 0, 1.0], h))
    l = np.cross(unit(h), f)
    node = np.degrees(np.arctan2(f[1], f[0])) % 360
    peri = np.degrees(np.arctan2(l @ Evec, f @ Evec)) % 360
    E = np.arctan2(x @ y / np.sqrt(gm * a), 1.0 - r / a)
    M0 = np.degrees(E - e * np.sin(E)) % 360
    return dict(
        a=a,
        e=e,
        i=inc,
        node=node,
        peri=peri,
        M0=M0,
        n=np.degrees(np.sqrt(gm / a**3)),
        epoch=t + 2400000.5,
    )


if __name__ == "__main__":
    j = pd.read_csv("duo/apr28/orbit.csv").set_index("label")
    z = j.loc["all", "X Y Z VX VY VZ".split()].to_numpy(float)
    print(json.dumps(orbit(z, T)))
