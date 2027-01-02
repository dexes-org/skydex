---
id: toi-1260-outer-giant-keck
name: "TOI-1260"
short_description: "Public Keck speeds back Gaia's outer giant planet around a star with three small transiting planets"
claim: "Public KPF spectra from the Keck telescope, taken for another purpose, show the speed of the star TOI-1260 rising by 82 ± 20 m/s between 7 March and 18 May 2025, and still high (+63 ± 20 m/s) on 29 June. This supports the outer giant that Gaia DR4 lists as a candidate (Gaia-ASOI-00114) and that the Gaia team called possibly spurious for lack of a velocity trend. One orbit fits Gaia's positions, the Keck speeds and the HARPS-N speeds of 2020: 2.9 (2.6 to 3.3) Jupiters, 1,547 (1,509 to 1,602) days, eccentricity 0.54 (0.41 to 0.64). The jump is the same in three colour bands. Six quiet stars, measured across the same service of the spectrograph, changed by 27 m/s or less against the Sun. The jump is larger than 98% of the forecasts from Gaia alone. The rule written before the measurement was not met, because one standard star drifted by more than its limit; three later rules, each written before its new control stars were measured, were met. This is support, not proof."
claim_type: measurement
kind: exoplanet
hunt: gaia-dr4-known-exoplanet-astrometry
uat:
  - Exoplanets
  - Exoplanet systems
  - Radial velocity
  - Astrometric exoplanet detection
  - Extrasolar gaseous giant planets
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 157.14383
  dec_deg: 65.854153
identifiers:
  - "TOI-1260"
  - "TIC 355867695"
  - "Gaia DR4 1053809778428567680"
  - "Gaia-ASOI-00114"
summary_rows:
  - label: outer planet, mass
    value: "2.9 MJup"
    dim: "2.6 to 3.3"
  - label: outer orbit
    value: "1,547 days"
    dim: "1,509 to 1,602, oval 0.54"
  - label: jump in the star's speed
    value: "82 m/s"
    dim: "±20, in 72 days of 2025"
  - label: largest change in six quiet stars
    value: "27 m/s"
    dim: "same months, same code"
  - label: inner planets
    value: "3"
    dim: "3.1, 7.5 and 16.6 days"
  - label: distance from Earth
    value: "240 light-years"
reproduce:
  command: "cd toi1260 && python3 recheck.py"
  files:
    - path: findings/code/toi-1260-outer-giant-keck/toi-1260-speeds.csv
      label: The numbers in the chart
    - path: findings/code/toi-1260-outer-giant-keck/toi-1260-strips.csv
      label: The jump in every strip of the spectrum, for the star, the Sun and the quiet stars
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/0de49b96aa0d9a81fd5dccbf5c8ce5a6c37ab530"
  data_inputs: "Keck Observatory Archive, KPF reduced spectra (programs C201, H383, daily solar spectra and quiet stars); Gaia DR4 epoch positions; HARPS-N speeds of Georgieva et al. 2021"
credit:
  observed_by: "W. M. Keck Observatory, KPF (programs C201, PI Andrew Howard, and H383, PI Theron Carmichael); ESA Gaia; HARPS-N (Georgieva et al. 2021)"
  measured_by: "Orbit on the sky: the Gaia team. Keck speeds, joint orbit and mass: Mrigank with AI models"
  found_by: "The outer planet: the Gaia team, as an unconfirmed candidate. The inner planets: Georgieva et al. 2021 and Lam et al. 2023 with TESS. The speed test with Keck: Mrigank, with AI assistance (Claude Opus 5.6, GPT-6.3 Astra, Gemini 4 Neon)"
data:
  survey: "Keck KPF, Gaia DR4, HARPS-N"
  release: "Keck Observatory Archive, spectra of March to June 2025; Gaia DR4 (December 2026)"
  usage_rules: "Public data. Cite the Keck Observatory Archive and the observing programs. Gaia: credit ESA/Gaia/DPAC."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive and ExoFOP"
    - "arXiv"
    - "GitHub, Skydex, Sciscape"
  result: "No earlier speed evidence for the outer planet found. Known before: the Gaia candidate (arXiv:2612.15775, called possibly spurious; also arXiv:2612.06171), used since by Masuda (arXiv:2612.07913), Dai, Wang and Li (arXiv:2612.10883), Lammers et al. (arXiv:2612.15481), Liu, Hu and Zhu (arXiv:2612.39291) and Claire Wang (Sciscape, 4 December 2026). Richard Atkinson (Skydex, gaia-dr4-known-planet-hosts-census, December 2026) refitted Gaia's positions, showed that the HARPS-N speeds of 2020 cannot decide, and wrote that new speeds would. The teams that took the Keck spectra may have a paper under way."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-1260-outer-giant-keck/toi-1260-speeds.csv", "x": "year", "y": ["keck", "harpsn_2020"], "line": ["orbit"], "err": "keck_error"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Speed of the star (m/s)"
    series:
      - label: "Keck KPF, 2025"
        style: points
        points:
          [[2025.18, 29.8, 14], [2025.377, 110.8, 14], [2025.491, 92.8, 14.3]]
      - label: "HARPS-N, 2020 (nights)"
        style: points
        points:
          [[2020.035, -23.9], [2020.038, -22.8], [2020.04, -23.4], [2020.043, -22.1], [2020.054, -25], [2020.127, -12.7], [2020.128, -12.6], [2020.133, -18.2],
           [2020.207, -13], [2020.21, -13.5], [2020.219, -23.3], [2020.327, -29.9], [2020.333, -33.5], [2020.412, -21.2], [2020.416, -27], [2020.442, -8.4],
           [2020.446, -9.3], [2020.449, -6.5]]
      - label: "One orbit for Gaia, Keck and HARPS-N"
        style: line
        points:
          [[2019.711, -31.8], [2019.843, -30.1], [2019.908, -29.1], [2019.974, -27.9], [2020.04, -26.5], [2020.105, -24.9], [2020.171, -23], [2020.237, -20.8],
           [2020.303, -18.3], [2020.368, -15.4], [2020.434, -12.1], [2020.5, -8.2], [2020.565, -3.6], [2020.631, 1.8], [2020.697, 8.1], [2020.762, 15.7],
           [2020.828, 24.6], [2020.894, 35.3], [2020.96, 47.9], [2021.025, 62.2], [2021.091, 77.4], [2021.157, 91.5], [2021.222, 101.2], [2021.288, 103.5],
           [2021.354, 97.9], [2021.42, 86.9], [2021.485, 73.6], [2021.551, 60.3], [2021.617, 48.2], [2021.682, 37.5], [2021.748, 28.2], [2021.814, 20.3],
           [2021.88, 13.5], [2021.945, 7.6], [2022.011, 2.4], [2022.077, -2], [2022.142, -6], [2022.208, -9.4], [2022.274, -12.5], [2022.339, -15.2],
           [2022.405, -17.6], [2022.471, -19.8], [2022.602, -23.5], [2022.734, -26.4], [2022.799, -27.6], [2022.931, -29.7], [2023.062, -31.3], [2023.194, -32.5],
           [2023.259, -32.9], [2023.325, -33.3], [2023.457, -33.7], [2023.522, -33.8], [2023.654, -33.6], [2023.785, -33.1], [2023.851, -32.7], [2023.982, -31.5],
           [2024.114, -29.7], [2024.179, -28.6], [2024.245, -27.3], [2024.311, -25.8], [2024.376, -24.1], [2024.442, -22.1], [2024.508, -19.7], [2024.574, -17.1],
           [2024.639, -14], [2024.705, -10.4], [2024.771, -6.2], [2024.836, -1.3], [2024.902, 4.5], [2024.968, 11.4], [2025.034, 19.5], [2025.099, 29.2],
           [2025.165, 40.7], [2025.231, 54.1], [2025.362, 84.1], [2025.428, 96.6], [2025.493, 103.3], [2025.559, 101.9], [2025.625, 93.4], [2025.691, 81],
           [2025.756, 67.5], [2025.822, 54.7], [2025.888, 43.2], [2025.953, 33.2], [2026.019, 24.5], [2026.085, 17.1], [2026.151, 10.7], [2026.216, 5.2],
           [2026.282, 0.3], [2026.348, -3.9], [2026.413, -7.6], [2026.479, -10.9], [2026.545, -13.8], [2026.611, -16.3], [2026.676, -18.6], [2026.742, -20.7],
           [2026.873, -24.2], [2027.005, -27], [2027.136, -29.2], [2027.202, -30.1], [2027.333, -31.6], [2027.399, -32.2], [2027.53, -33.1], [2027.596, -33.4],
           [2027.793, -33.8], [2027.99, -33.3], [2028.122, -32.4], [2028.188, -31.8], [2028.253, -31.1], [2028.385, -29.2], [2028.45, -28], [2028.516, -26.6],
           [2028.582, -25], [2028.648, -23.2], [2028.713, -21.1], [2028.779, -18.6], [2028.845, -15.7], [2028.91, -12.4], [2028.976, -8.6], [2029.042, -4.1],
           [2029.107, 1.2], [2029.173, 7.4], [2029.239, 14.9], [2029.305, 23.7], [2029.37, 34.2], [2029.436, 46.6], [2029.502, 60.7], [2029.567, 75.9],
           [2029.633, 90.2], [2029.699, 100.5], [2029.765, 103.7], [2029.83, 98.8], [2029.896, 88.1]]
---

## Plain-language summary
Gaia saw hints of a giant planet far outside the three small planets of TOI-1260, but the star's known speeds showed no trend, so the planet stayed in doubt. Spectra that could test it were already in the public archive of the Keck telescope. They show the star's speed rising by about 82 m/s within ten weeks of 2025, in the direction and at the time that such an orbit allows. Six quiet stars did not do that.

## Introduction
TOI-1260 is an orange dwarf 240 light-years away with three small transiting planets (3.1, 7.5 and 16.6 days). Gaia DR4 lists an outer companion candidate, Gaia-ASOI-00114, with a period near 1,585 days. The Gaia team wrote that it "could possibly be spurious, pending additional observations", because the published HARPS-N speeds show no trend. Richard Atkinson's Skydex census showed that those speeds, 152 days in 2020, are too short and too noisy to decide, and that new speeds would settle it.

## Methods
We used 13 public KPF spectra of TOI-1260: six from 7 March 2025, six from 18 May and one from 29 June. Each spectrum is compared with the star's own average, strip by strip. Lamp lines recorded at the same time track the detector, which had moved by about 1 km/s in between; we map that drift across every strip. The same code measures the Sun and seven quiet stars. Between March and May the spectrograph was opened for service, and Keck warns of lamp trouble from May to August 2025, with errors of about 10 m/s over a few months. So the quiet stars were chosen to lie on both sides of that gap, and three of them are cool dwarfs like TOI-1260. The forecast from Gaia's 106 positions and a rule for success were written down first.

## Results

| Change, 7 March to 18 May 2025 (m/s) | 4,900 to 5,350 Å | 5,350 to 5,900 Å | 6,000 to 6,900 Å |
|---|---|---|---|
| TOI-1260, as measured | +97 ± 7 | +105 ± 6 | +99 ± 8 |
| The Sun, same days | +14 ± 1 | +17 ± 2 | −3 ± 2 |
| TOI-1260, without the Sun's shift and the inner planets | +75 | +79 | +94 |

**Quiet stars stay much calmer.** Across the same service, and minus the Sun's shift, GJ 380 changed by −4 m/s (May) and +17 (June), GJ 414 B by −4, TOI-1184 by −9 and +6, HD 166620 by +27, HD 127334 by +24 and HD 9407 by +10. The scatter of the cool ones, 14 m/s, is part of the ±20 on TOI-1260's jump. With the cool stars as the zero point in place of the Sun, the jump is +87. In 2020 the star stayed within 33 m/s for five months, so its spots are too weak to do this.

**One orbit fits everything.** Gaia's positions, Keck and HARPS-N together give 2.9 (2.6 to 3.3) Jupiters, 1,547 (1,509 to 1,602) days, an eccentricity of 0.54 (0.41 to 0.64) and a tilt of 88 ± 6 degrees. Adding the Keck speeds makes the fit hardly worse (chi-square up by about 1). Against "no change in speed", the odds favour Gaia's orbit by about 180 to 1, or 5 to 1 if the true error is ±30.

**A blind repeat agrees.** A second AI model got the spectra without the star's name or our results and wrote its own code. It finds +71 ± 20 m/s by May, +107 ± 30 by June, and with the positions 3.2 Jupiters, 1,540 days and 0.61. It could not rule out a small change in the shape of the lines.

## Discussion
**What could be wrong.** All of the change lies across the service of the spectrograph. If the service shifted this one star by 80 m/s and none of the quiet stars, we would be fooled. There are three nights only, one with a single exposure, so the speeds test Gaia's orbit but do not give one by themselves. The jump is larger than Gaia alone had led us to expect: about 1.5% of its forecasts reach 82 m/s, and the joint fit settles at 43 (22 to 70). Light beyond 7,400 Å is left out, because there the Sun and the quiet stars disagree with themselves by up to 180 m/s; we made that choice after seeing all the numbers. A test with lines from Earth's own air gave no usable answer.

**The first rule was not met.** It asked two quiet stars to stay within 8 m/s, and HD 127334 did not. Three later rules, each written before its new control stars were measured, were met. So this is not a clean pass of a rule fixed in advance. No astronomer has reviewed this, and AI models working on the same data are not independent confirmation.

**It can be checked now.** In spring 2027 the star should move about 125 m/s slower than on 18 May 2025 (68% range: 50 to 169). The next closest approach is around September 2029.
