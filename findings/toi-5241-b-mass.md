---
id: toi-5241-b-mass
name: "TOI-5241 b"
short_description: "A planet hardly larger than Jupiter but six times as heavy, on a 4.8-day oval orbit, weighed with two telescopes"
claim: "Public NEID velocities from 8 nights in 2024 move in phase with the 4.84-day transits of TOI-5241.01 with a semi-amplitude of 743 ± 8 m/s and an eccentricity of about 0.20. TOI-5241 b therefore has a mass of 5.9 (5.4 to 6.4) Jupiters. The change between two older TRES velocities that David Latham noted on ExoFOP (1,071 m/s) matches the NEID orbit (1,050 m/s). We found no published mass."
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
  ra_deg: 295.48375
  dec_deg: 23.12739
identifiers:
  - "TOI-5241"
  - "TIC 305948428"
  - "Gaia DR4 2019987445050159744"
summary_rows:
  - label: mass
    value: "5.9 MJup"
    dim: "5.4 to 6.4"
  - label: swing of the star
    value: "743 m/s"
    dim: "±8"
  - label: period
    value: "4.84 days"
  - label: shape of the orbit
    value: "0.20"
    dim: "0 is round"
  - label: radius (TESS team)
    value: "1.08 RJup"
  - label: distance from Earth
    value: "1,400 light-years"
reproduce:
  command: "cd neid-giants && python3 recheck.py"
  files:
    - path: findings/code/toi-5241-b-mass/toi-5241.csv
      label: The numbers in the chart
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/dfaf93231530ca2ecf484f1f6cb0dc4a1744839c"
  data_inputs: "NEID Archive (NExScI), level 2 velocities and correlation functions; transit times from the TESS team (ExoFOP); TRES velocities from ExoFOP notes"
credit:
  observed_by: "WIYN telescope at Kitt Peak (NEID, program 2024A-380929, team of Thomas Beatty); TRES (David Latham and team); NASA TESS"
  measured_by: "Period and radius: the TESS team. Orbit and mass: Mrigank with AI models"
  found_by: "The transits: TESS, listed as TOI-5241.01. The first hint of the mass (about five Jupiters from two TRES spectra): David Latham, on ExoFOP. The orbit and mass from NEID: Mrigank, with AI assistance (Claude, GPT-6.3 Astra)"
data:
  survey: "NEID, TRES, TESS"
  release: "NEID Archive; ExoFOP"
  usage_rules: "Public data. NEID: cite the NEID Archive at NExScI and the program. TESS: credit NASA and ExoFOP."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive, exoplanet.eu and ExoFOP"
    - "arXiv"
    - "GitHub, Skydex, Sciscape, Hugging Face (orbitlight)"
  result: "TOI-5241.01 is a TESS candidate. Orbitlight validated it statistically, without a mass. David Latham's ExoFOP note estimates about five Jupiters from two spectra. The team that took the NEID spectra probably has its own value."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-5241-b-mass/toi-5241.csv", "x": "orbit", "y": ["speed"], "line": ["planet"], "err": "error"}
    mode: "scatter"
    x_label: "Part of the orbit, counted from the transit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "NEID, one point per night"
        style: points
        points:
          [[-0.269, 639.6, 15.8], [0.168, -815.8, 16.3], [0.183, -831.3, 15.6], [-0.156, 599.7, 15.1], [0.279, -607.2, 14.9], [-0.313, 604.3, 15.4], [0.48, 103.4, 15.5], [-0.154, 606.5, 14.7]]
      - label: "Oval orbit at the TESS period"
        style: line
        points:
          [[-0.5, 136.8], [-0.467, 236.5], [-0.45, 283.8], [-0.417, 372.6], [-0.4, 413.9], [-0.367, 489.6], [-0.35, 523.6], [-0.317, 582.9],
           [-0.3, 607.6], [-0.283, 628.7], [-0.267, 645.7], [-0.25, 658.2], [-0.233, 665.7], [-0.217, 667.7], [-0.2, 663.6], [-0.183, 652.7],
           [-0.167, 634.4], [-0.15, 607.8], [-0.133, 572.2], [-0.117, 526.9], [-0.1, 471.3], [-0.083, 405], [-0.067, 327.8], [-0.05, 240],
           [-0.033, 142.4], [0, -75], [0.017, -189.6], [0.033, -303.6], [0.05, -413.2], [0.067, -514.4], [0.083, -603.8], [0.1, -679],
           [0.117, -738.1], [0.133, -780.6], [0.15, -806.7], [0.167, -817.3], [0.183, -814.1], [0.2, -798.7], [0.217, -772.9], [0.233, -738.5],
           [0.25, -697.2], [0.267, -650.4], [0.3, -545.2], [0.317, -488.8], [0.333, -431], [0.367, -313.1], [0.383, -254.1], [0.417, -137.4],
           [0.433, -80.2], [0.467, 31], [0.483, 84.6], [0.5, 136.8]]
---

## Plain-language summary
TESS saw something the size of Jupiter cross this star every 4.8 days. Public speeds of the star show that it weighs almost six Jupiters. It circles on an oval orbit, which is unusual so close to a star.

## Introduction
A size alone cannot tell a light planet from a heavy one. Close to a star, tides make orbits round over time, so an oval orbit at 4.8 days says something about how the planet got there or how stiff it is. Heavy planets resist this rounding longer.

## Methods
We took the eight public NEID nights and asked whether the star moves at the times that the transits require; the period and the timing came from TESS and were not adjusted. We measured the blue and the red half of each spectrum separately, and the shape of the lines. The same code was first tested on 71 planets with published masses: of the 21 with a clear swing, 19 agree.

## Results

| | TOI-5241 b |
|---|---|
| Period | 4.83984 days |
| Swing of the star | 743 ± 8 m/s |
| Eccentricity | about 0.20 |
| Mass | 5.9 (5.4 to 6.4) Jupiters |
| Radius (by the TESS team) | 1.08 Jupiters |
| Density (water = 1) | about 6 |

The scatter drops from 709 to 14 m/s once the planet is in the model. An oval orbit is needed: a round one leaves 122 m/s. Leaving out any one night keeps the swing between 737 and 746 m/s. Blue light gives 736 ± 9 and red light 749 ± 7 m/s, and the shape of the lines does not move (-5 ± 7 m/s).

**A second telescope agrees.** Two TRES spectra, noted on ExoFOP, differ by 1,071 m/s. The NEID orbit predicts 1,050 for the same two moments. Latham had read about five Jupiters from them in 2022, before us.

**A blind repeat agrees.** A second AI model got the speeds without the star's name or our result and wrote its own code: 744 ± 8 m/s, an eccentricity of 0.196 ± 0.009, and 5.96 (5.4 to 6.5) Jupiters. It gave the signal its best grade.

## Discussion
Most of the error comes from the star's mass, 0.97 ± 0.13 Suns in the TESS catalog. Eight nights fix the swing well and the exact shape of the orbit less well. No astronomer has reviewed this. A measurement of the secondary eclipse, or a few more speeds, would pin down the oval shape.
