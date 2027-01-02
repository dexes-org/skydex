# Copyright (c) 2027 Mars Projects LLC. MIT License.
"""Counts the main numbers of the page, of its table and of README.md again from the files in this folder, and looks for the
sentences there.

    python count_again.py

Needs nothing but Python and the page itself, two folders up, and takes a second. Each line: ok or DIFFERENT, the words on
the page, and where the number comes from. At the end: the most important
numbers that these files cannot show.
"""
import csv
import math
import os
import re
import sys
from datetime import date
from statistics import mean

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "..", "..", os.path.basename(HERE) + ".md")
if not os.path.exists(PAGE):
    sys.exit("The page is missing: %s\nThis program needs the folders as they are in https://github.com/dexes-org/skydex" % os.path.normpath(PAGE))


def table(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if line[0] != "#"))


def positions(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader((line for line in f if line[0] not in "#!"), delimiter="|"))


def total(pairs):
    """Nights added up, each with the weight of the light expected: the sum found and the sum expected, in units of the noise."""
    size = math.sqrt(sum(b * b for _, b in pairs))
    return sum(a * b for a, b in pairs) / size, size


def column(rows, name):
    return [float(r[name]) for r in rows if r[name]]


def day(text):
    """2003-02-27 -> February 27, 2003"""
    d = date.fromisoformat(text[:10])
    return "%s %d, %d" % (["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"][d.month - 1], d.day, d.year)


def turn_to_miles(km):
    return km / 1.609344


plain = lambda s: re.sub(r"[*\[\]`]", "", re.sub(r"\]\([^)]*\)", "]", s))
whole = open(PAGE, encoding="utf-8").read()
front, text = whole.split("viewer_data:")[0], whole.split("\n---\n", 1)[1]
page, upper = plain(text), plain(front)
readme = plain(open(os.path.join(HERE, "README.md"), encoding="utf-8").read())
word = "zero one two three four five six seven eight nine ten eleven twelve".split()

orbit, moons = table("orbits.csv")[0], table("mean_orbits.csv")
blanco, cfht = positions("positions_blanco.psv"), positions("positions_cfht.psv")
rows = sorted(blanco + cfht, key=lambda r: r["obsTime"])
noise = [10 ** float(r["logSNR"]) for r in rows]
faint = sum(s < 4 for s in noise)
nights = sorted({r["obsTime"][:10] for r in rows})
images = table("images.csv")
others, near = table("sighting_2026.csv"), table("sightings_near.csv")
off = mean(column(others, "distance_arcsec"))
luck = (len(near) - 1) * (off / 1800) ** 2
with open(os.path.join(HERE, "sightings_near.csv"), encoding="utf-8") as f:
    all_sightings = re.search(r"out of ([\d,]+) in a square of 10 by 10 degrees", f.readline())[1]
looks = table("predictions.csv")
last = looks[-1]
round_5 = lambda x: "{:,}".format(int(round(x / 5000) * 5000))
first_looks = {r["night_utc"]: r for r in looks if r["measured"].startswith("strongest")}
second_looks = [r for r in looks[:-1] if r["measured"].startswith("exactly") and not r["remark"].startswith("seen")]
in_2022 = [r for r in looks if r["night_utc"][:4] == "2022"]
three = [last] + in_2022
listed = lambda name, n=3: ", ".join(r[name] for r in three[-n:][:-1]) + " and " + three[-1][name]
good = [r for r in second_looks if r["night_utc"] != "2001-12-09" and "covers" not in r["remark"]]
eight, eight_due = total([(float(r["signal"]), float(r["signal_expected"])) for r in good])
usable, usable_due = total([(float(r["signal"]), float(r["signal_expected"])) for r in good + in_2022])
shown = [r for r in good if float(r["other_places_as_bright_percent"]) <= 2]
poorly = [r for r in good if r not in shown]
sides = lambda rows, name: "%.1f to %.1f" % (min(column(rows, name)), max(column(rows, name)))
other = table("other_nights.csv")
counted = [r for r in other if r["counted"] == "yes"]
found, due = total([(float(r["signal_found"]), float(r["signal_expected"])) for r in counted])
by_night = {r["night_utc"]: r for r in other}
double = [r for r in counted if r["night_utc"] in {q["night_utc"] for q in good + in_2022}]                        # measured twice, in both sums
fresh = [r for r in counted if r not in double]
summed = lambda rows: total([(float(r["signal_found"]), float(r["signal_expected"])) for r in rows])
unseen = max((r for r in other if r["signal_expected"] and r["helped_to_find"] == "no" and r["night_utc"] not in {q["night_utc"] for q in looks}), key=lambda r: float(r["signal_expected"]))
both_names = lambda rows: "March 25 and 27 and December 24 and 25, 2003, March 23, 24 and 25, 2017, and September 2, 2022" if sorted(r["night_utc"] for r in rows) == ["2003-03-25", "2003-03-27", "2003-12-24", "2003-12-25", "2017-03-23", "2017-03-24", "2017-03-25", "2022-09-02"] else "?"
poor = [(float(by_night["2017-03-23"][a]), float(by_night["2017-03-23"][b])) for a, b in (("signal_found", "signal_expected"), ("own_found", "own_expected"))]
poor += [(float(r["signal"]), float(r["signal_expected"])) for r in looks if r["night_utc"] == "2017-03-23"]
blind = table("blind_test.csv")
again = table("second_measurement.csv")
apart = [math.hypot(float(r["east_arcsec"]), float(r["north_arcsec"])) for r in again]
weak = [(r["label"], r["time_utc"], float(r["signal"])) for r in again if float(r["signal"]) < 3.5]
left = table("seasons_left_out.csv")
places = {r["date_utc"]: r for r in table("ephemeris_2027.csv")}
january = float(places["2027-01-15"]["error_long_arcsec"])
group = table("group_chart.csv")
known = [r["name"] for r in group if r["kind"].startswith("Known")]
mine = next(r for r in moons if r["name"] == "EMv81")
km = float(orbit["width_km"])
errors = [float(r["rmsRA"]) for r in rows]
link = next(r for r in table("horizons.csv"))["sighting_2026"]
feb_8 = by_night["2003-02-08"]

moon = 31.1 * 60                                                             # mean width of the Moon, arcsec
helped = [r["night_utc"] for r in other if r["helped_to_find"] == "yes"]
taken = [r["night_utc"] for r in looks if "taken into the orbit" in r["remark"]]
start_2003 = sorted(n for n in helped + nights if n[:7] == "2003-02" and n != "2003-02-08")
start_2019 = sorted(n for n in helped if n[:4] == "2019")
month = lambda days: day(days[0]).split(" ")[0] + " " + ", ".join(str(int(d[8:])) for d in days[:-1]) + " and %d, %s" % (int(days[-1][8:]), days[-1][:4])
printed = open(os.path.join(HERE, "output.txt"), encoding="utf-8").read()
both_n, both_misfit, both_free = re.search(r"One orbit through all (\d+) positions, theirs with an error of 0.15 arcsec: misfit ([\d.]+) for (\d+)", printed).groups()
both_misfit, both_free = float(both_misfit), int(both_free)
without = dict(re.findall(r"Without (\d{4}), the place on January 15, 2027 would be known to ([\d.]+) arcsec", printed))
with open(os.path.join(HERE, "positions_blanco.psv"), encoding="utf-8") as f:
    sent = re.search(r"to the Minor Planet Center on (\w+ \d+, \d{4})\.", f.read())[1]
jpl, dot = [[float(x) for x in m] for m in re.findall(r"at (\d+\.\d{5}), ([+-]\d+\.\d{5})", page)]
own_place = [float(others[0]["ra_deg"]) - float(others[0]["east_arcsec"]) / 3600 / math.cos(math.radians(dot[1])), float(others[0]["dec_deg"]) - float(others[0]["north_arcsec"]) / 3600]
moved = 3600 * math.hypot((jpl[0] - own_place[0]) * math.cos(math.radians(dot[1])), jpl[1] - own_place[1])                     # Horizons' place against that of my orbit
added, added_free = both_misfit - float(orbit["misfit"]), both_free - int(orbit["free"])
chance = math.exp(-added / 2) * (1 + added / 2) if added_free == 4 else 0                                              # chi-square with 4 degrees of freedom
between = 3600 * math.hypot((jpl[0] - dot[0]) * math.cos(math.radians(dot[1])), jpl[1] - dot[1])

checks_front = [
    ("once, on %s" % day(others[0]["time_utc"]), "sighting_2026.csv"),
    ("on %s, almost nothing shows at the place" % day("2017-03-23") if float(by_night["2017-03-23"]["signal_found"]) < 1 else "?", "other_nights.csv"),
    ("reported to the Minor Planet Center on %s" % sent, "positions_blanco.psv: remarks"),
    ("about a mile wide" if 0.8 < turn_to_miles(km) < 1.5 else "?", "orbits.csv: width_km %.1f, %.1f miles" % (km, turn_to_miles(km))),
    ("tracked from %s to %s" % (orbit["first_year"], orbit["last_year"]), "orbits.csv"),
    ("about %.0f km wide (r = %.1f), that circles the planet in %.0f days" % (km, mean(column(rows, "mag")), float(orbit["period_days"])), "orbits.csv, positions_*.psv"),
    ("One orbit fits %s positions on %s nights from %s to %s (rms %.2f arcsec)" % (word[len(rows)], word[len(nights)], nights[0][:4], nights[-1][:4], float(orbit["rms_arcsec"])), "orbits.csv, positions_*.psv"),
    ("It also leads, to within about %.1f arcsec, to the only earlier report: %s positions by others on %s" % (off, word[len(others)], day(others[0]["time_utc"])), "sighting_2026.csv"),
    ("every single dot is faint: %.1f to %.1f times the noise" % (min(noise), max(noise)), "positions_*.psv: logSNR"),
    ("%s of the %s positions are below 4" % (word[faint], word[len(rows)]), "positions_*.psv: logSNR"),
    ("on %s, %s and %s, at %s times the noise" % (day(last["night_utc"]), day(in_2022[0]["night_utc"]).split(",")[0], day(in_2022[1]["night_utc"]), listed("signal")), "predictions.csv"),
    ("%s expected; of %s other saved nights, %s show it, %s show little or nothing, and %s can't be used" % (listed("signal_expected"), word[len(second_looks)], word[len(shown)], word[len(poorly)], word[len(second_looks) - len(good)]), "predictions.csv"),
    ("%.1f arcsec from the calculated place" % off, "sighting_2026.csv"),
    ("one orbit through my ten positions and their two is possible, too; by luck, only about one orbit in %s would have one of the %s public sightings near Jupiter this close" % (round_5(1 / luck), all_sightings) if both_misfit < both_free + 2 * math.sqrt(2 * both_free) else "?", "sighting_2026.csv, sightings_near.csv: 1 in {:,.0f}".format(1 / luck)),
    ("about %.0f km (%.1f miles) wide, %.0f days per orbit" % (km, turn_to_miles(km), float(orbit["period_days"])), "orbits.csv"),
    ("like the %d known moons of this group" % len(known) if mine["group"] == "Himalia" and float(mine["mean_i_deg"]) < 90 and "EMv81" in [r["name"] for r in group] else "?", "mean_orbits.csv, group_chart.csv"),
    ("known to %.1f arcsec in mid-January 2027" % january, "ephemeris_2027.csv: January 15"),
    ("positions from January 5 to May 30, 2027" if (min(places), max(places)) == ("2027-01-05", "2027-05-30") else "?", "ephemeris_2027.csv"),
]
checks = [
    ("which has %d known ones" % (len(table("known_moons.csv")) + 8), "known_moons.csv, and the 8 inner ones"),
    ("about %.0f kilometers (a little over a mile) wide" % km if 1 < turn_to_miles(km) < 1.5 else "?", "orbits.csv: width_km"),
    ("seen it once: on %s, with a Magellan telescope in Chile" % day(others[0]["time_utc"]) if "Magellan" in others[0]["telescope"] else "?", "sighting_2026.csv"),
    ("In images of %s (Canada-France-Hawaii Telescope)" % month(start_2003), "other_nights.csv: helped_to_find; positions_cfht.psv"),
    ("a pair of dots of %s (Blanco telescope)" % month(start_2019), "other_nights.csv: helped_to_find"),
    ("Two dots, of %s, fitted this rough orbit" % " and ".join(map(day, taken)), "predictions.csv: remarks"),
    ("%s is not among them, because its two positions disagree, nor are the nights of %s" % (day("2003-02-26"), start_2019[0][:4]) if len(start_2019) == 2 and "2003-02-26" in helped and "disagree" in by_night["2003-02-26"]["remark"] else "?", "other_nights.csv"),
    ("One lies on it, with the same motion: %s positions of %s (tracklet" % (word[len(others)], day(others[0]["time_utc"])), "sighting_2026.csv"),
    ("%.1f arcsec away" % between, "the two places in this sentence of the page"),
    ("1 arcsec is about 1/%s of the Moon's width" % "{:,}".format(int(round(moon, -2))), "the Moon is 31.1 arcmin wide on average"),
    ("Without August 30, 2022, it would be known only to %s arcsec in January" % without["2022"], "output.txt"),
    ("Separate programs measured all %s again" % word[len(again)], "second_measurement.csv"),
    ("circles Jupiter once in nine months" if 8.5 < float(orbit["period_days"]) / 30.44 < 9.5 else "?", "orbits.csv: period_days"),
    ("through %s nights from %s to %s" % (word[len(nights)], nights[0][:4], nights[-1][:4]), "positions_*.psv"),
    ("has %s known smaller companions" % word[len(known) - 1], "group_chart.csv: all but Himalia"),
    ("%s and %s of 100 random places are as bright" % (first_looks["2017-03-26"]["other_places_as_bright_percent"], first_looks["2018-05-12"]["other_places_as_bright_percent"]), "predictions.csv"),
    ("9 to 21 of 100 random places are as bright" if "9 to 21" in by_night["2019-09-01"]["remark"] and "9 to 21" in by_night["2019-09-02"]["remark"] else "?", "other_nights.csv"),
    ("The file of January 1, 2027 has %s such sightings since January 2000" % all_sightings, "sightings_near.csv: first line"),
    ("(tracklet %s). The file of January 1, 2027" % others[0]["tracklet"], "sighting_2026.csv"),
    ("From the orbit of this page, the two positions are %.1f arcsec away." % off, "sighting_2026.csv"),
    ("One orbit through my ten positions and their two is possible (misfit %.0f, where about %d is expected, if theirs are good to 0.15 arcsec; their two alone add %.0f of it, where %d is expected)" % (both_misfit, both_free, added, added_free) if int(both_n) == len(rows) + len(others) else "?", "sighting_2026.csv, output.txt"),
    ("a match like this would turn up by luck in about 1 of %d such searches" % round(1 / luck / 150, -1), "sightings_near.csv"),
    ("The next sighting is %.0f arcsec away" % float(near[1]["distance_arcsec"]), "sightings_near.csv"),
    ("By luck, only about one orbit in %s would have one of these sightings this close" % round_5(1 / luck), "sightings_near.csv: (n - 1) x (distance / 1800)^2"),
    ("On %s, in %s images that no search of mine had used" % (day(last["night_utc"]), word[int(last["images"])]), "predictions.csv"),
    ("there was light of %s times the noise (%s expected), and none of 3,997 other places was as bright" % (last["signal"], last["signal_expected"]) if "none of 3,997" in last["remark"] else "?", "predictions.csv"),
    ("For %s and %s, I had saved the places, too, but noticed it only after I had measured these nights. Read then exactly at the saved places, the light is %s times the noise (%s expected); %s of 100 other places are as bright" % (day(in_2022[0]["night_utc"]).split(",")[0], day(in_2022[1]["night_utc"]), listed("signal", 2), listed("signal_expected", 2), listed("other_places_as_bright_percent", 2)), "predictions.csv"),
    ("I had saved these two places together with those of 23 other nights, and looked at %s of the others, too. %s can't be used (on %s, a star covers the place; on %s, the light is far too bright to be the object alone). %s show the light (%s times the noise; one of them, March 24, 2017, I had looked at once before). %s show little or nothing (%s, where %s is expected). The %s usable ones alone give %.1f times the noise (%.1f expected); with the two nights of 2022, it is %.1f (%.1f expected). One of the eight, April 30, 2003, can't be used by the separate programs, because a star or a gap covers the place; without it, the other seven give %.1f (%.1f expected)" % (word[len(second_looks)], word[len(second_looks) - len(good)].capitalize(), day(next(r["night_utc"] for r in second_looks if "covers" in r["remark"])), day(next(r["night_utc"] for r in second_looks if "far too bright" in r["remark"])), word[len(shown)].capitalize(), sides(shown, "signal"), word[len(poorly)].capitalize(), sides(poorly, "signal"), sides(poorly, "signal_expected"), word[len(good)], eight, eight_due, usable, usable_due, *total([(float(r["signal"]), float(r["signal_expected"])) for r in good if "a star or a gap covers the place" not in by_night[r["night_utc"]]["remark"]])), "predictions.csv"),
    ("The orbit then led to %s" % day(in_2022[0]["night_utc"]) if in_2022[0]["night_utc"] in nights else "?", "predictions.csv, positions_blanco.psv"),
    ("In the images of %s nights (six for one of the invented moons), they found one object, on a path within %.2f arcsec of mine on every night, and nothing along the other two" % (word[len(blind)], max(column(blind, "found_path_from_mine_arcsec"))), "blind_test.csv"),
    ("On %d nights that are not in the table, the separate programs took the light" % len(counted) if all(r["helped_to_find"] == "no" and r["night_utc"] not in nights for r in counted) and by_night["2022-09-02"] in counted else "?", "other_nights.csv: counted"),
    ("Added up, each night with the weight of the light expected, it is %.1f times the noise, where %.1f is expected" % (found, due), "other_nights.csv: counted"),
    ("%s of these nights are also in the sum of the saved nights above" % word[len(double)].capitalize(), "other_nights.csv, predictions.csv"),
    ("The other %s alone give %.1f (%.1f expected)" % (word[len(fresh)], *summed(fresh)), "other_nights.csv, predictions.csv"),
    ("that moves the calculated place by %.1f arcsec" % moved, "the place from Horizons on the page, sighting_2026.csv"),
    ("The dot that the others reported stood at %.5f, %+.5f" % (float(others[0]["ra_deg"]), float(others[0]["dec_deg"])), "sighting_2026.csv"),
    ("on January 21, 2026, 03:04 UT" if others[0]["time_utc"][:16] == "2026-01-21T03:04" and "2461061.627847" in link else "?", "sighting_2026.csv, horizons.csv"),
    ("comes within %.2f arcsec of my positions of that year" % max(column(left, "distance_arcsec")), "seasons_left_out.csv"),
    ("If one of the %s years is left out" % word[len({r["time_utc"][:4] for r in left})] if len(left) == len(rows) else "?", "seasons_left_out.csv"),
    ("The errors of single positions are %.2f to %.2f arcsec" % (min(errors), max(errors)), "positions_*.psv: rmsRA"),
    ("%s of the %s positions are less than 4 times as strong as the noise" % (word[faint].capitalize(), word[len(rows)]), "positions_*.psv: logSNR"),
    ("within %.2f arcsec of mine, but two came out clearly weaker" % max(apart) if len(weak) == 2 else "?", "second_measurement.csv"),
    ("the second of %s at %.1f times the noise, the first of %s at %.1f" % (day(weak[0][1]), weak[0][2], day(weak[1][1]), weak[1][2]) if [r["time_utc"] for r in again if r["label"] == weak[0][0]].index(weak[0][1]) == 1 and [r["time_utc"] for r in again if r["label"] == weak[1][0]].index(weak[1][1]) == 0 else "?", "second_measurement.csv"),
    ("On March 23, 2017, there is almost nothing at the place: %.1f to %.1f times the noise in %s measurements, where %.1f to %.1f is expected" % (min(poor)[0], max(poor)[0], word[len(poor)], min(b for _, b in poor), max(b for _, b in poor)), "other_nights.csv, predictions.csv"),
    ("On the %d nights together, it shows %.0f%% of the light" % (len(counted), 100 * found / due), "other_nights.csv"),
    ("On August 30, 2022, it is %.1f magnitudes brighter than on the other four nights in my measurement" % (mean(column([r for r in rows if r["obsTime"][:4] != "2022"], "mag")) - mean(column([r for r in rows if r["obsTime"][:4] == "2022"], "mag"))), "positions_*.psv: mag"),
]
more = [
    ("went to the Minor Planet Center on %s (submissions" % sent, "positions_blanco.psv: remarks"),
    ("a first orbit came from three dots of %s and two of %s" % (month(start_2003), month(start_2019)) if len(start_2003) == 3 and len(start_2019) == 2 else "?", "other_nights.csv, positions_cfht.psv"),
    ("Two dots, of %s, fitted one orbit" % " and ".join(map(day, taken)), "predictions.csv"),
    ("February 8, 2003: the place was saved at %s UT on %s" % (last["written_down_utc"][11:16], day(last["written_down_utc"])) if last["night_utc"] == "2003-02-08" else "?", "predictions.csv: last row"),
    ("The seven nights were %s, %s, and %s" % (month(start_2003), ", ".join(map(day, taken)), month(start_2019)) if sorted(r["night_utc"] for r in blind) == sorted(start_2003 + taken + start_2019) else "?", "blind_test.csv"),
    ("one of the other %d would lie within %s arcsec" % (len(near) - 1, near[0]["distance_arcsec"]), "sightings_near.csv"),
    ("of the %d known outer moons" % len(table("known_moons.csv")), "known_moons.csv"),
    ("tracklet %s of %s, belongs to its observers (Magellan Baade Telescope, station %s, program code %s)" % (others[0]["tracklet"], day(others[0]["time_utc"]), others[0]["station"], others[0]["program_code"]), "sighting_2026.csv"),
    ("leaves out my two positions of 2018, fits the orbit to the other %s" % word[len(rows) - sum(r["obsTime"][:4] == "2018" for r in rows)], "positions_*.psv"),
    ("largest %.2f arcsec" % max(column([r for r in left if r["time_utc"][:4] == "2018"], "distance_arcsec")), "seasons_left_out.csv"),
    ("my %s and %s positions (ADES)" % (word[len(blanco)], word[len(cfht)]), "positions_*.psv"),
    ("the %d exposures behind them" % len({r["image_in_the_archive"] for r in images}), "images.csv"),
    ("%s come from several exposures added up along the motion of the object (note K), %s from one" % (word[sum(r["notes"] == "K" for r in rows)].capitalize(), word[sum(r["notes"] != "K" for r in rows)]), "positions_*.psv"),
    ("It gave the place in 2017 and 2018 to %.0f to %.0f arcsec" % (min(column(first_looks.values(), "place_known_to_arcsec")), max(column(first_looks.values(), "place_known_to_arcsec"))), "predictions.csv"),
    ("looked on %s nights. None passed the limit that I had set (at most 2 of 100 other places as bright)" % word[len(first_looks)] if all(float(r["other_places_as_bright_percent"]) > 2 for r in first_looks.values() if r["other_places_as_bright_percent"]) else "?", "predictions.csv"),
    ("Then I saved the places on %s nights, %s of them (%s) for the second time" % (word[len(second_looks)], word[len(set(first_looks) & {r["night_utc"] for r in second_looks})], " and ".join(day(n) for n in sorted(set(first_looks) & {r["night_utc"] for r in second_looks}))), "predictions.csv"),
    ("On %s of them together there is %.1f times the noise (%.1f expected)" % (word[len(good)], eight, eight_due), "predictions.csv"),
    ("Result: %s times the noise, %.0f%% of the light expected, 0 of 3,997 places" % (last["signal"], 100 * float(last["signal"]) / float(last["signal_expected"])), "predictions.csv"),
    ("which doesn't know this night, it is %s" % feb_8["own_found"], "other_nights.csv"),
    ("Read then exactly at the saved places, the light is %s times the noise. The two positions of August 30, 2022 that went to the Minor Planet Center lie %s arcsec from the places saved beforehand" % (listed("signal", 2), " and ".join(re.findall(r"\d\.\d\d", in_2022[0]["remark"]))), "predictions.csv"),
    ("only the first position is strong enough (%s arcsec from its place)" % re.findall(r"\d\.\d\d", in_2022[1]["remark"])[0], "predictions.csv"),
    ("has %s sightings near Jupiter since January 2000: in a square of 10 by 10 degrees around the planet" % all_sightings, "sightings_near.csv: first line"),
    ("%d of them come within half a degree of the orbit, and only %s comes closer than %.0f arcsec" % (len(near), near[0]["tracklet"], float(near[1]["distance_arcsec"])), "sightings_near.csv"),
    ("The place is known to %s arcsec in one direction" % others[0]["place_known_to_arcsec"], "sighting_2026.csv"),
    ("The next one, %s of %s," % (near[1]["tracklet"], day(near[1]["date_utc"])), "sightings_near.csv"),
    ("is %d x (%s / 1800)^2, about 1 in %s" % (len(near) - 1, near[0]["distance_arcsec"], round_5(1 / luck)), "sightings_near.csv"),
    ("it differs by %s arcsec an hour" % near[0]["motion_differs_arcsec_per_hour"], "sightings_near.csv"),
    ("has %d other nights whose public images I have" % len(other), "other_nights.csv"),
    ("(check.py: misfit %.0f, where about %d is expected). Their two positions alone add %.0f of it, where %d is expected; chance gives that in about 1 of %.0f cases" % (both_misfit, both_free, added, added_free, 1 / chance), "output.txt, orbits.csv"),
    ("for %s, the separate programs expect %s times the noise, no less than on some of the ten, and find %s" % (day(unseen["night_utc"]), unseen["signal_expected"], unseen["signal_found"]) if sum(float(r["signal_expected"]) <= float(unseen["signal_expected"]) for r in second_looks) > 1 else "?", "other_nights.csv, predictions.csv"),
    ("%s of the %d are also in the sum of the saved nights on the page: %s. For them, this is a second measurement of the same images, not new proof. They give %.1f times the noise (%.1f expected), the other %s %.1f (%.1f expected)" % (word[len(double)].capitalize(), len(counted), both_names(double), *summed(double), word[len(fresh)], *summed(fresh)), "other_nights.csv, predictions.csv"),
    ("so its places lie %.1f arcsec from those of my own programs here" % moved, "the place from Horizons on the page, sighting_2026.csv"),
    ("The sighting of 2026 is %s arcsec from the orbit, not" % " and ".join(r["distance_arcsec"] for r in others), "sighting_2026.csv"),
    ("On %d, the separate programs found neither a star nor a gap in the way" % len(counted), "other_nights.csv"),
    ("%.1f times the noise where %.1f was expected (the separate programs), %.1f of %.1f (when I looked at the place saved beforehand, predictions.csv) and %.1f of %.1f (the programs behind my positions, column own_found)" % (*poor[0], *poor[2], *poor[1]), "other_nights.csv, predictions.csv"),
    ("I compared about 150 orbits with the file in this way, so one lucky match as close as this one would turn up in about 1 of %d such searches" % round(1 / luck / 150, -1), "sightings_near.csv"),
]
# the table of the page
names, bad, cells = {"T14": "Canada-France-Hawaii", "W84": "Blanco"}, [], 0
lines = [[c.strip() for c in line.strip("|").split("|")] for line in text.split("\n") if re.match(r"\|(January|February|March|April|May|June|July|August|September|October|November|December) \d", line)]
distance = {r["obsTime"]: d for r, d in zip(rows, [None] * len(rows))}
for m in re.finditer(r"(EMv81[a-e])  (\S{16})  \S+\s+east ([+-][\d.]+)  north ([+-][\d.]+)", printed):
    for r in rows:
        if r["obsTime"][:16] == m[2]:
            distance[r["obsTime"]] = math.hypot(float(m[3]), float(m[4]))
for cells_, night in zip(lines, nights):
    two = [r for r in rows if r["obsTime"][:10] == night]
    want = [day(night), names[two[0]["stn"]], str(len({r["image_in_the_archive"] for r in images if r["mid_exposure_utc"][:10] == night})), " and ".join("%.1f" % 10 ** float(r["logSNR"]) for r in two)]
    for have, should in zip(cells_, want):
        cells += 1
        if have != should:
            bad.append("%s: %s on the page, %s in the files" % (night, have, should))
    for have, r in zip(cells_[4].split(" and "), two):
        cells += 1
        if abs(float(have) - distance[r["obsTime"]]) > 0.0058:                      # half a unit here, and the rounding in output.txt
            bad.append("%s: distance %s on the page, %.2f in output.txt" % (night, have, distance[r["obsTime"]]))
wrong = len(bad) + (len(lines) != len(nights))
print("The table: %d rows, %d numbers and words compared with the files, %d different" % (len(lines), cells, len(bad)))
for line in bad:
    print("  " + line)
PARTS = (("The rows at the top of the page", upper, checks_front), ("The text of the page", page, checks), ("README.md", readme, more))
for title, body, part in PARTS:
    print(title)
    for words, source in part:
        ok = words in body
        wrong += not ok
        print("  %-9s  %-100s  %s" % ("ok" if ok else "DIFFERENT", words, source))
total_checks = sum(len(part) for _, _, part in PARTS)
print("\n%d of %d agree." % (total_checks - sum(words not in body for _, body, part in PARTS for words, _ in part), total_checks))
print("""Not in these files, the most important ones: how many of all public sightings are within 5 degrees of Jupiter, and the single positions of ABR64P; that about 150
orbits were compared with the public file; when I first saw the sighting of 2026, where February 8, 2003 would lie without it, and where the orbit without August 30, 2022 puts it; how the
sighting lies along and across the error of the place, the misfit with other errors for it, and how the 27 other positions from that
telescope scatter; what Horizons answers (open the links in horizons.csv); the two invented paths of the blind test and the 20 to 80 arcsec by
which all three were moved; when the places in predictions.csv were written down, and
the saved files behind their checksums; the limits of the test on ten nights; the six nights that
were measured and not used; the known asteroids; the eleven images of July 12, 2010; how the brightness of August 30, 2022 splits into
distance and the rest, and what the separate programs measure for it; the search for other orbits; and that none of the candidates of
others is this object.""")
sys.exit(1 if wrong else 0)
