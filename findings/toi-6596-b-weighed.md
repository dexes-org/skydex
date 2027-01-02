---
id: toi-6596-b-weighed
name: "TOI-6596 b"
short_description: "A light giant planet on a calm 26-day orbit around a fairly bright star, now weighed: 0.39 Jupiters"
claim: "Public HARPS velocities from 22 nights move in phase with the TESS transits of TOI-6596.01 with a semi-amplitude of 25.4 ± 3.6 m/s. TOI-6596 b therefore has a mass of 0.39 (0.33 to 0.45) Jupiters (123 Earths). We found no earlier published mass."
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
  ra_deg: 166.72846
  dec_deg: -54.73888
identifiers:
  - "TOI-6596"
  - "TIC 306249066"
  - "2MASS J11065484-5444197"
  - "Gaia DR4 5347191819205627648"
summary_rows:
  - label: mass
    value: "0.39 MJup"
    dim: "0.33 to 0.45"
  - label: mass in Earths
    value: "123"
  - label: swing of the star
    value: "25.4 m/s"
    dim: "±3.6"
  - label: period
    value: "26.16 days"
  - label: radius (TESS team)
    value: "10.1 Earths"
    dim: "±0.5"
  - label: distance from Earth
    value: "720 light-years"
reproduce:
  command: "cd giants-weighed && python3 recheck.py"
  files:
    - path: findings/code/toi-6596-b-weighed/phase.csv
      label: The numbers in the chart
    - path: findings/code/toi-6596-b-weighed/TOI-6596.csv
      label: Every speed, in full light, blue and red
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/ee63ab5e1767472e81f61405cb69b418a8e9092f"
  data_inputs: "Public HARPS spectra from the ESO Science Archive; transit times from the TESS team (ExoFOP)"
credit:
  observed_by: "ESO La Silla (HARPS), programme 112.261U (parts 001, 002 and 004); NASA TESS"
  measured_by: "Period and radius: the TESS team. Velocities and mass: Mrigank with AI models"
  found_by: "The transits: TESS, listed as TOI-6596.01. The mass: Mrigank, with AI assistance (Claude, GPT and Gemini models)"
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
  result: "TOI-6596.01 is listed as a TESS planet candidate. ExoFOP has no mass and no velocity study. We found no paper or post with a mass. The team that took the spectra probably has its own value."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-6596-b-weighed/phase.csv", "x": "orbit", "y": ["speed"], "line": ["planet"], "err": "error"}
    mode: "scatter"
    x_label: "Part of the orbit, counted from the transit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "HARPS, one point per night"
        style: points
        points:
          [[0.108, -4.86, 8.49], [0.401, -9.19, 8.16], [-0.49, -9.36, 9.04], [0.471, -11.4, 12.14], [-0.456, 8.03, 9.23], [0.462, -11.38, 8.39], [-0.422, 19.98, 15.27], [-0.31, 25.82, 11.16],
           [-0.356, 7.52, 9.19], [-0.242, 36.8, 10.98], [-0.089, 16.4, 14.31], [-0.012, -1.92, 10.39], [0.424, -8.48, 8.7], [-0.266, 33.29, 8.52], [0.271, -20.31, 8.85], [0.302, -19.64, 7.96],
           [0.345, -42.02, 8.05], [0.456, -22.28, 10.23], [0.071, -10.82, 8.13], [0.11, -10.56, 8.17], [0.146, -13.16, 8.93], [0.29, -21.85, 8]]
      - label: "Orbit at the TESS period"
        style: line
        points:
          [[-0.5, 0], [-0.483, 2.65], [-0.467, 5.28], [-0.45, 7.84], [-0.417, 12.69], [-0.4, 14.91], [-0.383, 16.98], [-0.367, 18.86],
           [-0.35, 20.53], [-0.333, 21.97], [-0.317, 23.18], [-0.3, 24.13], [-0.283, 24.82], [-0.267, 25.23], [-0.25, 25.37], [-0.233, 25.23],
           [-0.217, 24.82], [-0.2, 24.13], [-0.183, 23.18], [-0.167, 21.97], [-0.15, 20.53], [-0.133, 18.86], [-0.117, 16.98], [-0.1, 14.91],
           [-0.083, 12.69], [-0.05, 7.84], [-0.033, 5.28], [-0.017, 2.65], [0.017, -2.65], [0.033, -5.28], [0.05, -7.84], [0.083, -12.69],
           [0.1, -14.91], [0.117, -16.98], [0.133, -18.86], [0.15, -20.53], [0.167, -21.97], [0.183, -23.18], [0.2, -24.13], [0.217, -24.82],
           [0.233, -25.23], [0.25, -25.37], [0.267, -25.23], [0.283, -24.82], [0.3, -24.13], [0.317, -23.18], [0.333, -21.97], [0.35, -20.53],
           [0.367, -18.86], [0.383, -16.98], [0.4, -14.91], [0.417, -12.69], [0.45, -7.84], [0.467, -5.28], [0.483, -2.65], [0.5, 0]]
---

## Plain-language summary
TESS saw a planet almost as wide as Jupiter pass in front of this star every 26 days. We found no published weight. The speeds of the star say 0.39 Jupiters, or 123 Earths. That makes it a light giant, a little heavier than Saturn, and much cooler than the giants that hug their stars.

## Introduction
Most weighed giants have orbits of a few days and are roasted by their stars. The NASA archive has about a hundred weighed transiting giants with orbits above 20 days, and 37 of them have a star brighter than magnitude 11.3. A bright star makes the air of a planet easier to study. The HARPS telescope in Chile looked at this star from March 2024 to June 2025, and its spectra are public. We found no published result from them.

## Methods
We compared each public spectrum with the average of all spectra of the star. The shift between them gives the speed. Then we asked one question: does the star move at the times that the transits require? The period and the timing came from TESS and were not adjusted. The fit has a round orbit, extra scatter, and a slow drift.

## Results

| | TOI-6596 b |
|---|---|
| Period | 26.16221 days |
| Swing of the star | 25.4 ± 3.6 m/s |
| Mass | 0.39 (0.33 to 0.45) Jupiters, or 123 Earths |
| Radius (by the TESS team) | 10.1 Earths |
| Density (water = 1) | 0.65 |
| Temperature, no greenhouse effect | 750 K |

The scatter drops from 15 to 7 m/s once the planet is in the model. None of 300 shuffled sets of nights did as well, and leaving out any one night keeps the swing between 22 and 27 m/s. Blue light gives 25 ± 4 and red light 27 ± 5 m/s. Update: one public night was overlooked in the first version and is now included. It agrees with the orbit (-9 m/s seen, -15 predicted), but one night decides little.

A mass of this size is far below the 13 Jupiters where brown dwarfs begin. The star's mass was taken as 1.08 ± 0.11 Suns, between the Gaia and TESS catalogs, and that error is included.

**Next transits (middle):** 13 Jan 2027, 23:50 UTC and 9 Feb 2027, 03:44 UTC, within 4 minutes by the TESS timing. The star has magnitude 11.0.

## Discussion
The depth of the lines of the star follows the speeds (correlation 0.50), which can be a sign of activity. Both follow the quality of the night, and with the 14 best nights alone the swing is still 21.5 ± 4.3 m/s. GPT-6.3 Astra did this check. It was not told our numbers, got 24.0 ± 3.0 m/s and rated the result strong.

All speeds come from one telescope, models that work on the same data are not independent confirmation, and no astronomer has reviewed this yet. More nights from a second telescope would settle the remaining doubts. The linked folder has more planets weighed in the same way, and two candidates that failed our checks.
