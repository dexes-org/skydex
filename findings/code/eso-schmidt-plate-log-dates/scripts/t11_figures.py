"""Added later: matplotlib heatmaps for the Skydex entry, each with its numbers in a CSV.
moon-by-year: share of deep plates with the Moon up, above that year's lowest, by days added (ESO Schmidt and UK Schmidt).
hour-angle: hour angle at mid-exposure of ESO plates by listed calendar date, 17 January to 14 February, all years."""
from common import *
import datetime as dt
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
BG, INK, DIM = "#ffffff", "#191919", "#4d4d4d"; MINYEAR = 50                      # years with fewer deep plates are left out
CM = LinearSegmentedColormap.from_list("blue", ["#eef5fd", "#b6d5f8", "#6aabf1", "#257de0", "#0f4a96", "#0a2c5c"])
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 17, "text.color": INK, "axes.labelcolor": INK, "xtick.color": DIM, "ytick.color": DIM, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG})

def write(name, rows):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="") as f: w = csv.DictWriter(f, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
    print(name, len(rows))

def heat(name, Z, xt, yt, xl, yl, cl, vmax, size, cmap=CM):
    """Z[row, column], first row on top; xt, yt = (positions, labels)."""
    fig, ax = plt.subplots(figsize=size, layout="constrained"); fig.get_layout_engine().set(w_pad=.18, h_pad=.18); im = ax.pcolormesh(np.arange(Z.shape[1] + 1) - .5, np.arange(Z.shape[0] + 1) - .5, Z, cmap=cmap, vmin=0, vmax=vmax, edgecolors=BG, linewidth=1.5)
    ax.invert_yaxis(); ax.set_xticks(*xt); ax.set_yticks(*yt); ax.set_xlabel(xl, labelpad=10); ax.set_ylabel(yl, labelpad=10); ax.tick_params(length=0, pad=7)
    for s in ax.spines.values(): s.set_visible(False)
    cb = fig.colorbar(im, ax=ax, pad=.02, aspect=28, extend="max" if np.nanmax(Z) > vmax else "neither"); cb.outline.set(edgecolor="#c4c4c4", linewidth=.8); cb.ax.tick_params(length=0, pad=6); cb.set_label(cl, labelpad=12)
    p = os.path.join(OUT, name); fig.savefig(p + ".png", dpi=140); plt.close(fig); Image.open(p + ".png").convert("RGB").save(p + ".webp", quality=88, method=6); print(name, Image.open(p + ".png").size, os.path.getsize(p + ".webp") // 1000, "KB")

m = json.load(open(os.path.join(OUT, "t1_moon.json"))); rows = []; S = list(range(-3, 4))
for key, log, name in (("ESO listed 0-12h", "ESO Schmidt, listed 0-12 h UT", "fig_moon_eso"), ("UK Schmidt", "UK Schmidt (control)", "fig_moon_uk")):
    Y = {y: b for y, b in m[key]["by_year"].items() if b["n"] >= MINYEAR}; Z = []
    for y, b in Y.items():
        p = [100 * k / b["n"] for k in b["moonlit"]]; Z.append([v - min(p) for v in p]); rows += [dict(log=log, year=y, days_added=s, moonlit=k, plates=b["n"], moonlit_percent=round(v, 2), above_lowest=round(v - min(p), 2)) for s, k, v in zip(S, b["moonlit"], p)]
    Z = np.array(Z); best = [[s for s, v in zip(S, z) if v == 0] for z in Z]; print(log, len(Y), "years; lowest at", {str(b): best.count(b) for b in best})
    heat(name, Z, (range(7), [("+" if s > 0 else "") + str(s).replace("-", "\u2212") for s in S]), (range(0, len(Y), 2), list(Y)[::2]), "Days added to the listed date", "Year", "Moonlit plates above the year\u2019s lowest (% points)", 15, (10, 9), CM.reversed())      # lowest = darkest, so the best shift stands out
write("moon-by-year.csv", rows)

P = plates("ESO100"); g = np.isfinite(P["mjd"]) & np.isfinite(P["ra"]) & (P["method"] == "direct photograph"); mid = P["mjd"] + np.nan_to_num(P["day"]) / 2; ha = (((lst(mid, SITE["ESO100"][0]) - P["ra"] + 180) % 360) - 180) / 15
# half-hour rows, one of them centred on the meridian
days = [dt.date(2001, 1, 17) + dt.timedelta(days=i) for i in range(29)]; B = np.arange(-3.75, 3.76, .5); H = np.zeros((len(B) - 1, len(days))); rows = []; out = 0
for i in np.where(g)[0]:
    d = dt.date(1858, 11, 17) + dt.timedelta(days=int(np.floor(P["mjd"][i] + 1e-6))); k = (dt.date(2001, d.month, min(d.day, 28) if d.month == 2 else d.day) - days[0]).days
    if 0 <= k < len(days):
        rows.append(dict(plate=str(P["id"][i]), listed_date=str(d), hour_angle_h=round(float(ha[i]), 3))); j = int(np.floor((ha[i] - B[0]) / .5)); ok = 0 <= j < len(H); out += not ok
        if ok: H[j, k] += 1
n = np.array([sum(r["listed_date"][5:] == d.strftime("%m-%d") for r in rows) for d in days]); med = {d.strftime("%m-%d"): round(float(np.median([r["hour_angle_h"] for r in rows if r["listed_date"][5:] == d.strftime("%m-%d")])), 2) for d in days}
print("plates per date", n.min(), "to", n.max(), "| outside the plotted hours", out, "|", med); write("hour-angle.csv", rows)
tk = [0, 7, 14, 21, 28]; lab = lambda h: "0" if h == 0 else ("+" if h > 0 else "\u2212") + f"{abs(h):.0f}"
heat("fig_31_january", (100 * H / n)[::-1], (tk, [f"{days[i].day} {days[i]:%b}" for i in tk]), ([13 - 2 * i for i in range(7)], [lab(i - 3) for i in range(7)]), "Listed date, all years together", "Hours west (+) or east (\u2212) of the meridian", "Plates of that date (%)", 80, (11, 8))
