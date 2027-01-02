"""Two more checks, after audit.py: the first four orbits run for 50 million years, and (DSO0735) the lock without the single 2018 exposure, 11 orbits for 2 million years.
Usage: python3 longer.py NAME --cache DIR --out DIR      NAME: dso0735 or dso0121. Writes longer.json. About 8 minutes."""
import argparse, json, pickle, subprocess, sys, os
ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out"); ap.add_argument("--positions"); ap.add_argument("--reuse-runs", action="store_true"); A = ap.parse_args()
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import common; from common import *
n = A.name; setup(A.cache); C_ = common.CACHE; p, q = {"dso0735": (7, 3), "dso0121": (5, 2)}[n]; R = {}
def run(orbits, f, T, k, step):
    f = f"{C_}/{f}"
    if not (A.reuse_runs and os.path.exists(f)): subprocess.run([sys.executable, f"{H}/dyn.py", "main", f"{C_}/{orbits}", f, str(T), "0", str(k)], env={**os.environ, "STEP": str(step)}, stdout=subprocess.DEVNULL, check=True)
    z = np.load(f); E = z["E"].astype(float); w = np.degrees((p*E[..., 3] - q*z["N"][:, None, 0] - (p - q)*E[..., 4]) % (2*np.pi)); s = np.sort(w, 0); gap = np.diff(np.vstack([s, s[:1] + 360]), axis=0).max(0); K = len(w)//10
    return dict(million_years=T, orbits=int(w.shape[1]), n_locked_whole_run=int((gap >= 30).sum()), half_swing=[round(float(v), 1) for v in np.ptp(w, axis=0)/2], half_swing_by_tenth=[[round(float(np.ptp(w[i*K:(i + 1)*K, j])/2)) for i in range(10)] for j in range(w.shape[1])], a_change=[round(float(v), 2) for v in np.ptp(E[..., 0], axis=0)])
R["long"] = run(f"{n}_orbits.pkl", f"long_{n}_0.npz", 50, 4, 1000)
if n == "dso0735":
    F = first_fit(n, [o for o in load(n, find_root(A.positions)) if o[0] < 58000]); pickle.dump({"main": dict(x=F["x"], cov=F["cov"], ep=F["ep"])}, open(f"{C_}/no2018.pkl", "wb"))
    R["without_2018"] = dict(a=round(float(elements(F["x"], F["ep"])["a"]), 4), a_error=round(float(np.std([elements(s, F["ep"])["a"] for s in np.random.default_rng(3).multivariate_normal(F["x"], F["cov"], 200)])), 4), **run("no2018.pkl", "no2018_main_0.npz", 2, 11, 500))
json.dump(R, open(f"{A.out}/longer.json", "w"), indent=1); print(json.dumps(R))
