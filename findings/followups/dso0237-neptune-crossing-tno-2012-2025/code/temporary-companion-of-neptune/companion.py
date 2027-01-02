"""DSO0237 and Neptune over the 100,000 years before and after today, saved every 50 years. Run audit.py dso0237 first (it writes the orbits).
Usage: python3 companion.py --cache DIR --out DIR      Writes companion.json. About 1 minute."""
import argparse, json, pickle, subprocess, sys, os
ap = argparse.ArgumentParser(); ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out"); A = ap.parse_args()
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import common; from common import *
setup(A.cache); C_ = common.CACHE; W = pickle.load(open(f"{C_}/dso0237_orbits.pkl", "rb"))
c_ = lambda ch: int(ch) if ch.isdigit() else ord(ch) - 55; epoch = lambda e_: Time(f"{c_(e_[0])*100 + int(e_[1:3])}-{c_(e_[3]):02d}-{c_(e_[4]):02d}", scale="tt").jd
l = [l for l in open(f"{C_}/Distant.txt") if l[166:194].strip().endswith("2007 RW10")][0]; e_ = epoch(l[20:25]); W = {"main": W["main"], "half": W["half_step"], "rw10": dict(X=np.array([from_elements(float(l[92:103]), float(l[70:79]), float(l[59:68]), float(l[48:57]), float(l[37:46]), float(l[26:35]), e_)]), ep=e_)}
pickle.dump(W, open(f"{C_}/companion_orbits.pkl", "wb")); P = []
for k, b, dt, n in (("main", "", "180", 41), ("main", "1", "180", 41), ("rw10", "", "180", 1), ("rw10", "1", "180", 1), ("half", "", "90", 1), ("half", "1", "90", 1)):
    f = f"{C_}/companion_{k}{b}.npz"; P.append((k + b, f, subprocess.Popen([sys.executable, f"{H}/dyn.py", k, f"{C_}/companion_orbits.pkl", f, "0.1", "0", str(n)], env={**os.environ, "STEP": "50", "DT": dt, "BACK": b}, stdout=subprocess.DEVNULL)))
R = {}
def until(u):
    """First time (index) at which the angle sets out on 2.5 turns or more without turning back (a horseshoe with a stop beside Neptune needs up to 2): from then on it circulates and the object is no companion of Neptune."""
    hi = lo = u[0]; ih = il = 0
    for i, v in enumerate(u):
        if v > hi: hi, ih = v, i
        if v < lo: lo, il = v, i
        if v - lo >= 900: return il
        if hi - v >= 900: return ih
        if v < hi - 60 and il < ih: lo, il = v, i      # turned back: start again from the new extreme
        if v > lo + 60 and ih < il: hi, ih = v, i
    return len(u) - 1
for k, f, p in P:
    assert p.wait() == 0; z = np.load(f); E = z["E"].astype(float); t = np.abs(z["t"])/1e3; w = np.degrees((E[..., 3] - z["N"][:, None, 0]) % (2*np.pi)); u = np.degrees(np.unwrap(np.radians(w), axis=0)); T = np.array([t[until(u[:, j])] for j in range(u.shape[1])]); near0 = ((w < 60) | (w > 300)).mean(0)
    R[k] = dict(direction="past" if k.endswith("1") else "future", orbits=u.shape[1], companion_until_kyr_best=round(float(T[0]), 1), companion_until_kyr_percentiles_10_50_90=[round(float(v), 1) for v in np.percentile(T, [10, 50, 90])], n_companion_at_kyr={str(v): int((T >= v).sum()) for v in (5, 10, 20, 50, 99)}, first_leaves_90deg_of_neptune_kyr=round(float(t[np.argmax((w[:, 0] > 90) & (w[:, 0] < 270))]), 1), angle_today=round(float(w[0, 0]), 1), a_range_first_10kyr_best=[round(float(E[t <= 10, 0, 0].min()), 2), round(float(E[t <= 10, 0, 0].max()), 2)], share_within_60deg_of_neptune_first_10kyr=round(float(((w[t <= 10] < 60) | (w[t <= 10] > 300))[:, 0].mean()), 2), angle_range_first_5kyr_best=[round(float(w[t <= 5, 0].min()), 1), round(float(w[t <= 5, 0].max()), 1)])
json.dump(R, open(f"{A.out}/companion.json", "w"), indent=1); print(json.dumps(R, indent=0))
