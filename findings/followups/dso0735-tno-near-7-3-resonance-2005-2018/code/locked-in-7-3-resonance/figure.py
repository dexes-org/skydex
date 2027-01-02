"""Figure and chart table from the output of audit.py. Usage: python3 figure.py NAME --cache DIR --out DIR"""
import argparse, json, csv, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out"); A = ap.parse_args(); n = A.name
R = json.load(open(f"{A.out}/results.json")); z = np.load(f"{A.cache}/{n}_plot.npz"); B, O, G = "#1f5fa8", "#c8501e", "#8a8a8a"; NM = n.upper(); p, q = map(int, R["forward_10Myr"]["main"]["resonance"].split(":"))
plt.rcParams.update({"font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "legend.frameon": False, "legend.fontsize": 7.5})
T = z["main_t"]/1e6; ang = lambda k: np.degrees((p*z[k + "_E"][..., 3].astype(float) - q*z[k + "_N"][:, None, 0] - (p - q)*z[k + "_E"][..., 4]) % (2*np.pi))
def sma(k): a = z[k + "_E"][..., 0].astype(float); return np.where(a > 0, a, np.nan)
def table(rows, head):
    with open(f"{A.out}/chart.csv", "w", newline="") as f: w = csv.writer(f); w.writerow(head); w.writerows(rows)
fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.9), layout="constrained"); leg = dict(loc="upper center", bbox_to_anchor=(.5, -.2), ncols=2, handletextpad=.3, columnspacing=1)
m = sma("main"); da = list(z["da"])
if n == "dso0237":
    def near(k):   # the angle from Neptune, past and future together, in thousands of years
        v = [np.load(f"{A.cache}/companion_{k}{b}.npz") for b in ("1", "")]; t = np.r_[v[0]["t"][::-1], v[1]["t"][1:]]/1e3; w = [np.degrees((u["E"][..., 3].astype(float) - u["N"][:, None, 0]) % (2*np.pi)) for u in v]; return t, np.concatenate([w[0][::-1], w[1][1:]])
    t, w = near("main"); tr, wr = near("rw10"); k = np.abs(t) <= 20; C = json.load(open(f"{A.out}/companion.json"))
    ax[0].plot(t[k], w[k][:, 1:], ".", ms=.5, color=G, alpha=.35, rasterized=True); ax[0].plot([], [], "o", ms=4, color=G, label="40 variations"); ax[0].plot(t[k], w[k, 0], ".", ms=2, color=B); ax[0].plot([], [], "o", ms=4, color=B, label=f"{NM}, best orbit"); ax[0].axvline(0, color="k", lw=.6, ls=":")
    ax[0].set(xlim=(-20, 20), ylim=(0, 360), yticks=range(0, 361, 90), xlabel="Thousand years from now", ylabel="Angle ahead of Neptune (degrees)", title="a  A horseshoe path that turns back near Neptune"); ax[0].legend(**leg)
    T2 = np.logspace(3, 7, 400); ev = []
    for j in range(m.shape[1]): x = np.where(np.isnan(m[:, j]), 1e9, m[:, j]); r = np.maximum.accumulate(x) - np.minimum.accumulate(x); c = np.where(r >= 1.5)[0]; ev.append(T[c[0]]*1e6 if len(c) else np.inf)
    f = [(np.array(ev) > u).sum() for u in T2]; ax[1].step(T2, f, color=B, lw=1.4, where="post"); ax[1].set(xscale="log", xlim=(1e3, 1e7), ylim=(0, 42), xlabel="Years from now", ylabel="Orbits changed by less than 1.5 au", title="b  The present orbit does not last")
    s = k & (np.arange(len(t)) % 4 == 0); table([[round(float(u), 2), round(float(a_), 1), round(float(b_), 1)] for u, a_, b_ in zip(t[s], w[s, 0], wr[s, 0])], ["thousand_years", "object_deg", "rw10_deg"])
else:
    ph, pm = ang("main"), ang("moved"); mv = sma("moved"); s = slice(None, None, 25); H = R["forward_10Myr"]; free = [k for k, d in enumerate(H["moved"]) if d["share_of_time_locked"] < .5]; j = [k for k in free if da[k] > 0][0]; lock = H["main"]["n_locked_whole_run"]
    ax[0].plot(T[s], pm[s, j], ".", ms=2.5, color=O, alpha=.5, label=f"Same orbit moved out by {da[j]:g} au"); ax[0].plot(T[s], ph[s, 0], ".", ms=2.5, color=B, label=f"{NM}, best orbit"); ax[0].set(ylim=(0, 360), yticks=range(0, 361, 90), xlim=(0, 10), xlabel="Million years from now", ylabel=f"{p}:{q} angle (degrees)", title=f"a  {NM} " + ("stays locked to Neptune" if lock > 38 else f"and the {p}:{q} resonance")); ax[0].legend(markerscale=3, **leg)
    s = slice(None, None, 20); g = [k for k in free if k != j and abs(da[k]) <= 1]; ax[1].plot(T[s], mv[s][:, g], lw=.5, color=G); ax[1].plot([], [], color=G, label="Other moved orbits"); ax[1].plot(T[s], mv[s, j], lw=.7, color=O); ax[1].plot(T[s], m[s], lw=.7, color=B); ax[1].plot([], [], color=B, label=f"{NM}, all 41 orbits")
    ax[1].set(xlim=(0, 10), xlabel="Million years from now", ylabel="Semi-major axis (au)", title="b  The size of the orbit"); ax[1].legend(**{**leg, "handlelength": 1.2})
    s2 = slice(None, None, 40); table([[round(float(t_), 3), round(float(u), 1), round(float(v), 1)] for t_, u, v in zip(T[s2], ph[s2, 0], pm[s2, j])], ["million_years", "object_deg", "moved_deg"])
fig.savefig(f"{A.out}/figure.png", dpi=220); plt.close(fig)
