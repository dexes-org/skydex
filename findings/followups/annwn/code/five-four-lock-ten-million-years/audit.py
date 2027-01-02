"""Independent audit of a trans-Neptunian finding from its published positions. Usage:
  python3 audit.py NAME --cache DIR --out DIR [--extra new_positions.csv]      NAME: annwn, zoe-pf, dso1025 or shcg009
1 fits the orbit; 2 predicts each night from the others, and late nights from early ones; 3 moves one night on purpose (must be rejected);
4 runs the best orbit and 40 variations drawn from the fit's covariance 10 million years forward; 5 repeats that for control orbits; 6 compares with every object on the Minor Planet Center's distant list.
Writes results.json and NAME_dyn.npz. About 5 minutes on 4 cores."""
import argparse, json, pickle, subprocess, sys, os, urllib.request
ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out"); ap.add_argument("--positions", default=None, help="folder findings/code of the repository"); ap.add_argument("--extra"); A = ap.parse_args()
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); C_ = os.path.abspath(A.cache); O_ = os.path.abspath(A.out); os.makedirs(C_, exist_ok=True); os.makedirs(O_, exist_ok=True)
def get(url, f):
    f = os.path.join(C_, f)
    if not os.path.exists(f): urllib.request.urlretrieve(url, f + ".part"); os.rename(f + ".part", f)
    return f
os.environ["DE440"] = get("https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp", "de440s.bsp")
from orbit import *
root = A.positions
if root is None:
    root = H
    while not os.path.isdir(os.path.join(root, "findings", "code")): root = os.path.dirname(root)
    root = os.path.join(root, "findings", "code")
START = {"annwn": (34.819, .1295, 3.236, None), "zoe-pf": (63.73, .428, 30.364, None)}
name = A.name; obs_ = load(name, root); R = {"object": name}
if A.extra: obs_ = sorted(obs_ + [(float(r["mid_mjd_utc"]), float(r["ra_deg"]), float(r["dec_deg"]), float(r["err_arcsec"]), "568", r["exposure"]) for r in csv.DictReader(open(A.extra))])
# starting orbits: heliocentric elements printed on each page (a, e, i, node, peri, M, epoch JD)
PAGE = {"annwn": (34.721784, .1266866, 3.236478, 158.837531, 313.077989, 303.727457, 2458774.50), "zoe-pf": (63.190324, .4233467, 30.382864, 187.076769, 264.528551, 353.111383, 2458399.82), "dso1025": (39.4085, .22692, 27.1558, 93.8845, 253.688, 51.48536, 2459257.5), "shcg009": (61.36468, .406225, 11.9439, 271.4586, 59.1770, 171.7974, 2458618.183768)}[name]
ep = PAGE[6]; x0 = from_elements(*PAGE[:6], ep, helio=name in START)
m = np.array([o[0] for o in obs_]); ra, de, sg = (np.array([o[k] for o in obs_]) for k in (1, 2, 3)); jd, ob = observer(m, [o[4] for o in obs_]); night = np.round(m - .0).astype(int) if name in START or name == "shcg009" else np.floor(m).astype(int); night = np.array([np.where(np.abs(m - t) < .5)[0][0] for t in m]); nn = len(m)
x, cov, r, J = fit(jd, ob, ra, de, sg, x0, ep); rng = np.random.default_rng(11)
def draw(x, cov, n, seed=11): return np.random.default_rng(seed).multivariate_normal(x, cov, n)
def spread(x, cov):
    e = elements(x, ep); E = [elements(s, ep) for s in draw(x, cov, 400, 3)]; return {k: [round(float(e[k]), 6), round(float(np.std([q[k] for q in E])), 6)] for k in e}
R["fit"] = dict(positions=nn, nights=len(set(night)), chi2=round(float((r**2).sum()), 1), dof=2*nn - 6, rms_arcsec=round(float(np.sqrt(((r.reshape(2, -1)*sg)**2).mean())), 3), elements_barycentric=spread(x, cov), epoch_jd=ep)
def predict(keep):
    """Fit `keep`, predict the rest: miss (E, N arcsec), 1-sigma prediction error, chi2 with 2 degrees of freedom."""
    y, c, q, _ = fit(jd, ob, ra, de, sg, x, ep, keep=keep); S = np.vstack([y, draw(y, c, 300, 3)]); a, d, _ = sky(S, ep, jd, ob); out = []
    for w in np.where(~keep)[0]:
        k = np.cos(np.radians(de[w]))*3600; D = np.cov(np.array([(a[w, 1:] - a[w, 0])*k, (d[w, 1:] - d[w, 0])*3600])); v = np.array([(ra[w] - a[w, 0])*k, (de[w] - d[w, 0])*3600]); out.append(dict(mjd=round(float(m[w]), 5), miss_E=round(float(v[0]), 3), miss_N=round(float(v[1]), 3), pred_err=round(float(np.sqrt(np.trace(D))), 3), chi2=round(float(v@np.linalg.solve(D + np.eye(2)*sg[w]**2, v)), 2)))
    return y, c, out
lo = []
for k in sorted(set(night)): lo += predict(night != k)[2]
R["leave_one_night_out"] = lo; ks = sorted(set(night)); cut = ks[int(np.ceil(len(ks)*2/3))]; R["first_two_thirds_predict_rest"] = predict(m < m[cut] - .5)[2]
P = {}
for s in (1., 3.):
    c2 = []
    for k in ks:
        for dx, dy in ((s, 0), (0, s)):
            f = night == k; q = fit(jd, ob, ra + f*dx/3600/np.cos(np.radians(de)), de + f*dy/3600, sg, x, ep)[2]; c2.append(float((q**2).sum()))
    P[str(s)] = [round(min(c2), 1), round(float(np.median(c2)), 1)]
R["planted_shift_arcsec_to_min_and_median_chi2"] = P
# --- orbits to run forward
el = elements(x, ep); moved = lambda da: from_elements(el["a"] + da, el["e"], el["i"], el["node"], el["peri"], el["M"], ep, helio=False)
T26 = Time("2026-06-09", scale="tt").jd; known = {"Pluto": (39.3386680, .2476521, 17.17591, 110.33632, 113.07070, 53.93388), "1999 CP133": (34.8976225, .0851921, 3.17432, 334.12407, 157.09753, 69.70809)}   # MPC distant list
W = {"main": dict(x=x, cov=cov, ep=ep), "half_step": dict(X=np.array([x]), ep=ep)}; RES = {"annwn": (5, 4), "dso1025": (3, 2)}.get(name)
if RES: W["moved"] = dict(X=np.array([moved(d) for d in (-.6, -.4, -.3, .3, .4, .6)]), ep=ep); W["known"] = dict(X=np.array([from_elements(*v, T26) for v in known.values()]), ep=T26)
if name == "shcg009":
    R["without"] = {}
    for lab, keep in (("without 2022", m < 59000), ("without Feb 2020", (m < 58900) | (m > 59000)), ("without Jan 2020", (m < 58800) | (m > 58870)), ("without Feb 2020 and 2022", m < 58900)):
        y, c, o = predict(keep); R["without"][lab] = dict(elements=spread(y, c), predicted=o)
        if "2022" in lab: W[lab] = dict(x=y, cov=c, ep=ep)
pickle.dump(W, open(f"{C_}/{name}_orbits.pkl", "wb"))
from concurrent.futures import ThreadPoolExecutor
def run(job):
    k, i, j = job; f = f"{C_}/{name}_{k.replace(' ', '_')}_{i}.npz"; subprocess.run([sys.executable, f"{H}/dyn.py", k, f"{C_}/{name}_orbits.pkl", f, "10", str(i), str(j)], env={**os.environ, "DT": "90" if k == "half_step" else "180"}, stdout=subprocess.DEVNULL, check=True); return k, i, dict(np.load(f))
size = {k: len(v["X"]) if "X" in v else 41 for k, v in W.items()}; jobs = [(k, i, min(i + 11, size[k])) for k in W for i in range(0, size[k], 11)]; Z = {}
with ThreadPoolExecutor(4) as pool:
    for k, i, z in pool.map(run, jobs): Z[k] = z if i == 0 else dict(t=z["t"], N=Z[k]["N"], E=np.concatenate([Z[k]["E"], z["E"]], axis=1))
def angle(z, p, q): return np.degrees((p*z["E"][..., 3].astype(float) - q*z["N"][:, None, 0] - (p - q)*z["E"][..., 4]) % (2*np.pi))
def circ_gap(a): a = np.sort(a[np.isfinite(a)]); return float(np.diff(np.r_[a, a[0] + 360]).max())
def describe(z, res=None):
    a, e = z["E"][..., 0].astype(float), z["E"][..., 1].astype(float); da = a.max(0) - a.min(0); o = dict(orbits=a.shape[1], a_range_best=[round(float(a[:, 0].min()), 2), round(float(a[:, 0].max()), 2)], a_change_median=round(float(np.median(da)), 3), a_change_max=round(float(da.max()), 3), n_a_change_below_1p5=int((da < 1.5).sum()), n_unbound=int((a.min(0) < 0).sum()), q_min=round(float((a*(1 - e)).min()), 2), q_max=round(float((a*(1 - e))[:, a.min(0) > 0].max()), 2) if (a.min(0) > 0).any() else None, start_a=[round(float(a[0].min()), 2), round(float(a[0].max()), 2)])
    if res:
        ph = angle(z, *res); g = [circ_gap(ph[:, j]) for j in range(ph.shape[1])]; w = np.degrees(z["E"][..., 5].astype(float)) % 360; gw = [circ_gap(w[:, j]) for j in range(w.shape[1])]
        o.update(resonance="%d:%d" % res, n_locked_whole_run=int(sum(v >= 30 for v in g)), angle_range=[round(float(ph.min()), 1), round(float(ph.max()), 1)], half_swing_median=round(float(np.median(np.ptp(ph, axis=0)/2)), 1), half_swing_range=[round(float((np.ptp(ph, axis=0)/2).min()), 1), round(float((np.ptp(ph, axis=0)/2).max()), 1)], n_perihelion_direction_locked=int(sum(v >= 30 for v in gw)), perihelion_argument_range=[round(float(w.min()), 1), round(float(w.max()), 1)])
    return o
R["forward_10Myr"] = {k: describe(z, RES) for k, z in Z.items() if k not in ("moved", "known")}
if RES:
    R["forward_10Myr"]["moved"] = [dict(da_au=d, **describe(dict(E=Z["moved"]["E"][:, [j]], N=Z["moved"]["N"]), RES)) for j, d in enumerate((-.6, -.4, -.3, .3, .4, .6))]
    R["forward_10Myr"]["known"] = {n: describe(dict(E=Z["known"]["E"][:, [j]], N=Z["known"]["N"]), rr) for j, (n, rr) in enumerate((("Pluto", (3, 2)), ("1999 CP133", (5, 4))))}
else:   # any resonance with Neptune up to order 12 in which the angle stays locked for at least half a million years
    am = np.median(Z["main"]["E"][..., 0]); hit = {}
    for q in range(1, 16):
        for p in range(q, 46):
            if p - q > 12 or np.gcd(p, q) > 1 or abs(30.07*(p/q)**(2/3) - am) > 1.2: continue
            ph = angle(Z["main"], p, q); K = len(ph)//20; hit[f"{p}:{q}"] = round(float(np.mean([[circ_gap(ph[i*K:(i + 1)*K, j]) >= 30 for i in range(20)] for j in range(ph.shape[1])])), 3)
    R["resonances_tested_fraction_of_time_locked"] = hit
# --- Minor Planet Center distant list
L = []; c_ = lambda ch: int(ch) if ch.isdigit() else ord(ch) - 55
for l in open(get("https://www.minorplanetcenter.net/iau/MPCORB/Distant.txt", "Distant.txt")):
    try: L.append((l[166:194].strip() or l[:7], l[20:25], float(l[92:103]), float(l[70:79]), float(l[59:68]), float(l[48:57]), float(l[37:46]), float(l[26:35])))
    except ValueError: pass
L = [v for v in L if v[2] > 0 and v[3] < .99]; i0, i1 = int(m.argmin()), int(m.argmax()); sel = [i0, i1]; best = []
for e_ in {v[1] for v in L}:
    S = [v for v in L if v[1] == e_]; E_ = Time(f"{c_(e_[0])}{e_[1:3]}-{c_(e_[3]):02d}-{c_(e_[4]):02d}", scale="tt").jd; a, d, _ = sky(np.array([from_elements(*v[2:], E_) for v in S]), E_, jd[sel], ob[sel])
    s = np.hypot(((a - ra[sel][:, None] + 180) % 360 - 180)*np.cos(np.radians(de[sel]))[:, None], d - de[sel][:, None])*60; best += [(float(s[:, j].max()), S[j][0], *map(float, s[:, j])) for j in range(len(S))]
best.sort(); R["mpc_distant_list"] = dict(objects=len(L), within_1_arcmin_on_both_dates=sum(b[0] < 1 for b in best), nearest=[dict(name=b[1], arcmin_first=round(b[2], 1), arcmin_last=round(b[3], 1)) for b in best[:3]])
json.dump(R, open(f"{O_}/results.json", "w"), indent=1); np.savez_compressed(f"{C_}/{name}_plot.npz", **{f"{k}_{v}": Z[k][v] for k in Z for v in ("E", "N", "t")}); print(json.dumps(R)[:3500])
