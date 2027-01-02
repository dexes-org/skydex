---
id: toi-4262-b-weighed
name: "TOI-4262 b"
short_description: "Eight public HARPS nights put this giant planet at 0.78 Jupiters, twice the weight in an earlier list (0.35)"
claim: "Public HARPS velocities from 8 nights move in phase with the TESS transits of TOI-4262.01 with a semi-amplitude of 76 ± 11 m/s. TOI-4262 b therefore has a mass of 0.78 (0.65 to 0.92) Jupiters (247 Earths). The public dataset orbitlight gave 0.35 Jupiters earlier."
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
  ra_deg: 126.33542
  dec_deg: -47.04304
identifiers:
  - "TOI-4262"
  - "TIC 53365065"
  - "2MASS J08252053-4702352"
  - "Gaia DR4 5516495474321863296"
summary_rows:
  - label: mass
    value: "0.78 MJup"
    dim: "0.65 to 0.92"
  - label: mass in Earths
    value: "247"
  - label: swing of the star
    value: "76 m/s"
    dim: "±11"
  - label: period
    value: "6.00 days"
  - label: radius (TESS team)
    value: "11.4 Earths"
    dim: "±0.5"
  - label: distance from Earth
    value: "1,100 light-years"
reproduce:
  command: "cd giants-weighed && python3 recheck.py"
  files:
    - path: findings/code/toi-4262-b-weighed/phase.csv
      label: The numbers in the chart
    - path: findings/code/toi-4262-b-weighed/TOI-4262.csv
      label: Every speed, in full light, blue and red
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/ee63ab5e1767472e81f61405cb69b418a8e9092f"
  data_inputs: "Public HARPS spectra from the ESO Science Archive; transit times from the TESS team (ExoFOP)"
credit:
  observed_by: "ESO La Silla (HARPS), programme 110.2460.001; NASA TESS"
  measured_by: "Period and radius: the TESS team. Velocities and mass: Mrigank with AI models"
  found_by: "The transits: TESS, listed as TOI-4262.01. The mass: orbitlight first; this value by Mrigank, with AI assistance (Claude, GPT and Gemini models)"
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
  result: "TOI-4262.01 is listed as a TESS planet candidate. ExoFOP has no mass and no velocity study. The public dataset orbitlight lists 32 m/s and 0.35 Jupiters (October and November 2026), before us. The team that took the spectra probably has its own value."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-4262-b-weighed/phase.csv", "x": "orbit", "y": ["speed"], "line": ["planet"], "err": "error"}
    mode: "scatter"
    x_label: "Part of the orbit, counted from the transit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "HARPS, one point per night"
        style: points
        points:
          [[-0.052, 35.59, 15.38], [0.456, 4.76, 15.65], [0.122, -46.2, 15.42], [0.282, -78.12, 15.62], [0.454, -56.95, 16.19], [-0.384, 57.33, 15.41], [-0.051, 19.45, 15.45], [-0.218, 65.41, 15.38]]
      - label: "Orbit at the TESS period"
        style: line
        points:
          [[-0.5, 0], [-0.483, 7.92], [-0.467, 15.74], [-0.45, 23.4], [-0.417, 37.86], [-0.4, 44.51], [-0.383, 50.67], [-0.367, 56.27],
           [-0.35, 61.26], [-0.333, 65.58], [-0.317, 69.17], [-0.3, 72.02], [-0.283, 74.07], [-0.267, 75.31], [-0.25, 75.72], [-0.233, 75.31],
           [-0.217, 74.07], [-0.2, 72.02], [-0.183, 69.17], [-0.167, 65.58], [-0.15, 61.26], [-0.133, 56.27], [-0.117, 50.67], [-0.1, 44.51],
           [-0.083, 37.86], [-0.05, 23.4], [-0.033, 15.74], [-0.017, 7.92], [0.017, -7.92], [0.033, -15.74], [0.05, -23.4], [0.083, -37.86],
           [0.1, -44.51], [0.117, -50.67], [0.133, -56.27], [0.15, -61.26], [0.167, -65.58], [0.183, -69.17], [0.2, -72.02], [0.217, -74.07],
           [0.233, -75.31], [0.25, -75.72], [0.267, -75.31], [0.283, -74.07], [0.3, -72.02], [0.317, -69.17], [0.333, -65.58], [0.35, -61.26],
           [0.367, -56.27], [0.383, -50.67], [0.4, -44.51], [0.417, -37.86], [0.45, -23.4], [0.467, -15.74], [0.483, -7.92], [0.5, 0]]
---

## Plain-language summary
TESS saw a planet as wide as Jupiter pass in front of this star every 6 days. Eight nights of public speeds give it a weight of about 0.78 Jupiters. An earlier public list, orbitlight, has 0.35 Jupiters from the same nights. We think that the higher value is right, and we explain why.

## Introduction
The star is fairly bright and the planet is an ordinary hot giant, useful for comparing with the swollen ones. The HARPS telescope in Chile looked at this star from December 2022 to February 2023, and its spectra are public. The public dataset orbitlight lists 32 m/s and 0.35 Jupiters (October and November 2026), before us.

## Methods
We compared each public spectrum with the average of all spectra of the star. The shift between them gives the speed. Then we asked one question: does the star move at the times that the transits require? The period and the timing came from TESS and were not adjusted. The fit has a round orbit, extra scatter.

## Results

| | TOI-4262 b |
|---|---|
| Period | 5.997789 days |
| Swing of the star | 76 ± 11 m/s |
| Mass | 0.78 (0.65 to 0.92) Jupiters, or 247 Earths |
| Radius (by the TESS team) | 11.4 Earths |
| Density (water = 1) | 0.9 |
| Temperature, no greenhouse effect | 1,370 K |

**Correction:** the first version of this post said that we found no earlier mass. That was wrong. The dataset orbitlight (Hugging Face user phanerozoic, October and November 2026) lists 32 m/s and 0.35 Jupiters. It was first.

The scatter drops from 51 to 15 m/s once the planet is in the model. One of 300 shuffled sets of nights did as well. Leaving out any one night keeps the swing between 72 and 80 m/s. Blue light gives 77 ± 9 and red light 73 ± 7 m/s. Gemini 4 Neon used a different method, a list of 1,061 lines, on six of the nights and got 78 ± 10 m/s. Orbitlight also lists only 4 m/s for TOI-6440, where the TRES spectrograph and we both find more than 100 m/s, so its method probably makes some swings too small.

Two nights were overlooked in our first version. They are higher than the orbit from the other six predicted, by 17 and 32 m/s, which is neither a pass nor a fail by the rule that we wrote before.

A mass of this size is far below the 13 Jupiters where brown dwarfs begin. The star's mass was taken as 1.25 ± 0.17 Suns, between the Gaia and TESS catalogs, and that error is included.

**Next transits (middle):** 6 Jan 2027, 00:04 UTC and 12 Jan 2027, 00:00 UTC, within 4 minutes by the TESS timing. The star has magnitude 11.7.

## Discussion
There are only eight nights, and the shape of the orbit is unknown. Gemini 4 Neon prefers an error of ± 13 m/s. Two AI models rated the result supported, not strong. Both had our answer.

All speeds come from one telescope, models that work on the same data are not independent confirmation, and no astronomer has reviewed this yet. More nights from a second telescope would settle the remaining doubts. The linked folder has more planets weighed in the same way, and two candidates that failed our checks.
