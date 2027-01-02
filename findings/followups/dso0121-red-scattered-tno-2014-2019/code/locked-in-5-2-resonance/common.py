import os, sys, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from orbit import *
# starting orbits: elements in each page's orbit viewer, or its table (a, e, i, node, peri, M, epoch JD)
PAGE = {"dso0237": (30.5783, .14694, 16.9343, 87.9826, 82.508, 278.1391, 2455973.6519928705), "dso1014": (71.4945, .52011, 17.9509, 61.232, 326.306, 358.9628, 2454797.5),
        "dso0735": (52.7911, .25517, 9.2047, 227.501, 251.83, 18.39867, 2453390.5), "dso0121": (55.0964, .41236, 12.7558, .7101, 267.029, 356.6391, 2456837.6053030556)}
CACHE = "cache"
def setup(c): global CACHE; CACHE = os.path.abspath(c); os.makedirs(CACHE, exist_ok=True); os.environ["DE440"] = get("https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp", "de440s.bsp")
def get(url, f):
    f = os.path.join(CACHE, f)
    if not os.path.exists(f): urllib.request.urlretrieve(url, f + ".part"); os.rename(f + ".part", f)
    return f
def find_root(p=None):
    if p: return p
    r = H
    while not os.path.isdir(os.path.join(r, "findings", "code")): r = os.path.dirname(r)
    return os.path.join(r, "findings", "code")
def arrays(obs_): return [np.array([o[k] for o in obs_]) for k in range(4)]
def nights(m): return np.array([np.where(np.abs(m - t) < .5)[0][0] for t in m])
def first_fit(name, obs_):
    """Least squares from the page's elements; tries them as heliocentric and as barycentric and keeps the better fit."""
    ep = PAGE[name][6]; m, ra, de, sg = arrays(obs_); jd, ob = observer(m, [o[4] for o in obs_]); best = None
    for h in (True, False):
        x, c, r, J = fit(jd, ob, ra, de, sg, from_elements(*PAGE[name][:6], ep, helio=h), ep, n=25); q = float((r**2).sum())
        if np.isfinite(q) and (best is None or q < best["chi2"]): best = dict(x=x, cov=c, r=r, chi2=q, ep=ep, jd=jd, ob=ob)
    return best
