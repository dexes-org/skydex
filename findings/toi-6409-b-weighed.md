---
id: toi-6409-b-weighed
name: "TOI-6409 b"
short_description: "A swollen giant planet with a 37-hour year, 1.7 times as wide as Jupiter, now weighed: 1.35 Jupiters"
claim: "Public HARPS velocities from 15 nights move in phase with the TESS transits of TOI-6409.01 with a semi-amplitude of 206 ± 7 m/s. TOI-6409 b therefore has a mass of 1.35 (1.24 to 1.46) Jupiters (428 Earths). We found no earlier published mass."
claim_type: measurement
kind: exoplanet
uat:
  - Exoplanets
  - Radial velocity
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
  ra_deg: 106.45012
  dec_deg: -35.25614
identifiers:
  - "TOI-6409"
  - "TIC 97279971"
  - "2MASS J07054803-3515221"
  - "Gaia DR4 5578530470116727936"
summary_rows:
  - label: mass
    value: "1.35 MJup"
    dim: "1.24 to 1.46"
  - label: mass in Earths
    value: "428"
  - label: swing of the star
    value: "206 m/s"
    dim: "±7"
  - label: period
    value: "1.53 days (37 hours)"
  - label: radius (TESS team)
    value: "19.2 Earths"
    dim: "±0.9"
  - label: distance from Earth
    value: "2,400 light-years"
reproduce:
  command: "cd giants-weighed && python3 recheck.py"
  files:
    - path: findings/code/toi-6409-b-weighed/phase.csv
      label: The numbers in the chart
    - path: findings/code/toi-6409-b-weighed/TOI-6409.csv
      label: Every speed, in full light, blue and red
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/ee63ab5e1767472e81f61405cb69b418a8e9092f"
  data_inputs: "Public HARPS spectra from the ESO Science Archive; transit times from the TESS team (ExoFOP)"
credit:
  observed_by: "ESO La Silla (HARPS), programme 114.27NN.001; NASA TESS"
  measured_by: "Period and radius: the TESS team. Velocities and mass: Mrigank with AI models"
  found_by: "The transits: TESS, listed as TOI-6409.01. The mass: Mrigank, with AI assistance (Claude, GPT and Gemini models)"
data:
  survey: "HARPS, TESS"
  release: "Public data from the ESO archive and ExoFOP"
  usage_rules: "Public data. ESO: cite the HARPS programme. TESS: credit NASA and ExoFOP."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive and ExoFOP"
    - "arXiv and DataCite"
    - "GitHub, Skydex, Sciscape, Hugging Face (orbitlight)"
  result: "TOI-6409.01 is listed as a TESS planet candidate. ExoFOP has no mass and no finished velocity study. We found no paper or post with a mass. The team that took the spectra probably has its own value."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-6409-b-weighed/phase.csv", "x": "orbit", "y": ["speed"], "line": ["planet"], "err": "error"}
    mode: "scatter"
    x_label: "Part of the orbit, counted from the transit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "HARPS, one point per night"
        style: points
        points:
          [[0.458, -53.4, 16.3], [0.074, -97, 28.5], [0.468, -39, 17.2], [-0.274, 208.8, 17.4], [-0.095, 103.3, 17.6], [-0.328, 220.5, 17.1], [0.324, -187.8, 16.4], [0.424, -96.8, 16.9],
           [-0.273, 193.7, 17.2], [0.375, -158.5, 18], [-0.172, 139, 17.9], [-0.215, 201.9, 17.4], [0.416, -98.5, 17.2], [0.182, -175.5, 17.3], [-0.174, 198.2, 16.6]]
      - label: "Orbit at the TESS period"
        style: line
        points:
          [[-0.5, 0], [-0.483, 21.6], [-0.467, 42.9], [-0.45, 63.8], [-0.417, 103.2], [-0.4, 121.3], [-0.383, 138], [-0.367, 153.3],
           [-0.35, 166.9], [-0.333, 178.7], [-0.317, 188.5], [-0.3, 196.2], [-0.283, 201.8], [-0.267, 205.2], [-0.25, 206.3], [-0.233, 205.2],
           [-0.217, 201.8], [-0.2, 196.2], [-0.183, 188.5], [-0.167, 178.7], [-0.15, 166.9], [-0.133, 153.3], [-0.117, 138], [-0.1, 121.3],
           [-0.083, 103.2], [-0.05, 63.8], [-0.033, 42.9], [-0.017, 21.6], [0.017, -21.6], [0.033, -42.9], [0.05, -63.8], [0.083, -103.2],
           [0.1, -121.3], [0.117, -138], [0.133, -153.3], [0.15, -166.9], [0.167, -178.7], [0.183, -188.5], [0.2, -196.2], [0.217, -201.8],
           [0.233, -205.2], [0.25, -206.3], [0.267, -205.2], [0.283, -201.8], [0.3, -196.2], [0.317, -188.5], [0.333, -178.7], [0.35, -166.9],
           [0.367, -153.3], [0.383, -138], [0.4, -121.3], [0.417, -103.2], [0.45, -63.8], [0.467, -42.9], [0.483, -21.6], [0.5, 0]]
---

## Plain-language summary
TESS saw something wide pass in front of this star every 37 hours. A planet 1.7 times as wide as Jupiter can do that, and so can a small star. The speeds of the star tell them apart: it is a planet, a third heavier than Jupiter but so swollen that it would float on water.

## Introduction
Of 1,559 transiting planets with a measured mass in the NASA archive, 29 are wider than this one. Why some hot giants swell this much is an open question, and every weighed example helps. The HARPS telescope in Chile looked at this star from December 2024 to March 2025, and its spectra are public. We found no published result from them.

## Methods
We compared each public spectrum with the average of all spectra of the star. The shift between them gives the speed. Then we asked one question: does the star move at the times that the transits require? The period and the timing came from TESS and were not adjusted. The fit has a round orbit, extra scatter, and a slow drift.

## Results

| | TOI-6409 b |
|---|---|
| Period | 1.530428 days |
| Swing of the star | 206 ± 7 m/s |
| Mass | 1.35 (1.24 to 1.46) Jupiters, or 428 Earths |
| Radius (by the TESS team) | 19.2 Earths |
| Density (water = 1) | 0.33 |
| Temperature, no greenhouse effect | 2,450 K |

The swing is the largest and cleanest of the four planets that we weighed in this batch. The scatter drops from 155 to 15 m/s once the planet is in the model. None of 300 shuffled sets of nights did as well, and leaving out any one night keeps the swing between 202 and 211 m/s. Blue light gives 208 ± 6 and red light 203 ± 8 m/s. Update: one public night was overlooked in the first version. The orbit from the other 14 nights predicted 180 m/s for it, and it shows 191.

A mass of this size is far below the 13 Jupiters where brown dwarfs begin. The star's mass was taken as 1.24 ± 0.14 Suns, between the Gaia and TESS catalogs, and that error is included.

**Next transits (middle):** 5 Jan 2027, 03:41 UTC and 6 Jan 2027, 16:25 UTC, within 2 minutes by the TESS timing. The star has magnitude 12.8.

## Discussion
The scatter of 15 m/s that remains is larger than the errors of the speeds. The fits of two AI models had our answer. Gemini 4 Neon remeasured the spectra in its own way and got 204 ± 9 m/s; both models rated the result strong.

All speeds come from one telescope, models that work on the same data are not independent confirmation, and no astronomer has reviewed this yet. More nights from a second telescope would settle the remaining doubts. The linked folder has more planets weighed in the same way, and two candidates that failed our checks.
