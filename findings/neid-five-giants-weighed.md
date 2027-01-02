---
id: neid-five-giants-weighed
name: "TOI-6175 b"
batch_count: 5
short_description: "Five TESS planet candidates weighed with public NEID speeds: all are giant planets, from 0.38 to 1.7 Jupiters"
claim: "Public NEID velocities move in phase with the transits of five TESS candidates and give the masses of giant planets: TOI-6175 b 0.38 (0.31 to 0.44), TOI-3875 b 0.42 (0.34 to 0.50), TOI-5195 b 0.69 (0.59 to 0.78), TOI-5461 b 1.66 (1.47 to 1.86) and TOI-3737 b 1.10 (0.95 to 1.26) Jupiters. A blind repeat by a second AI model agrees on all five. We found no mass in a paper or catalog. The TRES team had posted rough estimates for three of them on ExoFOP, including a swing of 151 m/s for TOI-3737 (ours: 125 ± 12)."
claim_type: measurement
kind: exoplanet
uat:
  - Exoplanets
  - Radial velocity
  - Hot Jupiters
  - Transit photometry
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 332.47983
  dec_deg: 19.82887
identifiers:
  - "TOI-6175"
  - "TIC 258738570"
  - "TOI-3875"
  - "TIC 153978165"
  - "TOI-5195"
  - "TIC 357145112"
  - "TOI-5461"
  - "TIC 118963720"
  - "TOI-3737"
  - "TIC 96074951"
summary_rows:
  - label: TOI-6175 b
    value: "0.38 MJup"
    dim: "0.31 to 0.44"
  - label: TOI-3875 b
    value: "0.42 MJup"
    dim: "0.34 to 0.50"
  - label: TOI-5195 b
    value: "0.69 MJup"
    dim: "0.59 to 0.78"
  - label: TOI-5461 b
    value: "1.66 MJup"
    dim: "1.47 to 1.86"
  - label: TOI-3737 b
    value: "1.1 MJup"
    dim: "0.95 to 1.26"
reproduce:
  command: "cd neid-giants && python3 recheck.py"
  files:
    - path: findings/code/neid-five-giants-weighed/five-giants.csv
      label: The five planets
    - path: findings/code/neid-five-giants-weighed/neid-controls.csv
      label: Known planets weighed with the same code
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/dfaf93231530ca2ecf484f1f6cb0dc4a1744839c"
  data_inputs: "NEID Archive (NExScI), level 2 velocities and correlation functions; transit times from the TESS team (ExoFOP); TRES velocities from ExoFOP notes"
credit:
  observed_by: "WIYN telescope at Kitt Peak (NEID), teams of Gáspár Bakos (TOI-6175), Samuel Yee and Joshua Winn (TOI-3875, 3737, 5461) and Thomas Beatty (TOI-5195); NASA TESS; TRES (David Latham and team)"
  measured_by: "Periods and radii: the TESS team. Masses: Mrigank with AI models"
  found_by: "The transits: TESS. Earlier rough estimates for TOI-3737, TOI-5461 and TOI-5195: David Latham and the TRES team, in public ExoFOP notes. The masses from NEID: Mrigank, with AI assistance (Claude, GPT-6.3 Astra, Gemini 4 Neon)"
data:
  survey: "NEID, TESS"
  release: "NEID Archive; ExoFOP"
  usage_rules: "Public data. NEID: cite the NEID Archive at NExScI and the programs. TESS: credit NASA and ExoFOP."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive, exoplanet.eu and ExoFOP"
    - "arXiv"
    - "GitHub, Skydex, Sciscape, Hugging Face (orbitlight)"
  result: "All five are TESS candidates without a mass in a paper or catalog. David Latham's public ExoFOP notes came first for three: TOI-3737 (151 m/s from four TRES spectra in January 2025, an orbit from 17 spectra in March 2025, no number given), TOI-5461 (about two Jupiters from two spectra, later an orbit from 13, no number given) and TOI-5195 (less than half a Jupiter from two spectra). We found no earlier estimate for TOI-6175 and TOI-3875, which orbitlight had rated as probable false positives; Keck has five public log entries for TOI-3875 without values. The teams that took the NEID spectra probably have their own values."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/neid-five-giants-weighed/five-giants.csv", "x": "radius_jupiters", "y": ["jupiters"]}
    mode: "scatter"
    x_label: "Radius (Jupiter = 1)"
    y_label: "Mass (Jupiter = 1)"
    series:
      - label: "NEID weight, TESS radius"
        style: points
        points:
          [[1.219, 0.376], [1.074, 0.422], [1.128, 0.692], [1.056, 1.662], [1.365, 1.102]]
---

## Plain-language summary
TESS lists thousands of possible planets by size. The NEID spectrograph in Arizona has watched many of their stars, and its speeds are public. We went through all of them. Here are the weights of five giant planets.

## Introduction
A small star can be as wide as Jupiter, so a dip in starlight does not prove a planet. The star's own motion does: it gives the weight. Hundreds of TESS candidates have public velocities that nobody has turned into a mass in public.

## Methods
The period and timing came from TESS and were not adjusted. We required a clear swing, a phase that fits when set free, no shuffled set of nights that does as well in more than 1 of 100 tries, and no single night that carries the result. We measured blue light, red light and the line shape ourselves from the public files. Before looking at new planets we weighed 71 known ones: of the 21 with a clear swing, 19 agree with the published value, and the average ratio is 1.00. Then a second AI model got the speeds without star names or our results, wrote its own code and its own rules for a grade, and did it all again.

## Results

| | Mass (Jupiters) | Blind repeat | Swing (m/s) | Period (days) | Radius (Jupiters) | Nights |
|---|---|---|---|---|---|---|
| TOI-6175 b | 0.38 (0.31 to 0.44) | 0.36 (0.26 to 0.47) | 48 ± 7 | 4.188 | 1.22 | 10 |
| TOI-3875 b | 0.42 (0.34 to 0.50) | 0.41 (0.31 to 0.51) | 48 ± 8 | 6.084 | 1.07 | 8 |
| TOI-5195 b | 0.69 (0.59 to 0.78) | 0.69 (0.59 to 0.79) | 87 ± 4 | 3.152 | 1.13 | 8 |
| TOI-5461 b | 1.66 (1.47 to 1.86) | 1.67 (1.39 to 1.94) | 161 ± 12 | 7.460 | 1.06 | 5 |
| TOI-3737 b | 1.10 (0.95 to 1.26) | 1.14 (0.93 to 1.35) | 125 ± 12 | 5.561 | 1.36 | 15 |

TOI-6175 b is puffy: a fifth wider than Jupiter with not much more than a third of its weight, so light that it would float on water.

**Earlier estimates from TRES.** David Latham's public notes gave 151 m/s for TOI-3737 from four spectra; we get 125 ± 12. For TOI-5461 his three posted speeds want 181 ± 28 m/s; we get 161. For TOI-5195 two spectra want 40 ± 36; we get 87.

**Weak spots.** TOI-6175 and TOI-3875: the swing is only four to five times its error by the stricter count, and orbitlight's automatic test had rated both as probable false alarms (97% and 94%) before these speeds. A star that moves in step with the transits, by the amount a giant planet causes, speaks against that. TOI-5195: Gaia sees its position wobble a little too much (RUWE 1.6), which may mean a second companion. TOI-5461: only five nights. TOI-3737: a fast spinner with wide lines, so the shape test is blunt, and the oval orbit is not secure. TOI-3875: a V-shaped transit and a faint neighbour at 2 arcseconds, so the radius is uncertain.

## Discussion
The masses scale with the star masses from the TESS catalog, which carry errors of 10 to 20%. All speeds come from one telescope and its standard software, and no astronomer has reviewed this. AI models working on the same data are not independent confirmation.

**Not claimed.** TOI-3830 (0.59 Jupiters) and TOI-3812 (0.27) also move in step with their transits, but each has one check open: in TOI-3830 the line shape may move along, and in TOI-3812 red light swings more than blue. TOI-5209 and TOI-4077 failed a check. Their speeds are in the linked folder. TOI-5241 b, the heaviest planet of the same search, has its own entry.
