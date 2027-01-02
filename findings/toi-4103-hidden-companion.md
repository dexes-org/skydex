---
id: toi-4103-hidden-companion
name: "TOI-4103"
short_description: "A hidden 13-Jupiter companion of a giant planet on an oval orbit, shown by Gaia, star speeds and shifted transits"
claim: "TOI-4103 (TESS candidate, 12.274 days) has a giant planet of 2.44 ± 0.13 Jupiters on an oval orbit (0.425 ± 0.009), and public NEID velocities and TESS transit times both confirm the outer orbit that Gaia DR4 lists as an unconfirmed candidate (Gaia-ASOI-00720). Together they give an outer companion of 12.8 (12.0 to 13.7) Jupiters, a period of 1,295 ± 10 days, an eccentricity of 0.50 ± 0.03, and a true tilt between the two orbits of 21 degrees (13 to 31; 95%: 8 to 44). The timing of the 2019 and 2020 transits was predicted from Gaia and the velocities before it was measured, and passed. 33 transit times measured by an outside survey follow the same orbit (chi-square 30, against 56 for a regular clock)."
claim_type: measurement
kind: exoplanet
hunt: hot-jupiter-outer-giant-companions
uat:
  - Exoplanets
  - Exoplanet systems
  - Exoplanet dynamics
  - Radial velocity
  - Transit timing variation method
  - Astrometric exoplanet detection
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 289.751203
  dec_deg: 82.875584
identifiers:
  - "TOI-4103"
  - "TIC 235902467"
  - "TYC 4648-3172-1"
  - "2MASS J19190016+8252307"
  - "Gaia DR4 2301721322374723072"
summary_rows:
  - label: outer companion, mass
    value: "12.8 MJup"
    dim: "12.0 to 13.7"
  - label: outer orbit
    value: "1,295 days"
    dim: "±10, oval 0.50"
  - label: inner planet, mass
    value: "2.44 MJup"
    dim: "±0.13"
  - label: inner orbit
    value: "12.274 days"
    dim: "oval 0.425"
  - label: true tilt between the orbits
    value: "21°"
    dim: "13 to 31"
  - label: distance from Earth
    value: "800 light-years"
reproduce:
  command: "cd toi4103 && python3 recheck.py"
  files:
    - path: findings/code/toi-4103-hidden-companion/toi-4103-speeds.csv
      label: The numbers in the chart
    - path: findings/code/toi-4103-hidden-companion/toi-4103-crossings.csv
      label: 30 transit times and the predicted shifts
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/dfaf93231530ca2ecf484f1f6cb0dc4a1744839c"
  data_inputs: "NEID Archive (NExScI), level 2 velocities; Gaia DR4 orbit table and epoch positions; TESS light curves (MAST)"
credit:
  observed_by: "WIYN telescope at Kitt Peak (NEID; programs 2024A-380929, 2024A-945575, 2024B-308320, 2025A-944383, teams of Thomas Beatty and Songhu Wang); ESA Gaia; NASA TESS"
  measured_by: "Outer orbit on the sky: the Gaia team. Velocity fit, transit times, masses and tilt: Mrigank with AI models"
  found_by: "The transiting planet: TESS. The outer orbit: the Gaia team, as an unconfirmed candidate. Its confirmation with velocities and transit times, and both masses: Mrigank, with AI assistance (Claude Opus 5.6, GPT-6.3 Astra, Gemini 4 Neon)"
data:
  survey: "NEID, Gaia DR4, TESS"
  release: "NEID Archive; Gaia DR4 (December 2026); TESS sectors 18 to 86"
  usage_rules: "Public data. NEID: cite the NEID Archive at NExScI and the programs. Gaia: credit ESA/Gaia/DPAC. TESS: credit NASA and MAST."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive, exoplanet.eu and ExoFOP"
    - "arXiv and DataCite"
    - "GitHub, Skydex, Sciscape, Hugging Face (orbitlight)"
  result: "No published mass for either body, and no use of velocities or transit times for the outer one. Known before: the TESS candidate; the Gaia candidate orbit (Gaia-ASOI-00720), which several lists repeat; 33 transit times with extra scatter and no claim, in Kyle Pearson's automatic survey (GitHub, 8 December 2026); orbitlight's statistical validation of the planet and its note that a round orbit does not fit the NEID speeds; RAVEN's high-probability rating (Lafarga et al. 2026). The teams that took the spectra may have a paper under way."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-4103-hidden-companion/toi-4103-speeds.csv", "x": "year", "y": ["speed"], "line": ["orbit", "gaia"], "err": "error"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Speed of the star (m/s)"
    series:
      - label: "NEID, inner planet removed"
        style: points
        points:
          [[2024.198, -305.1, 12.7], [2024.215, -314.9, 10.2], [2024.267, -345.1, 11.2], [2024.319, -368.6, 10.3], [2024.379, -401.7, 10.5], [2024.39, -375.7, 9.5], [2024.412, -366.7, 9.4], [2024.42, -363.8, 10.2],
           [2024.502, -298.6, 9], [2025, 19.8, 8.4], [2025.002, 22.1, 8.5], [2025.006, 21.9, 8.7], [2025.014, 31.7, 8.6], [2025.036, 29.1, 9], [2025.156, 50.8, 8.7], [2025.162, 45.7, 9.7],
           [2025.192, 75.2, 8.8]]
      - label: "Best orbit from all data"
        style: line
        points:
          [[2023.15, 103.3], [2023.232, 95.7], [2023.314, 86.5], [2023.396, 75.5], [2023.478, 62.3], [2023.561, 46.4], [2023.643, 27.2], [2023.725, 3.6],
           [2023.807, -25.5], [2023.889, -61.9], [2023.971, -107.7], [2024.053, -165.4], [2024.136, -235.7], [2024.218, -312.7], [2024.3, -373.5], [2024.382, -382.5],
           [2024.464, -331.4], [2024.546, -252.8], [2024.628, -176.7], [2024.71, -113.6], [2024.793, -63.7], [2024.875, -24.7], [2024.957, 6.1], [2025.039, 30.7],
           [2025.121, 50.5], [2025.203, 66.6], [2025.285, 79.8], [2025.368, 90.6], [2025.45, 99.5], [2025.532, 106.8], [2025.614, 112.8], [2025.696, 117.5],
           [2025.778, 121.2], [2025.86, 123.9], [2025.943, 125.7], [2026.025, 126.7], [2026.107, 126.9], [2026.189, 126.3], [2026.271, 125], [2026.353, 122.8],
           [2026.435, 119.7], [2026.517, 115.8], [2026.6, 110.8], [2026.682, 104.7], [2026.764, 97.3], [2026.846, 88.5], [2026.928, 77.9], [2027.01, 65.2],
           [2027.092, 49.9], [2027.175, 31.4], [2027.257, 8.8], [2027.339, -19.1], [2027.421, -53.9], [2027.503, -97.6], [2027.585, -152.7], [2027.667, -220.7],
           [2027.749, -297.5], [2027.832, -364.4], [2027.914, -386], [2027.996, -345.2], [2028.078, -269.1]]
      - label: "Gaia alone, not adjusted"
        style: line
        points:
          [[2023.15, 191.5], [2023.232, 192.3], [2023.314, 192.1], [2023.396, 190.4], [2023.478, 187], [2023.561, 181.3], [2023.643, 172.2], [2023.725, 158.3],
           [2023.807, 137.1], [2023.889, 104.4], [2023.971, 53], [2024.053, -29], [2024.136, -153.6], [2024.218, -297.8], [2024.3, -366.9], [2024.382, -332.6],
           [2024.464, -262.5], [2024.546, -195.9], [2024.628, -140.8], [2024.71, -96.1], [2024.793, -59.7], [2024.875, -29.4], [2024.957, -3.8], [2025.039, 18.1],
           [2025.121, 37.2], [2025.203, 54], [2025.285, 68.9], [2025.368, 82.2], [2025.45, 94.3], [2025.532, 105.2], [2025.614, 115.3], [2025.696, 124.4],
           [2025.778, 132.9], [2025.86, 140.7], [2025.943, 147.9], [2026.025, 154.6], [2026.189, 166.3], [2026.271, 171.5], [2026.435, 180.4], [2026.6, 187.2],
           [2026.682, 189.6], [2026.764, 191.4], [2026.846, 192.3], [2026.928, 192.1], [2027.01, 190.7], [2027.092, 187.4], [2027.175, 181.9], [2027.257, 173.2],
           [2027.339, 159.8], [2027.421, 139.4], [2027.503, 108.1], [2027.585, 58.8], [2027.667, -19.7], [2027.749, -140.3], [2027.832, -285.9], [2027.914, -365.6],
           [2027.996, -338.3], [2028.078, -269.1]]
---

## Plain-language summary
TESS saw a giant planet cross this Sun-like star every 12 days. We find that a second object, 13 times as heavy as Jupiter, circles the same star in 3.5 years. Three different kinds of data show it, and its pull makes the inner planet cross one to two minutes early or late.

## Introduction
Giant planets on orbits of 10 to 100 days often have oval orbits, and nobody is sure why. A distant heavy companion is one suspect. Dai, Wang and Li (arXiv:2612.10883, 7 December 2026) found six such planets with a companion in Gaia's new data, and a Skydex post by SinatrasC (19 December 2026) found the same link. TOI-4103 is in neither list. Gaia alone gives only the smallest possible tilt between the two orbits; transit times can give the true one.

## Methods
We used 17 public NEID nights from 2024 and 2025, Gaia's published orbit, Gaia's 73 raw positions, and 30 TESS transits from 2019 to 2024. First we asked whether Gaia's orbit, not adjusted, explains the star's speeds. Then we fitted both together, and predicted the transit times with full gravity (REBOUND). The prediction for the 2019 and 2020 transits, and the rule for passing, were written down before we measured them.

## Results

| | Inner planet | Outer companion |
|---|---|---|
| Mass (Jupiters) | 2.44 ± 0.13 | 12.8 (12.0 to 13.7) |
| Period | 12.27407 days | 1,295 ± 10 days |
| Eccentricity | 0.425 ± 0.009 | 0.50 ± 0.03 |
| Swing of the star | 231 ± 6 m/s | 257 m/s |
| Distance from the star | 0.106 AU | 2.37 AU |

**Gaia's orbit fits without adjustment.** The inner planet alone leaves 177 m/s of scatter in the speeds. Subtracting Gaia's orbit as it stands leaves 31 m/s, and the joint fit 8 m/s.

**Each pair of data sets agrees on the weight.** Gaia's orbit gives 12.9 Jupiters, our own fit of its raw positions 12.1, the speeds alone at least 12.3, and speeds plus transit times, without Gaia, 12.8 (10.7 to 16.5).

**The prediction held.** For the 12 transits of 2019 and 2020 the predicted orbit has a chi-square of 5.8 and a regular clock 13.4, with all errors counted; our rule asked for a gap of 4. Over all 30 transits the clock has 41 and the orbit 15. Crossed or opposite orbits are excluded.

**An outside survey saw the same shifts.** Kyle Pearson's automatic Exoplanet Science Lab survey had timed 33 transits of this star with its own software, without claiming anything from them. A regular clock fits them badly (56). The orbit from Gaia and the speeds, with no timing used, fits them well (30). None of 20,000 shuffles gained as much.

**The companion probably did not make the inner orbit oval.** In 270 simulated systems that fit the data, with relativity, it only flexes the inner orbit between about 0.36 and 0.46 in some 8,000 years, and none comes near a round shape. The oval shape is then older. If the true tilt is at the upper edge of what the data allow (30 to 60 degrees), 14 of 60 systems do pass through a round shape, so this is not excluded.

**It is not a star in disguise.** A planet moves all colours alike. The inner swing is 232 ± 5 m/s in blue light and 231 ± 4 in red; the outer one is 99 ± 2% and 101 ± 1% of the value in the table. The lines keep their shape, and a speckle image shows no neighbour. A small star seen almost from above is excluded by Gaia and by the transit times.

**A blind repeat agrees.** A second AI model got the speeds, positions and transit times without the star's name or our results, and wrote its own code. It finds 2.47 and 12.3 (11.5 to 13.1) Jupiters, an outer orbit of 1,284 days and the same tilt of 21 degrees (13 to 32).

## Discussion
The mass sits right at 13 Jupiters, the usual line between a planet and a brown dwarf; we cannot say on which side. The speeds cover only 28% of the outer orbit, one spectrum flagged by the archive is left out (it lies 104 m/s too low; with it the companion weighs 13.3 Jupiters), a free step between the 2024 and 2025 programs would give 11.9, and the timing shifts are about as large as the error of one transit; a regular clock alone would look this bad in 1 of 20 cases. No astronomer has reviewed this, and AI models working on the same data are not independent confirmation.

**The next test has a date.** The two bodies come close again around 27 November 2027. Transits should run about 1.4 minutes early in June and July 2027 and 1.1 minutes late at the end of November. The star never sets in the north, and the dip is 1.1% deep. Every predicted time is in the linked folder.
