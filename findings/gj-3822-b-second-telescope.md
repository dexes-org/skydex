---
id: gj-3822-b-second-telescope
name: "GJ 3822 b"
short_description: "A cold planet suggested in 2019 around a red dwarf 66 light-years away shows up again in a second telescope"
claim: "The 661-day planet candidate that Tuomi et al. (2019) reported at the red dwarf GJ 3822 from 66 HARPS nights shows up again in 153 public HARPS-N nights that they did not use, which we read as a confirmation. HARPS-N alone gives a swing of 7.5 ± 1.0 m/s at 642 days, HARPS alone 6.3 ± 1.4 m/s at 619 days. Together: 632 (628 to 638) days, at least 64 ± 9 Earth masses, orbit possibly round. Inside the range published in 2019, None of 3,200 made-up sets with star noise and no planet reach the HARPS-N signal. Strength is the same in both telescopes, in both halves of HARPS-N and in blue, green and red light. Gaia DR4 positions limit the true mass to 0.52 Jupiters (99.7%). Two tests missed: HARPS alone does not predict HARPS-N, because its best orbit is wrong, and a stricter noise test gave 1 in 580 where we had asked for 1 in 1,000. The 25.15-day candidate listed in 2022 is not seen (0.6 ± 0.5 m/s where 6.6 is expected). Not reviewed by an astronomer."
claim_type: measurement
kind: exoplanet
uat:
  - Exoplanets
  - Radial velocity
  - M dwarf stars
  - Exoplanet detection methods
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 210.582
  dec_deg: 13.690
identifiers:
  - "GJ 3822"
  - "HIP 68570"
  - "TIC 72599316"
  - "Gaia DR4 1229977414080680192"
summary_rows:
  - label: one orbit
    value: "632 days"
    dim: "628 to 638"
  - label: smallest possible mass
    value: "64 Earths"
    dim: "55 to 73"
  - label: largest possible mass
    value: "165 Earths"
    dim: "99.7% limit from Gaia"
  - label: swing of the star
    value: "7.1 m/s"
    dim: "6.2 to 8.0"
  - label: nights used
    value: "219"
    dim: "66 HARPS, 153 HARPS-N"
  - label: distance from Earth
    value: "66 light-years"
reproduce:
  command: "cd gj3822 && python3 recheck.py"
  files:
    - path: findings/code/gj-3822-b-second-telescope/gj-3822-folded.csv
      label: The numbers in the chart
    - path: findings/code/gj-3822-b-second-telescope/gj-3822-speeds.csv
      label: All 219 nightly speeds
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/3bf7d118fb2adbf2805c5cc1f8fa5d04d12438bd"
  data_inputs: "HARPS-N public archive at the TNG (line profiles and spectra); HARPS-RVBank; Gaia DR4 epoch positions"
credit:
  observed_by: "HARPS-N at the Telescopio Nazionale Galileo (mainly the HADES team); ESO HARPS; ESA Gaia"
  measured_by: "HARPS speeds: HARPS-RVBank (Trifonov et al. 2020). HARPS-N speeds, joint orbit, tests and mass limit: Mrigank with AI models"
  found_by: "First suggested by Tuomi et al. 2019 (arXiv:1906.04644). Seen again with HARPS-N by Mrigank, with AI assistance (Claude Opus 5.6, Gemini 4 Neon)"
data:
  survey: "HARPS-N, HARPS, Gaia DR4"
  release: "TNG public archive (2013 to 2023), HARPS-RVBank version 2, Gaia DR4 (December 2026)"
  usage_rules: "Public data. Cite the TNG archive and the observing programs, HARPS-RVBank and ESA/Gaia/DPAC."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive and exoplanet.eu"
    - "arXiv"
    - "GitHub, Skydex, Sciscape"
  result: "The candidate itself is from Tuomi et al. 2019 (arXiv:1906.04644). We found no confirmation with other data. HADES XV (arXiv:2203.04648) lists a different candidate at 25.15 days. A Sciscape post tests a fixed 673-day, very oval catalogue orbit on 46 HARPS-N nights, finds that it fails, notes that a round orbit does better, and does not confirm a planet. The Hybrasil catalogue on GitHub rates the planet ambiguous. The HADES team may have a paper under way."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gj-3822-b-second-telescope/gj-3822-folded.csv", "x": "part_of_orbit", "y": ["harps", "harpsn"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Part of the 632-day orbit"
    y_label: "Speed of the star (m/s)"
    series:
      - label: "HARPS, averages"
        style: points
        points:
          [[0.062, -3.13, 2.09], [0.149, 0.12, 3.53], [0.451, 6.51, 0.79], [0.565, 7.43, 1.23], [0.858, -8.38, 1.55], [0.933, -3.9, 1.95]]
      - label: "HARPS-N, averages"
        style: points
        points:
          [[0.054, -6.93], [0.202, -0.22], [0.304, 6.19], [0.426, 5.67], [0.563, 6.75], [0.694, -3.03], [0.829, -6.75], [0.928, -5.63]]
      - label: "Joint orbit"
        style: line
        points:
          [[0, -4.04], [0.017, -3.71], [0.033, -3.36], [0.067, -2.65], [0.117, -1.51], [0.167, -0.3], [0.183, 0.12], [0.2, 0.54],
           [0.217, 0.98], [0.233, 1.42], [0.267, 2.33], [0.283, 2.79], [0.317, 3.74], [0.333, 4.21], [0.367, 5.17], [0.383, 5.64],
           [0.4, 6.1], [0.433, 6.93], [0.45, 7.28], [0.467, 7.57], [0.483, 7.77], [0.5, 7.84], [0.517, 7.76], [0.533, 7.48],
           [0.55, 6.98], [0.567, 6.23], [0.583, 5.23], [0.6, 4.01], [0.617, 2.63], [0.633, 1.19], [0.65, -0.24], [0.667, -1.57],
           [0.683, -2.75], [0.7, -3.75], [0.717, -4.56], [0.733, -5.19], [0.75, -5.66], [0.767, -6], [0.783, -6.21], [0.8, -6.33],
           [0.817, -6.36], [0.833, -6.33], [0.85, -6.24], [0.867, -6.11], [0.9, -5.73], [0.917, -5.49], [0.933, -5.24], [0.967, -4.67],
           [1, -4.04]]
---

## Plain-language summary
In 2019 a team suggested that a planet circles the red dwarf GJ 3822 about every 661 days, from speeds measured in Chile. Nobody had confirmed it. The public archive of a second telescope, in the Canary Islands, holds 153 more nights of the same star. They show the same swing, with the same strength, in every colour. The planet weighs at least 64 Earths, between Neptune and Saturn, and it is very cold.

## Introduction
GJ 3822 is an early red dwarf 66 light-years away. Tuomi et al. (2019) listed two planet candidates from 66 HARPS nights: one at 661 days (514 to 778) with 41 (11 to 67) Earths, and one at 18.26 days. The HADES survey with HARPS-N later listed a different one, at 25.15 days. None has been confirmed. The star turns once in 18.3 days and has spots that move its speed by about 5 m/s, so a claim needs care.

## Methods
We measured speeds from the public line profiles of HARPS-N for 153 nights between 2013 and 2023, and took the HARPS speeds from HARPS-RVBank. The star's own noise is described by a Gaussian process that comes back with the rotation and fades. To ask how often noise alone looks like this planet, we made sets of speeds with the same nights and the same noise but no planet, and fitted each one twice, with and without an orbit, exactly like the real data. We also measured the HARPS-N speeds in blue, green and red light, checked the line shapes and activity, and fitted Gaia's 59 visits. The rules were written down before each test was run.

## Results

| Test | Result |
|---|---|
| HARPS-N alone, inside the range of 2019 | gain 17.6; best of 3,200 made-up sets 12.8 |
| Both telescopes, any period from 100 to 2,500 days | gain 21.3; best of 3,150 made-up sets 17.2 |
| Strength against the joint orbit: HARPS, HARPS-N first half, second half | 0.89 ± 0.10, 1.10 ± 0.13, 0.95 ± 0.15 |
| Strength in blue, green and red light | 0.90 ± 0.13, 0.97 ± 0.13, 1.08 ± 0.10 |
| Line shapes, hydrogen, calcium and sodium light | no peak near 632 days above chance |
| Gaia's positions | no wobble; true mass below 0.52 Jupiters (99.7%) |

**The planet.** 632 (628 to 638) days, 7.1 ± 0.9 m/s, at least 64 ± 9 Earths, 1.20 times the distance from the Sun to the Earth. The orbit may be round (eccentricity below 0.44, 95%).

**The 25.15-day candidate is not seen.** It should swing the star by 6.6 m/s. With all nights we find 0.6 ± 0.5 m/s. The 18.26-day signal matches the rotation of the star, as others have said.

**A blind check agrees.** A second AI model got the data without the star's name or our results and wrote its own code and its own pass marks. Its verdict is "real planet": 633 ± 5 days, 7.0 ± 0.9 m/s, 65 ± 9 Earths. Its best argument against the planet is a magnetic cycle that stays in step for 15 years. It saw three mild hints of that: a slightly larger swing in red light (2.3 errors), a weak link with line width on part of the nights, and some power near 635 days in hydrogen light in one telescope.

## Discussion
**Tests that missed.** One oval orbit fitted to HARPS alone does not predict HARPS-N, because with so few nights HARPS prefers a wrong orbit of 675 days. The other way round works in all 400 tries. In a stricter noise test that counts the planet itself as noise, about 1 in 580 made-up sets reached the real score, and we had asked for fewer than 1 in 1,000. In an earlier one, 5 of 400 sets did so for one of three noise recipes, with spots that fade more slowly than this star allows. The final test fits the noise again for every set. We wrote it after seeing those results and ran it once.

**What else could be wrong.** HARPS fixes the period to 44 days only, so the timing of the two telescopes is a weak test. We noticed this star in our own search of about 100 stars and found the claim of 2019 afterwards. The shape of the orbit depends on how the spots are described. No astronomer has reviewed this, and AI models working on the same data are not independent confirmation.

**It can be checked.** Between February and July 2027 the star should become about 8 m/s slower (68% range: 6 to 10). By July 2028 it should be about 12 m/s faster again (9 to 14).
