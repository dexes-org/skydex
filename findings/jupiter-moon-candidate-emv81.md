---
# Copyright (c) 2027 Mars Projects LLC. Text, tables, positions and pictures: CC BY 4.0, please credit Eric Magvas. Code: MIT.
id: "jupiter-moon-candidate-emv81"
name: "Candidate moon of Jupiter in the Himalia group"
short_description: "A possible new moon of Jupiter, about a mile wide, tracked from 2003 to 2022 in public telescope images"
claim: "EMv81 is a candidate satellite of Jupiter, about 2 km wide (r = 24.3), that circles the planet in 268 days. One orbit fits ten positions on five nights from 2003 to 2022 (rms 0.13 arcsec). It also leads, to within about 0.6 arcsec, to the only earlier report: two positions by others on January 21, 2026, which it does not use."
claim_type: candidate
kind: Irregular satellite of Jupiter
uat:
- Jovian satellites
- Irregular satellites
- Orbit determination
- Astrometry
moving: true
discoverer: Eric Magvas (@ericmagvas)
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: "findings/assets/jupiter-moon-candidate-emv81/added-up.webp"
  cutout_label: "Dot in the middle: the possible moon. Its five nights from 2003 to 2022 added up, each centered where the orbit puts it; 24 arcsec wide. The other spots are what is left of stars"
  cutouts:
  - src: "findings/assets/jupiter-moon-candidate-emv81/added-up.webp"
    label: "Dot in the middle: the possible moon. Its five nights from 2003 to 2022 added up, each centered where the orbit puts it; 24 arcsec wide. The other spots are what is left of stars"
  - src: "findings/assets/jupiter-moon-candidate-emv81/added-up-beside.webp"
    label: "Control: the same five nights, 18 arcsec beside the orbit; 24 arcsec wide. Nothing in the middle; the bright spots are what is left of stars"
  - src: "findings/assets/jupiter-moon-candidate-emv81/six-nights.webp"
    label: "Dot in the middle: the same, night by night, 12 arcsec per window: its five nights and, at the end of the second row, February 8, 2003, where I had predicted it. Bottom row: control, the nights of the top row, 18 arcsec beside. The two other spots in the middle window are stars"
  crosshair: false
  scale_label: "North up, east left; width in each caption"
coords:
  ra_deg: 131.8278692
  dec_deg: 19.4216818
  epoch_mjd: 52697.3419
identifiers:
- EMv81
summary_rows:
- label: "Seen before by others"
  value: "once, on January 21, 2026"
  dim: "two positions with the Magellan Baade Telescope in Chile (tracklet j3124c3), without an orbit; the first sighting is theirs"
- label: "Weakest"
  value: "every single dot is faint: 3.2 to 6.6 times the noise"
  dim: "seven of the ten positions are below 4; on March 23, 2017, almost nothing shows at the place"
- label: "Predicted, then seen"
  value: "on February 8, 2003, August 30 and September 2, 2022, at 4.5, 6.2 and 3.8 times the noise"
  dim: "light exactly at the places that I had written down before I looked; 4.6, 5.0 and 4.4 expected; of ten other saved nights, three show it, five show little or nothing, and two can't be used"
- label: "Match with the earlier sighting"
  value: "0.6 arcsec from the calculated place"
  dim: "one orbit through my ten positions and their two is possible, too; by luck, only about one orbit in 65,000 would have one of the 21,238 public sightings near Jupiter this close"
- label: "Size and orbit"
  value: "about 2 km (1.3 miles) wide, 268 days per orbit"
  dim: "width if it reflects 4% of the light"
- label: "Group"
  value: "Himalia"
  dim: "by average orbit; it moves forward, with the spin of the planet, like the 11 known moons of this group"
- label: "Where to look"
  value: "known to 0.2 arcsec in mid-January 2027"
  dim: "positions from January 5 to May 30, 2027 in ephemeris_2027.csv"
- label: "Status"
  value: "candidate, not yet confirmed"
  dim: "reported to the Minor Planet Center on January 1, 2027"
reproduce:
  command: "cd findings/code/jupiter-moon-candidate-emv81 && python3 check.py de440s.bsp"
  files:
  - path: "findings/code/jupiter-moon-candidate-emv81/README.md"
    label: "Start here: a check in two minutes, what the files are, how to repeat everything"
  - path: "findings/code/jupiter-moon-candidate-emv81/check.py"
    label: "My positions and those of the earlier sighting against the orbit, or the orbit without one year against that year"
  - path: "findings/code/jupiter-moon-candidate-emv81/count_again.py"
    label: "Counts the main numbers in the text and the table again from the files, and names the most important ones that the files can't show"
  - path: "findings/code/jupiter-moon-candidate-emv81/ephemeris_2027.csv"
    label: "Where to look: predicted positions, brightness, motion and errors, January 5 to May 30, 2027"
  - path: "findings/code/jupiter-moon-candidate-emv81/sighting_2026.csv"
    label: "The earlier sighting by others, against the orbit"
  - path: "findings/code/jupiter-moon-candidate-emv81/sightings_near.csv"
    label: "All public sightings within half a degree of the orbit"
  - path: "findings/code/jupiter-moon-candidate-emv81/predictions.csv"
    label: "Places written down before I looked there: every look, hits and misses"
  - path: "findings/code/jupiter-moon-candidate-emv81/other_nights.csv"
    label: "Light at the calculated place on 28 other nights"
  - path: "findings/code/jupiter-moon-candidate-emv81/blind_test.csv"
    label: "The blind test, night by night"
  - path: "findings/code/jupiter-moon-candidate-emv81/positions_blanco.psv"
    label: "The six positions from the Dark Energy Camera (ADES)"
  - path: "findings/code/jupiter-moon-candidate-emv81/positions_cfht.psv"
    label: "The four positions from the Canada-France-Hawaii Telescope (ADES)"
  - path: "findings/code/jupiter-moon-candidate-emv81/second_measurement.csv"
    label: "The ten positions measured again by separate programs"
  - path: "findings/code/jupiter-moon-candidate-emv81/images.csv"
    label: "The names of the 23 exposures behind the positions"
  - path: "findings/code/jupiter-moon-candidate-emv81/orbits.csv"
    label: "The orbit with its errors"
  - path: "findings/code/jupiter-moon-candidate-emv81/covariances.csv"
    label: "Covariances of the orbit"
  - path: "findings/code/jupiter-moon-candidate-emv81/horizons.csv"
    label: "The orbit in the form that JPL Horizons takes, with two links"
  - path: "findings/code/jupiter-moon-candidate-emv81/seasons_left_out.csv"
    label: "The orbit without one year against the positions of that year"
  - path: "findings/code/jupiter-moon-candidate-emv81/mean_orbits.csv"
    label: "Average orbits of EMv81 and of the 107 known outer moons"
  - path: "findings/code/jupiter-moon-candidate-emv81/group_chart.csv"
    label: "The Himalia group among them (the chart)"
  - path: "findings/code/jupiter-moon-candidate-emv81/COLUMNS.txt"
    label: "What every column means, with units"
  - path: "findings/code/jupiter-moon-candidate-emv81/fit_orbit.py"
    label: "The orbit, from the position files alone"
  - path: "findings/code/jupiter-moon-candidate-emv81/leave_one_season_out.py"
    label: "The test with one year left out"
  - path: "findings/code/jupiter-moon-candidate-emv81/mean_orbits.py"
    label: "Makes mean_orbits.csv and the chart"
  - path: "findings/code/jupiter-moon-candidate-emv81/ephemeris_2027.py"
    label: "Makes ephemeris_2027.csv"
  - path: "findings/code/jupiter-moon-candidate-emv81/horizons.py"
    label: "Makes horizons.csv and links for other times and years"
  - path: "findings/code/jupiter-moon-candidate-emv81/jupiter_orbit.py"
    label: "The orbit calculation used by all programs"
  - path: "findings/code/jupiter-moon-candidate-emv81/known_moons.csv"
    label: "The 107 known outer moons, from JPL Horizons"
  - path: "findings/code/jupiter-moon-candidate-emv81/start.csv"
    label: "Rough starting point for the fit"
  - path: "findings/code/jupiter-moon-candidate-emv81/output.txt"
    label: "What fit_orbit.py, leave_one_season_out.py and check.py print"
  - path: "findings/code/jupiter-moon-candidate-emv81/CITATION.cff"
    label: "How to cite"
  - path: "findings/code/jupiter-moon-candidate-emv81/acknowledgments.txt"
    label: "Acknowledgments that the archives ask for"
  data_inputs: "Needs Python 3.9 or later with numpy, scipy, astropy and jplephem, and JPL's planet file de440s.bsp in the same folder as the programs (33 MB, https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp). The images are in the NOIRLab Astro Data Archive and at the Canadian Astronomy Data Centre, under the names in images.csv"
credit:
  observed_by: "Dark Energy Camera on the Víctor M. Blanco 4-meter Telescope: based on observations at NSF Cerro Tololo Inter-American Observatory, a program of NOIRLab (NOIRLab Prop. ID 2017A-0367, 2018A-0393 and 2022A-246202; PI: S. Sheppard), which is managed by the Association of Universities for Research in Astronomy (AURA) under a cooperative agreement with the U.S. National Science Foundation. Canada-France-Hawaii Telescope: program 03AC17 (PI: B. Gladman). The object was found with the help of images of NOIRLab Prop. ID 2019B-1010 (PI: J. Peña; September 1 and 2, 2019) and of Canada-France-Hawaii program 03AH55 (PI: S. Sheppard; February 26, 2003), and tested with images of program 02BE10 (February 8, 2003). The programs of all other test nights are named in acknowledgments.txt. The earlier sighting of January 21, 2026 (tracklet j3124c3) belongs to its observers at the Magellan Baade Telescope (station 269); by its program code (7), it seems to come from Scott Sheppard's surveys"
  measured_by: Eric Magvas
  found_by: "Eric Magvas (the path from 2003 to 2022). The first sighting is that of January 21, 2026, by others (by its program code, it seems to come from Scott Sheppard's surveys): tracklet j3124c3 in the Minor Planet Center's public file"
data:
  survey: "Canada-France-Hawaii Telescope (MegaCam) and Dark Energy Camera (Blanco 4-meter Telescope)"
  release: "Public images from the Canadian Astronomy Data Centre and the NOIRLab Astro Data Archive, 2003 to 2022; test nights from 2001 to 2023"
  usage_rules: "Public archive data. Only positions, image names and small processed pictures are included. The lines that the archives ask for are in acknowledgments.txt"
known_check:
  date: "2027-01-01"
  sources:
  - "JPL's 115 known moons of Jupiter, December 30, 2026"
  - "The Minor Planet Center's file of isolated tracklets, January 1, 2027"
  - "Candidate moons that others had published by January 1, 2027: the Jovian Moon Hunt (Sam Deen, Maia K, K Ly and Aditya Singh, https://github.com/thunkii/jovian-moon-hunt), and James Mifflin, Anton Sibilev, Matthew Lee and Paul Friend on skydex.org"
  - "Ashton, Beaudoin and Gladman 2020, PSJ 1, 52 (https://doi.org/10.3847/PSJ/abad95): 52 detections in images of September 8, 2010, without orbits; on that night, EMv81 stood 2.5 degrees from the middle of that field, which is one degree wide"
  result: "EMv81 is not a known moon and not among the candidates of others. One public sighting lies on its orbit: tracklet j3124c3 (Magellan Baade Telescope, January 21, 2026), two positions without an orbit."
reported_to: "Minor Planet Center, January 1, 2027. Waiting for review"
viewer_data:
  plot:
    made_from: {"file": "findings/code/jupiter-moon-candidate-emv81/group_chart.csv", "x": "mean_a_million_km", "y": ["mean_i_deg"], "by": "kind"}
    mode: "scatter"
    x_label: "Average semi-major axis (million km)"
    y_label: "Average inclination (degrees), Himalia group"
    series:
      - label: "Known moons (JPL)"
        style: points
        points:
          [[11.44, 29], [11.71, 28.9], [11.7, 27.2], [11.14, 28], [12.26, 28.1], [11.48, 28.1], [11.4, 30.1], [11.72, 28.7], [11.42, 29.3], [11.1, 27.8], [11.78, 28.1]]
      - label: "Candidate (this entry)"
        style: points
        points:
          [[11.99, 28.1]]
---

## Plain-language summary
I found a faint dot in old public telescope images that may be a new moon of Jupiter, which has 115 known ones. It is probably a dark rock about 2 kilometers (a little over a mile) wide that circles Jupiter once in nine months, in the same direction as the planet spins. Others had seen it once: on January 21, 2026, with a Magellan telescope in Chile. So the first sighting is theirs. What was missing was the path. I followed the dot through five nights from 2003 to 2022, and the path leads to their sighting, although the calculation of the path doesn't use it. It is a candidate until the Minor Planet Center confirms it.

## Introduction
Himalia, Jupiter's largest outer moon, has ten known smaller companions on similar orbits ([groups of outer moons: Brozović and Jacobson 2017](https://doi.org/10.3847/1538-3881/aa5e4d)). EMv81 would be one more. So far, it was only a dot from a single night in the Minor Planet Center's public file of unidentified sightings.

## Methods
In images of February 26, 27 and 28, 2003 (Canada-France-Hawaii Telescope), I searched for dots that move like a moon of Jupiter, and joined one of them to a pair of dots of September 1 and 2, 2019 (Blanco telescope). Two dots, of March 26, 2017 and May 12, 2018, fitted this rough orbit and made it sharp. They are no test: in areas that wide, 19 and 3 of 100 random places are as bright. The orbit then led to August 30, 2022. On the five nights in the table, I measured two positions each against Gaia stars. February 26, 2003 is not among them, because its two positions disagree, nor are the nights of 2019: their field is so crowded that 9 to 21 of 100 random places are as bright.

## Results
**The sighting by others.** When I had an orbit through the first seven nights, I compared it with the public sightings near Jupiter in the Minor Planet Center's file. One lies on it, with the same motion: two positions of January 21, 2026 (tracklet j3124c3). The file of January 1, 2027 has 21,238 such sightings since January 2000. From the orbit of this page, the two positions are 0.6 arcsec away. The orbit doesn't use them, but they were one of two tests that kept August 30, 2022 in it. Without that night, they are 0.6 arcsec away, too, but the calculated place is then known only to 2.4 arcsec. One orbit through my ten positions and their two is possible (misfit 26, where about 18 is expected, if theirs are good to 0.15 arcsec; their two alone add 10 of it, where 4 is expected). The next sighting is 121 arcsec away. By luck, only about one orbit in 65,000 would have one of these sightings this close. I compared about 150 orbits in this way, so a match like this would turn up by luck in about 1 of 430 such searches.

**Predicted, then seen.** I wrote down where the object should be (the places are in `predictions.csv`), and only then looked, exactly there. On February 8, 2003, in three images that no search of mine had used, there was light of 4.5 times the noise (4.6 expected), and none of 3,997 other places was as bright. This strongly supports the object of 2003. For August 30 and September 2, 2022, I had saved the places, too, but noticed it only after I had measured these nights. Read then exactly at the saved places, the light is 6.2 and 3.8 times the noise (5.0 and 4.4 expected); 0.9 and 0.2 of 100 other places are as bright.

I had saved these two places together with those of 23 other nights, and looked at ten of the others, too. Two can't be used (on May 11, 2018, a star covers the place; on December 9, 2001, the light is far too bright to be the object alone). Three show the light (2.5 to 3.7 times the noise; one of them, March 24, 2017, I had looked at once before). Five show little or nothing (-1.4 to 1.4, where 1.8 to 3.2 is expected). The eight usable ones alone give 4.8 times the noise (7.7 expected); with the two nights of 2022, it is 8.3 (10.2 expected). One of the eight, April 30, 2003, can't be used by the separate programs, because a star or a gap covers the place; without it, the other seven give 4.6 (7.3 expected). These sums and the sighting of 2026 tie the later dots to the object of 2003.

**Blind test.** Separate programs got three paths, each moved by 20 to 80 arcsec: that of EMv81 and those of two invented moons, without being told which was which. In the images of seven nights (six for one of the invented moons), they found one object, on a path within 0.24 arcsec of mine on every night, and nothing along the other two. I had found it on the same nights, so this shows that the light is there, not that it is one moon.

**Other nights.** On 17 nights that are not in the table, the separate programs took the light exactly where their own orbit puts the object. Added up, each night with the weight of the light expected, it is 5.4 times the noise, where 7.6 is expected. Eight of these nights are also in the sum of the saved nights above. For them, this is a second measurement of the same images, not new proof. The other nine alone give 1.6 (3.3 expected).

**Check it yourself.** From my orbit, [JPL's Horizons](https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND=%27%3B%27&OBJECT=%27EMv81%27&EPOCH=2458249.5&ECLIP=J2000&EC=0.401033885064&QR=5.248210829852&TP=2458566.246153789&OM=215.7978036014&W=43.0829395401&IN=5.3135078275&MAKE_EPHEM=YES&OBJ_DATA=NO&EPHEM_TYPE=OBSERVER&CENTER=%27269%40399%27&TLIST=%272461061.627847%202461061.637766%27&TLIST_TYPE=JD&TIME_TYPE=UT&QUANTITIES=%271%27&ANG_FORMAT=DEG&CSV_FORMAT=YES) puts EMv81 at 108.74187, +22.81606 degrees on January 21, 2026, 03:04 UT. The dot that the others reported stood at 108.74179, +22.81594, 0.5 arcsec away. Horizons takes Jupiter as a point, without its flattening and its moons. Here, that moves the calculated place by 0.8 arcsec, so this check is good to about 1 arcsec.

|Night|Telescope|Images|Strength of the two positions, times the noise|Distance from the orbit, arcsec|
|---|---|---|---|---|
|February 27, 2003|Canada-France-Hawaii|3|3.7 and 5.4|0.30 and 0.17|
|February 28, 2003|Canada-France-Hawaii|3|3.2 and 3.7|0.13 and 0.10|
|March 26, 2017|Blanco|7|3.6 and 3.6|0.17 and 0.30|
|May 12, 2018|Blanco|8|3.7 and 6.6|0.24 and 0.05|
|August 30, 2022|Blanco|2|4.6 and 3.7|0.09 and 0.08|

If one of the four years is left out, the orbit from the others comes within 0.45 arcsec of my positions of that year. The errors of single positions are 0.09 to 0.20 arcsec. 1 arcsec is about 1/1,900 of the Moon's width.

## Discussion
The weak points:

- **Every single dot is faint.** Seven of the ten positions are less than 4 times as strong as the noise. Separate programs measured all ten again, within 0.15 arcsec of mine, but two came out clearly weaker: the second of March 26, 2017 at 2.5 times the noise, the first of May 12, 2018 at 3.1.
- **It doesn't always show.** On March 23, 2017, there is almost nothing at the place: 0.3 to 1.0 times the noise in three measurements, where 2.5 to 4.5 is expected. On the 17 nights together, it shows 71% of the light that its brightness would give.
- **The position in 2027 rests on one night.** Without August 30, 2022, it would be known only to 1.1 arcsec in January.
- **Brighter in 2022.** On August 30, 2022, it is 0.5 magnitudes brighter than on the other four nights in my measurement and 1.0 (error 0.2) in that of the separate programs. About a quarter of a magnitude of that comes from its distance and its angle to the Sun; the rest may be noise, or its shape as it turns. It isn't a star: eleven images of July 12, 2010 show the same piece of sky without the object.

One good night with a large telescope could settle it.

## Corrections
- January 2, 2027: this page and the README first read as if I had seen the sighting of January 21, 2026 only after the orbit was finished. That is true only of my orbit through the first seven nights. The orbit of this page was fitted later, on the morning of January 1, 2027. It doesn't use the sighting, but the sighting was one of two tests that kept August 30, 2022 among my positions. And the place saved for February 8, 2003 came from an orbit that already used the sighting; `predictions.csv` didn't say so. Without the sighting, it would lie 0.05 arcsec away.
- January 2, 2027: the credits named only the programs behind my positions. They left out two whose images helped me to find the object, 2019B-1010 (PI: J. Peña) and 03AH55 (PI: S. Sheppard), and nine more whose images I measured or looked at to test it. All of them are named now in acknowledgments.txt, three of them on this page, too. New as well: by its program code, the sighting of 2026 seems to come from Scott Sheppard's surveys.
- January 2, 2027: more exact words here, in the README and in the tables, where the first version sounded better than the files: February 8, 2003 strongly supports the object of 2003, where the page said confirms; how the sighting of 2026 fits; the chance of such a match (about one orbit in 65,000; the first version said 70,000 here and 68,000 in the README, because two tables had calculated most telescopes as if they stood on Cerro Tololo); the next sighting, 121 arcsec away, not 122; that I measured August 30 and September 2, 2022 before I read the light at their saved places; the saved nights that show little or nothing; the 17 other nights, where the places come from the separate programs' own orbit, and eight are also in the sum of the saved nights; December 9, 2001, on which the separate programs were almost blind; the blind test, in which one invented moon was searched on six nights, not seven; the 13 saved nights that I didn't look at; the check with JPL's Horizons, which is good only to about 1 arcsec; the brightness of August 30, 2022; and the search for other orbits. New in `predictions.csv`: the saved places themselves. My positions and the orbit have not changed.
