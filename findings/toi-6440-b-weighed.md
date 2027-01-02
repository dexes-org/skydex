---
id: toi-6440-b-weighed
name: "TOI-6440 b"
short_description: "A transit candidate that only brushes the edge of its star turns out to be a giant planet with the weight of Jupiter"
claim: "Public HARPS velocities from 19 nights move in phase with the TESS transits of TOI-6440.01 with a semi-amplitude of 110 ± 15 m/s. TOI-6440 b therefore has a mass of 0.99 (0.84 to 1.16) Jupiters (314 Earths). We found no earlier published mass."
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
  ra_deg: 121.01796
  dec_deg: -17.45922
identifiers:
  - "TOI-6440"
  - "TIC 348297468"
  - "2MASS J08040431-1727332"
  - "Gaia DR4 5715035255325223936"
summary_rows:
  - label: mass
    value: "0.99 MJup"
    dim: "0.84 to 1.16"
  - label: mass in Earths
    value: "314"
  - label: swing of the star
    value: "110 m/s"
    dim: "±15"
  - label: period
    value: "3.82 days"
  - label: radius (TESS team)
    value: "10.8 Earths"
    dim: "uncertain"
  - label: distance from Earth
    value: "1,780 light-years"
reproduce:
  command: "cd giants-weighed && python3 recheck.py"
  files:
    - path: findings/code/toi-6440-b-weighed/phase.csv
      label: The numbers in the chart
    - path: findings/code/toi-6440-b-weighed/TOI-6440.csv
      label: Every speed, in full light, blue and red
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/ee63ab5e1767472e81f61405cb69b418a8e9092f"
  data_inputs: "Public HARPS spectra from the ESO Science Archive; transit times from the TESS team (ExoFOP)"
credit:
  observed_by: "ESO La Silla (HARPS), programme 112.25YE.001; NASA TESS"
  measured_by: "Period and radius: the TESS team. Velocities and mass: Mrigank with AI models"
  found_by: "The transits: TESS, listed as TOI-6440.01. The mass: Mrigank, with AI assistance (Claude, GPT and Gemini models)"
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
  result: "TOI-6440.01 is listed as a TESS planet candidate. ExoFOP has the TRES note of 2024 with a swing of about 103 m/s, and no mass. We found no paper or post with a mass. The team that took the spectra probably has its own value."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-6440-b-weighed/phase.csv", "x": "orbit", "y": ["speed"], "line": ["planet"], "err": "error"}
    mode: "scatter"
    x_label: "Part of the orbit, counted from the transit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "HARPS, one point per night"
        style: points
        points:
          [[-0.43, -67.7, 41], [0.097, -76.5, 40.7], [-0.387, 90.1, 41.5], [0.155, -48.4, 40.9], [-0.256, 161.7, 40.8], [0.267, -102.4, 40.9], [-0.261, 125.1, 41.4], [-0.016, 22.3, 41.3],
           [0.237, -82.8, 40.5], [-0.211, 136.2, 41.3], [0.045, 7.8, 41], [0.302, -159.8, 63.1], [-0.444, -10.8, 41.6], [-0.319, 114.2, 41.4], [0.007, -12.3, 43.5], [0.265, -56.9, 40.9],
           [0.046, -95, 41.9], [0.307, -136.3, 41.3], [-0.431, 38.2, 40.8]]
      - label: "Orbit at the TESS period"
        style: line
        points:
          [[-0.5, 0], [-0.483, 11.5], [-0.467, 22.8], [-0.45, 33.9], [-0.417, 54.9], [-0.4, 64.5], [-0.383, 73.4], [-0.367, 81.5],
           [-0.35, 88.8], [-0.333, 95], [-0.317, 100.2], [-0.3, 104.4], [-0.283, 107.3], [-0.267, 109.1], [-0.25, 109.7], [-0.233, 109.1],
           [-0.217, 107.3], [-0.2, 104.4], [-0.183, 100.2], [-0.167, 95], [-0.15, 88.8], [-0.133, 81.5], [-0.117, 73.4], [-0.1, 64.5],
           [-0.083, 54.9], [-0.05, 33.9], [-0.033, 22.8], [-0.017, 11.5], [0.017, -11.5], [0.033, -22.8], [0.05, -33.9], [0.083, -54.9],
           [0.1, -64.5], [0.117, -73.4], [0.133, -81.5], [0.15, -88.8], [0.167, -95], [0.183, -100.2], [0.2, -104.4], [0.217, -107.3],
           [0.233, -109.1], [0.25, -109.7], [0.267, -109.1], [0.283, -107.3], [0.3, -104.4], [0.317, -100.2], [0.333, -95], [0.35, -88.8],
           [0.367, -81.5], [0.383, -73.4], [0.4, -64.5], [0.417, -54.9], [0.45, -33.9], [0.467, -22.8], [0.483, -11.5], [0.5, 0]]
---

## Plain-language summary
TESS saw a short, shallow dip at this star every 3.8 days. Dips like that are often caused by pairs of stars that only graze each other. The speeds of this star show that the object weighs as much as Jupiter, so it is a planet.

## Introduction
Grazing dips hide the size of an object, so its weight is the only way to know what it is. The HARPS telescope in Chile looked at this star from January to March 2024, and its spectra are public. We found no published result from them.

## Methods
We compared each public spectrum with the average of all spectra of the star. The shift between them gives the speed. Then we asked one question: does the star move at the times that the transits require? The period and the timing came from TESS and were not adjusted. The fit has a round orbit, extra scatter, and a slow drift.

## Results

| | TOI-6440 b |
|---|---|
| Period | 3.819005 days |
| Swing of the star | 110 ± 15 m/s |
| Mass | 0.99 (0.84 to 1.16) Jupiters, or 314 Earths |
| Radius (by the TESS team) | 10.8 Earths |
| Density (water = 1) | uncertain |
| Temperature, no greenhouse effect | 1,710 K |

The scatter drops from 80 to 39 m/s once the planet is in the model. None of 300 shuffled sets of nights did as well, and leaving out any one night keeps the swing between 103 and 116 m/s. Blue light gives 108 ± 15 and red light 111 ± 14 m/s. Update: seven public nights were overlooked in the first version. We wrote a pass rule, fitted the planet to the 12 old nights and predicted the new ones: the test passed. Six of the seven agree within the expected scatter; one, 27 January 2024, is off by 137 m/s. David Latham noted on ExoFOP in 2024 that 17 spectra from the TRES spectrograph fit a swing of 103 m/s, with a scatter of 96 m/s. Our value agrees.

A mass of this size is far below the 13 Jupiters where brown dwarfs begin. The star's mass was taken as 1.28 ± 0.15 Suns, between the Gaia and TESS catalogs, and that error is included.

**Next transits (middle):** 8 Jan 2027, 19:22 UTC and 12 Jan 2027, 15:01 UTC, within 3 minutes by the TESS timing. The star has magnitude 11.9.

## Discussion
A scatter of about 40 m/s remains that this planet does not explain: the star, or something else. The radius comes from a dip that probably only grazes the star; the depth alone would give about 8 Earths. GPT-6.3 Astra was not told our numbers, got 115 ± 18 m/s and rated the result strong.

All speeds come from one telescope, models that work on the same data are not independent confirmation, and no astronomer has reviewed this yet. More nights from a second telescope would settle the remaining doubts. The linked folder has more planets weighed in the same way, and two candidates that failed our checks.
