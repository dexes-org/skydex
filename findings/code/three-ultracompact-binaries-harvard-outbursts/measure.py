# Measures three binary stars on Harvard plates, from the plate images of the public DASCH DR7 service, and checks plates.csv.
#   python3 measure.py                            every row of plates.csv
#   python3 measure.py "V1679 Her" rh06600 ...    any other plates of one star, such as those in search.csv
# Each image is shifted to fit the catalogue stars. The darkness of the star is then compared with isolated APASS DR9 stars
# around it (stars.csv: blue magnitudes, VizieR II/336). Darkness is in units of the image noise, after slight smoothing.
# One rule for every plate: a star counts as seen when its darkness is 5 or more, its darkest point lies within about 4.5 arcsec
# of its catalogue place, east-west and north-south (after the shift), and it is not at the faint end of the plate's scale. A plate is usable when at
# least 5 comparison stars can be measured and they agree with the scale to within half a magnitude (median). Needs numpy, scipy and astropy.
import base64, csv, gzip, io, json, os, subprocess, sys, warnings
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, map_coordinates
warnings.filterwarnings("ignore")
PLACES = {"TCP J0722+6220": (110.612656, 62.349108), "V1679 Her": (265.139384, 41.798923), "SDSS J1525+3600": (231.289889, 36.015115)}
API = "https://api.starglass.cfa.harvard.edu/public/dasch/dr7/cutout"
HERE = os.path.dirname(os.path.abspath(__file__))
STEP, HALF = 1.5, 600.0                     # arcsec per pixel, half width
axis = np.arange(-HALF, HALF + 1, STEP)
coarse = np.linspace(-HALF, HALF, 41)      # plate positions are worked out every 30 arcsec and filled in with straight lines
fill = np.maximum(0, 1 - abs(((axis + HALF) / 30.0)[:, None] - np.arange(41)))

class Field:
    def __init__(self, name):
        self.name = name; self.ra, self.dec = PLACES[name]; self.cos = np.cos(np.radians(self.dec))
        self.stars = [(-(float(r["ra"]) - self.ra) * self.cos * 3600, (float(r["dec"]) - self.dec) * 3600, float(r["b_mag"])) for r in csv.DictReader(open(os.path.join(HERE, "stars.csv"))) if r["field"] == name]
        self.near = [s for s in self.stars if max(abs(s[0]), abs(s[1])) < HALF - 50]
        self.alone = sorted((s for s in self.near if np.hypot(s[0], s[1]) > 40 and not any(o is not s and np.hypot(o[0] - s[0], o[1] - s[1]) < 35 and o[2] < s[2] + 2 for o in self.stars)), key=lambda s: s[2])
        self.guide = sorted((s for s in self.near), key=lambda s: s[2])[:max(12, sum(s[2] < 15 for s in self.near))]

def download(field, plate, solution):
    body = json.dumps(dict(plate_id=plate, solution_number=int(solution), center_ra_deg=round(field.ra, 5), center_dec_deg=round(field.dec, 5)))
    raw = b""
    for _ in range(4):
        r = subprocess.run(["curl", "-s", "-m", "90", "-X", "POST", API, "-H", "content-type: application/json", "-d", body], capture_output=True, text=True).stdout
        try: raw = base64.b64decode(json.loads(r)); break
        except Exception: pass
    if raw[:2] == b"\x1f\x8b": raw = gzip.decompress(raw)
    h = fits.open(io.BytesIO(raw)); h = h[0] if h[0].data is not None else h[1]
    return h.data, h.header

def image(field, data, header):
    gx, gy = np.meshgrid(coarse, coarse)
    x, y = (fill @ q @ fill.T for q in WCS(header).celestial.world_to_pixel_values(field.ra - gx / 3600 / field.cos, field.dec + gy / 3600))
    p = map_coordinates(np.asarray(data, float), [y, x], order=1, cval=np.nan)
    if np.isfinite(p).mean() < 0.6: return None
    p = np.nan_to_num(p - np.nanmedian(p))
    return -p if np.percentile(p, 99.7) < -np.percentile(p, 0.3) else p      # stars always positive

def falling(d):                             # best line that never rises, through the darkness of stars sorted bright to faint
    blocks = []
    for v in d:
        blocks.append([v, 1])
        while len(blocks) > 1 and blocks[-2][0] < blocks[-1][0]:
            (v1, n1), (v2, n2) = blocks.pop(), blocks.pop(); blocks.append([(v1 * n1 + v2 * n2) / (n1 + n2), n1 + n2])
    return np.concatenate([[v] * n for v, n in blocks])

def magnitude(b, d, v):                     # b, d: magnitudes and darkness of the comparison stars; v: darkness to convert
    f = falling(d); u = np.unique(f)[::-1]; m = np.array([b[f == x].mean() for x in u])
    if v >= u[0]: return float(m[0]), "bright end"       # at least this bright
    if v <= u[-1]: return float(m[-1]), "faint end"
    return float(np.interp(-v, -u, m)), ""

def measure(field, p, places=((0.0, 0.0),)):             # places: arcsec west and north of the star
    if p is None: return None
    f = gaussian_filter(p, 2.5); f -= np.median(f); noise = 1.4826 * np.median(abs(f))
    if not noise > 0: return None
    f /= noise
    g = np.pad(gaussian_filter(np.clip(f, -3, 40), 4, mode="constant"), 60); r = int(60 / STEP); w = np.zeros((2 * r + 1, 2 * r + 1))
    for sx, sy, b in field.guide:           # the shift, up to 60 arcsec, at which the catalogue stars fall on the darkest places
        i, j = int(round((sy + HALF) / STEP)) + 60, int(round((sx + HALF) / STEP)) + 60; w += 10 ** (-0.2 * (b - 13)) * g[i - r:i + r + 1, j - r:j + r + 1]
    i, j = np.unravel_index(w.argmax(), w.shape); dy, dx = (i - r) * STEP, (j - r) * STEP
    def dark(x, y, k=4):
        i, j = int(round((y + dy + HALF) / STEP)), int(round((x + dx + HALF) / STEP)); q = f[max(0, i - k):i + k + 1, max(0, j - k):j + k + 1]
        if q.shape != (2 * k + 1, 2 * k + 1): return 0.0, False
        a, b = np.unravel_index(q.argmax(), q.shape); return float(q.max()), bool(0 < a < 2 * k and 0 < b < 2 * k)
    b = np.array([s[2] for s in field.alone]); d = np.array([dark(s[0], s[1])[0] for s in field.alone]); ok = d > 5
    if ok.sum() < 5: return None
    depth = 0.0                             # as faint as 4 of every 5 comparison stars are still seen
    for i in range(len(b)):
        if ok[max(0, i - 2):i + 3].mean() >= 0.8: depth = b[i]
        elif i > 4: break
    b, d = b[ok], d[ok]; out = []
    for x, y in places:
        v, centred = dark(x, y); m, end = magnitude(b, d, v)
        out.append(dict(seen=v >= 5 and centred and end != "faint end", mag=m, end=end, darkness=v, centred=centred))
    scatter = np.median([abs(magnitude(np.delete(b, i), np.delete(d, i), d[i])[0] - b[i]) for i in range(len(b))])
    if scatter > 0.5: return None           # comparison stars disagree: damaged or double plate
    return dict(out[0], depth=round(float(depth), 1), stars=len(b), scatter=float(scatter), shift=(dx, dy), places=out)

def line(m): return "%s, magnitude %.2f %s, darkness %.1f, %d stars, typical error %.2f, depth %.1f" % ("seen" if m["seen"] else "not seen", m["mag"], m["end"], m["darkness"], m["stars"], m["scatter"], m["depth"])

def columns(m):                             # the measured columns of plates.csv
    if m is None: return dict(state="not usable", magnitude="", end_of_scale="", darkness="", depth="", typical_error="", comparison_stars="", shift_west="", shift_north="")
    return dict(state="seen" if m["seen"] else "off centre" if m["darkness"] >= 5 and not m["centred"] else "not seen", magnitude="%.2f" % m["mag"] if m["seen"] else "", end_of_scale=m["end"] if m["seen"] else "",
        darkness="%.1f" % m["darkness"], depth="%.1f" % m["depth"] if m["depth"] else "", typical_error="%.2f" % m["scatter"], comparison_stars=str(m["stars"]), shift_west="%.1f" % m["shift"][0], shift_north="%.1f" % m["shift"][1])

def close(a, b):                            # equal to within the last figure
    try: return abs(float(a) - float(b)) < 0.011 if "." in a and len(a.split(".")[1]) == 2 else abs(float(a) - float(b)) < 0.11
    except ValueError: return False

if __name__ == "__main__":
    fields = {n: Field(n) for n in PLACES}
    def one(name, plate, solution=0): return measure(fields[name], image(fields[name], *download(fields[name], plate, solution)))
    if sys.argv[1:]:
        for k in sys.argv[2:]: m = one(sys.argv[1], k); print(k, line(m) if m else "not usable")
        sys.exit()
    rows = list(csv.DictReader(open(os.path.join(HERE, "plates.csv"))))
    with ThreadPoolExecutor(3) as pool: res = list(pool.map(lambda r: one(r["star"], r["plate"], r["solution"]), rows))
    bad = 0
    for r, m in zip(rows, res):             # every measured column is compared
        want = columns(m); wrong = [k for k in want if want[k] != r[k] and not close(want[k], r[k])]
        bad += bool(wrong); print(r["star"], r["date_ut"], r["plate"], r["state"], r["magnitude"], "|", line(m) if m else "not usable", "| ok" if not wrong else "| DIFFERS: " + ", ".join(wrong))
    print("rows that differ:", bad); sys.exit(bad > 0)
