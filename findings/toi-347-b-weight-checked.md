---
id: toi-347-b-weight-checked
name: "TOI-347 b"
short_description: "A third look at the weight of TOI-347 b agrees with two earlier ones: 0.67 Jupiters, in blue and in red light"
claim: "Public HARPS velocities from 7 nights move in phase with the TESS transits of TOI-347.01 with a semi-amplitude of 82.5 ± 2.8 m/s. TOI-347 b therefore has a mass of 0.67 (0.61 to 0.72) Jupiters (212 Earths). This agrees with two earlier public values, 0.65 (orbitlight) and 0.70 (Edward Roske)."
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
  ra_deg: 354.48983
  dec_deg: -36.57163
identifiers:
  - "TOI-347"
  - "TIC 224271611"
  - "2MASS J23375756-3634176"
  - "Gaia DR4 6539116295462434304"
summary_rows:
  - label: mass
    value: "0.67 MJup"
    dim: "0.61 to 0.72"
  - label: mass in Earths
    value: "212"
  - label: swing of the star
    value: "82.5 m/s"
    dim: "±2.8"
  - label: period
    value: "4.04 days"
  - label: radius (TESS team)
    value: "6.9 Earths"
    dim: "uncertain"
  - label: distance from Earth
    value: "1,120 light-years"
reproduce:
  command: "cd giants-weighed && python3 recheck.py"
  files:
    - path: findings/code/toi-347-b-weight-checked/phase.csv
      label: The numbers in the chart
    - path: findings/code/toi-347-b-weight-checked/TOI-347.csv
      label: Every speed, in full light, blue and red
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/ee63ab5e1767472e81f61405cb69b418a8e9092f"
  data_inputs: "Public HARPS spectra from the ESO Science Archive; transit times from the TESS team (ExoFOP)"
credit:
  observed_by: "ESO La Silla (HARPS), programme 0103.C-0874(A); NASA TESS"
  measured_by: "Period and radius: the TESS team. Velocities and mass: Mrigank with AI models"
  found_by: "The transits: TESS, listed as TOI-347.01. The mass: orbitlight and Edward Roske first; this check by Mrigank, with AI assistance (Claude)"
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
  result: "TOI-347.01 is listed as a TESS planet candidate. ExoFOP has a note by the HARPS and CORALIE team (Louise Nielsen) that a paper is in preparation. Orbitlight (October 2026) gives 0.65 Jupiters and Edward Roske (December 2026) 0.70 Jupiters, both before us. The team that took the spectra probably has its own value."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-347-b-weight-checked/phase.csv", "x": "orbit", "y": ["speed"], "line": ["planet"], "err": "error"}
    mode: "scatter"
    x_label: "Part of the orbit, counted from the transit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "HARPS, one point per night"
        style: points
        points:
          [[0.372, -48.04, 6.54], [-0.178, 79.24, 4.92], [0.067, -36.6, 5.22], [0.307, -77.28, 5.4], [0.206, -77.86, 4.74], [0.452, -32, 4.54], [-0.304, 76.01, 4.6]]
      - label: "Orbit at the TESS period"
        style: line
        points:
          [[-0.5, 0], [-0.483, 8.62], [-0.467, 17.16], [-0.45, 25.5], [-0.417, 41.26], [-0.4, 48.5], [-0.383, 55.21], [-0.367, 61.32],
           [-0.35, 66.76], [-0.333, 71.46], [-0.317, 75.38], [-0.3, 78.48], [-0.283, 80.71], [-0.267, 82.06], [-0.25, 82.52], [-0.233, 82.06],
           [-0.217, 80.71], [-0.2, 78.48], [-0.183, 75.38], [-0.167, 71.46], [-0.15, 66.76], [-0.133, 61.32], [-0.117, 55.21], [-0.1, 48.5],
           [-0.083, 41.26], [-0.05, 25.5], [-0.033, 17.16], [-0.017, 8.62], [0.017, -8.62], [0.033, -17.16], [0.05, -25.5], [0.083, -41.26],
           [0.1, -48.5], [0.117, -55.21], [0.133, -61.32], [0.15, -66.76], [0.167, -71.46], [0.183, -75.38], [0.2, -78.48], [0.217, -80.71],
           [0.233, -82.06], [0.25, -82.52], [0.267, -82.06], [0.283, -80.71], [0.3, -78.48], [0.317, -75.38], [0.333, -71.46], [0.35, -66.76],
           [0.367, -61.32], [0.383, -55.21], [0.4, -48.5], [0.417, -41.26], [0.45, -25.5], [0.467, -17.16], [0.483, -8.62], [0.5, 0]]
---

## Plain-language summary
TESS saw something pass in front of this star every 4 days for only an hour. Two people weighed it before us, and a team has a paper in preparation. We measured the public spectra again in our own way and got the same weight, 0.67 Jupiters. This is the weight of a giant planet, and it no longer depends on one method.

## Introduction
A dip of one hour means that the planet probably only grazes the edge of its star. Its size is then hard to know, and the weight is the best clue to what it is. The HARPS telescope in Chile looked at this star from July to September 2019, and its spectra are public. Orbitlight (October 2026) gives 0.65 Jupiters and Edward Roske (December 2026) 0.70 Jupiters, both before us.

## Methods
We compared each public spectrum with the average of all spectra of the star. The shift between them gives the speed. Then we asked one question: does the star move at the times that the transits require? The period and the timing came from TESS and were not adjusted. The fit has a round orbit, extra scatter.

## Results

| | TOI-347 b |
|---|---|
| Period | 4.040003 days |
| Swing of the star | 82.5 ± 2.8 m/s |
| Mass | 0.67 (0.61 to 0.72) Jupiters, or 212 Earths |
| Radius (by the TESS team) | 6.9 Earths |
| Density (water = 1) | uncertain |
| Temperature, no greenhouse effect | 1,390 K |

The weights so far: orbitlight (Hugging Face user phanerozoic, October 2026) 0.65 Jupiters, Edward Roske (December 2026) 0.70 (0.66 to 0.73), this work 0.67 (0.61 to 0.72).

The scatter drops from 63 to 4 m/s once the planet is in the model. None of 300 shuffled sets of nights did as well, and leaving out any one night keeps the swing between 80 and 84 m/s. Blue light gives 83 ± 2 and red light 81 ± 6 m/s. The orbit fitted to six of the nights gives -69.2 m/s for the seventh, which shows -69.6. We had seen that night before, so this is not a blind test.

A mass of this size is far below the 13 Jupiters where brown dwarfs begin. The star's mass was taken as 1.05 ± 0.12 Suns, between the Gaia and TESS catalogs, and that error is included.

**Next transits (middle):** 7 Jan 2027, 23:11 UTC and 12 Jan 2027, 00:09 UTC, within 9 minutes by the TESS timing. The star has magnitude 11.7.

## Discussion
All three weights use the same seven nights, so they check the method, not the star. The radius is uncertain. A star 440 times fainter stands 2.3 arcseconds away, outside the 1 arcsecond fiber of HARPS. ExoFOP also lists 21 speeds from CORALIE that we could not find in public archives.

All speeds come from one telescope, models that work on the same data are not independent confirmation, and no astronomer has reviewed this yet. More nights from a second telescope would settle the remaining doubts. The linked folder has more planets weighed in the same way, and two candidates that failed our checks.
