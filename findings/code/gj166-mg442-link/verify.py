"""Standard-library checks of source association, tabulated astrometry, ranks and integration summaries."""

import csv, datetime as dt, hashlib, json, math, statistics
from pathlib import Path

home = Path(__file__).resolve().parent
p = home / "duo/apr28"


def table(file):
    with file.open(newline="") as f:
        return list(csv.DictReader(f))


def read(name):
    return table(p / (name + ".csv"))


for s in (home / "duo/April28.seal").read_text().splitlines():
    digest, file = s.split()
    assert hashlib.sha256((home / file).read_bytes()).hexdigest() == digest
obs = table(home / "duo/GJ/obs.csv")
original = (home / "duo/observations.txt").read_text().splitlines()
assert len(original) == 16
for s, r in zip(original, [v for v in obs if v["source"] == "MPC"], strict=True):
    yr, month, day = s[15:32].split()
    t = (dt.date(int(yr), int(month), 1) - dt.date(1858, 11, 17)).days + float(day) - 1
    ra = 15 * (int(s[32:34]) + int(s[35:37]) / 60 + float(s[38:44]) / 3600)
    dec = (-1 if s[44] == "-" else 1) * (
        int(s[45:47]) + int(s[48:50]) / 60 + float(s[51:56]) / 3600
    )
    assert r["site"] == s[77:80]
    assert (
        max(abs(float(r[c]) - n) for c, n in zip(("mjd", "ra", "dec"), (t, ra, dec)))
        < 1.0e-7
    )
a = table(home / "duo/rubin.csv")[0]
assert (
    obs[-1]["key"] == a["measurement_id"]
    and abs(float(obs[-1]["mjd"]) - float(a["mjd"]) + 37.0 / 86400.0) < 1.0e-8
)
print(
    "UTC span including alert (Julian years)",
    (float(obs[-1]["mjd"]) - float(obs[0]["mjd"])) / 365.25,
)
raw = read("exposure")
assert len(raw) == 17
good = [r for r in raw if r["date"] != "2014-04-23"]
assert len(good) == 14
for day in sorted({r["date"] for r in good}):
    q = [r for r in good if r["date"] == day]
    t = [float(r["mjd"]) * 24 for r in q]
    rate = (
        statistics.linear_regression(t, [float(r["ra"]) for r in q]).slope
        * 3600
        * math.cos(math.radians(statistics.mean(float(r["dec"]) for r in q)))
    )
    assert (
        abs(
            rate
            - float(
                next(
                    r["observed"]
                    for r in read("motion")
                    if r["date"] == day and r["axis"] == "E"
                )
            )
        )
        < 0.001
    )
    print(day, len(q), "east rate (arcsec/h)", round(rate, 3))
print(
    "Direct Gaussian vs difference (arcsec)",
    statistics.median(
        float(t["deviation"]) for t in read("native") if t["date"] != "2014-04-23"
    ),
)
assert max(float(t["change_arcsec"]) for t in read("check2023")) < 0.002
for n in [3, 4]:
    v = [r for r in read("controls") if int(r["n"]) == n]
    assert len(v) == 1537 and int(v[0]["i"]) == 0
    for col in ["fixed", "peak", "minimum_at_fixed", "max_minimum"]:
        s = float(v[0][col])
        k = sum(float(r[col]) >= s for r in v[1:])
        print(n, "nights", col, round(s, 3), k, "of", len(v) - 1)
        assert (
            k
            == {
                "fixed": 1,
                "peak": 10 if n == 3 else 5,
                "minimum_at_fixed": 0,
                "max_minimum": 0,
            }[col]
        )
v = read("residuals")
for r in read("orbit"):
    t = r["label"]
    a = [b for b in v if b["label"] == t]
    rms = math.sqrt(
        sum(float(b["eastOC"]) ** 2 + float(b["northOC"]) ** 2 for b in a) / len(a)
    )
    assert len(a) == int(r["n"]) and abs(rms - float(r["rms"])) < 1e-6
    for d in read("checks"):
        if d["label"] == t:
            assert abs(float(r[d["sample"]]) - float(d["rms"])) < 1e-6
    if t in ["endpoints", "previous", "2014+MPC", "all", "all_exposures"]:
        print(
            t,
            len(a),
            round(rms, 5),
            "arcsec RMS. 2023/2026",
            round(float(r["DC23"]), 3),
            round(float(r["X05"]), 3),
        )
for d in read("dynamics"):
    rows = table(home / "duo/dynamics/final.csv")
    n = [r for r in rows if r["name"] == "2002GJ166" and r["test"] == d["test"]]
    assert len(n) == int(d["states"])
    assert sum(float(r["cumulative"]) < 360 and r["bound"] == "True" for r in n) == int(
        d["librating"]
    )
    print(
        d["test"],
        d["librating"],
        "of",
        len(n),
        round(float(d["years"]) / 1e6, 4),
        "Myr",
    )
print("Checks passed")
