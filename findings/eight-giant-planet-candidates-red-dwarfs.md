---
id: eight-giant-planet-candidates-red-dwarfs
name: Eight giant planet candidates around red dwarfs
batch_count: 8
short_description: "Eight faint red dwarfs dimmed by 2 to 7% on a regular beat, perhaps by planets the size of Jupiter"
claim: "Eight transiting objects of 0.80 to 1.29 Jupiter radii orbit red dwarfs (G 15.4 to 17.1) with periods of 1.11 to 8.10 days and are giant planet candidates. No mass is measured, so brown dwarfs are not excluded."
claim_type: unconfirmed candidates
kind: exoplanet
uat:
  - Transit photometry
  - Extrasolar gaseous giant planets
  - M dwarf stars
  - Exoplanet detection methods
moving: false
discoverer: "Tim Lehmann (@TiLe08)"
discovered_date: "2026-12-28"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 194.46026
  dec_deg: 2.33200
  epoch_mjd: null
identifiers:
  - "TIC 411234288"
  - "TIC 212895524"
  - "TIC 298905989"
  - "TIC 332688495"
  - "TIC 468874215"
  - "TIC 462701173"
  - "TIC 351800948"
  - "TIC 435879532"
  - "Gaia DR3 3692185236055829632"
  - "Gaia DR3 4218344499620273536"
  - "Gaia DR3 3205063548722071936"
  - "Gaia DR3 2116381453348544896"
  - "Gaia DR3 1107454882030783104"
  - "Gaia DR3 4527655399901188096"
  - "Gaia DR3 2116789342100865024"
  - "Gaia DR3 3312355473907367296"
summary_rows:
  - label: lead object
    value: "TIC 411234288, 0.94 Jupiter radii (0.83 to 1.05)"
    dim: "orbital period 3.259354 d, 196 pc"
  - label: mass limit, lead object
    value: "under 33 Jupiter masses (95 %)"
    dim: "from one DESI speed and a Gaia DR4 mean"
  - label: stars searched
    value: "2.23 million"
    dim: "ZTF DR23, G 13.5 to 17.5"
  - label: planted planets found
    value: "42 %"
    dim: "571 of 1,370, transiting orbits only"
viewer_data:
  plot:
    made_from: {"file": "findings/code/eight-giant-planet-candidates-red-dwarfs/chart.csv", "x": "hours", "y": ["tess", "gaia"], "line": ["model"], "err": "tess_err"}
    mode: "scatter"
    x_label: "Hours from mid-transit"
    y_label: "Brightness of TIC 411234288 (%)"
    series:
      - label: "TESS, 10-minute averages"
        style: points
        points:
          [[-3.926, 100.55, 0.67], [-3.76, 99.489, 0.67], [-3.593, 99.83, 0.67], [-3.426, 100.563, 0.67], [-3.26, 101.396, 0.67], [-3.093, 99.937, 0.67], [-2.926, 100.119, 0.67], [-2.76, 100.352, 0.67],
           [-2.593, 99.506, 0.67], [-2.426, 100.208, 0.67], [-2.26, 100.58, 0.67], [-2.089, 99.919, 0.646], [-1.922, 101.188, 0.646], [-1.756, 99.235, 0.646], [-1.589, 99.769, 0.646], [-1.417, 99.875, 0.628],
           [-1.251, 100.358, 0.628], [-1.082, 99.77, 0.608], [-0.915, 99.484, 0.608], [-0.749, 97.314, 0.608], [-0.582, 94.071, 0.608], [-0.415, 94.03, 0.608], [-0.249, 92.923, 0.608], [-0.082, 93.441, 0.608],
           [0.083, 92.128, 0.628], [0.25, 93.504, 0.65], [0.417, 92.517, 0.65], [0.584, 95, 0.65], [0.75, 96.382, 0.65], [0.917, 99.179, 0.65], [1.082, 99.634, 0.65], [1.247, 99.948, 0.628],
           [1.41, 99.668, 0.628], [1.577, 99.981, 0.628], [1.737, 99.404, 0.65], [1.904, 99.65, 0.65], [2.073, 100.212, 0.632], [2.241, 100.758, 0.675], [2.408, 99.631, 0.675], [2.574, 100.034, 0.675],
           [2.741, 100.614, 0.675], [2.908, 99.445, 0.675], [3.074, 99.802, 0.675], [3.241, 100.37, 0.675], [3.408, 99.621, 0.675], [3.574, 100.369, 0.675], [3.741, 99.935, 0.675], [3.908, 99.6, 0.675]]
      - label: "Gaia DR4, single points"
        style: points
        points:
          [[-3.626, 99.305], [-0.78, 98.232], [0.105, 93.948], [0.159, 94.184], [0.206, 94.758], [0.996, 99.214], [1.935, 100.289], [1.983, 100.627],
           [2.378, 100.479], [2.646, 100.001]]
      - label: "Planet model"
        style: line
        points:
          [[-4, 100], [-1.05, 100], [-1, 99.981], [-0.95, 99.857], [-0.915, 99.674], [-0.9, 99.563], [-0.85, 99.061], [-0.8, 98.366],
           [-0.75, 97.56], [-0.749, 97.538], [-0.7, 96.72], [-0.65, 95.959], [-0.6, 95.373], [-0.582, 95.21], [-0.55, 94.981], [-0.5, 94.762],
           [-0.45, 94.628], [-0.4, 94.526], [-0.35, 94.448], [-0.3, 94.388], [-0.249, 94.34], [-0.2, 94.305], [-0.15, 94.279], [-0.1, 94.261],
           [-0.05, 94.25], [0, 94.247], [0.05, 94.25], [0.105, 94.262], [0.159, 94.283], [0.2, 94.305], [0.25, 94.341], [0.3, 94.388],
           [0.35, 94.448], [0.4, 94.526], [0.45, 94.628], [0.5, 94.762], [0.55, 94.981], [0.584, 95.225], [0.6, 95.373], [0.65, 95.959],
           [0.7, 96.72], [0.75, 97.56], [0.75, 97.566], [0.8, 98.366], [0.85, 99.061], [0.9, 99.563], [0.917, 99.685], [0.95, 99.857],
           [0.996, 99.975], [1, 99.981], [1.05, 100], [4, 100]]
reproduce:
  command: "python3 findings/code/eight-giant-planet-candidates-red-dwarfs/recompute.py --pair"
  files:
    - path: findings/code/eight-giant-planet-candidates-red-dwarfs/chart.csv
      label: The numbers in the chart
    - path: findings/code/eight-giant-planet-candidates-red-dwarfs/candidates.csv
      label: The eight candidates with sizes, tests and weak points
    - path: findings/code/eight-giant-planet-candidates-red-dwarfs/notes.md
      label: Search statistics, controls and rule changes
    - path: findings/code/eight-giant-planet-candidates-red-dwarfs/recompute.py
      label: Transit depths, pair test and chart
    - path: findings/code/eight-giant-planet-candidates-red-dwarfs/TIC_411234288.csv
      label: Light curve points of TIC 411234288
    - path: findings/code/eight-giant-planet-candidates-red-dwarfs/TIC_212895524.csv
      label: Light curve points of TIC 212895524
    - path: findings/code/eight-giant-planet-candidates-red-dwarfs/TIC_298905989.csv
      label: Light curve points of TIC 298905989
    - path: findings/code/eight-giant-planet-candidates-red-dwarfs/TIC_332688495.csv
      label: Light curve points of TIC 332688495
    - path: findings/code/eight-giant-planet-candidates-red-dwarfs/TIC_468874215.csv
      label: Light curve points of TIC 468874215
    - path: findings/code/eight-giant-planet-candidates-red-dwarfs/TIC_462701173.csv
      label: Light curve points of TIC 462701173
    - path: findings/code/eight-giant-planet-candidates-red-dwarfs/TIC_351800948.csv
      label: Light curve points of TIC 351800948
    - path: findings/code/eight-giant-planet-candidates-red-dwarfs/TIC_435879532.csv
      label: Light curve points of TIC 435879532
    - path: findings/code/eight-giant-planet-candidates-red-dwarfs/fast.py
      label: Period search
    - path: findings/code/eight-giant-planet-candidates-red-dwarfs/bls.py
      label: Light curve preparation for the search
  repo: null
  data_inputs: "ZTF DR23 light curves (IRSA), TESS full-frame images (MAST), Gaia DR4 epoch photometry and mean speeds, DESI DR1"
credit:
  observed_by: "ZTF, TESS, Gaia, DESI"
  measured_by: "Tim Lehmann, with Claude (Anthropic)"
  found_by: "Tim Lehmann, with Claude (Anthropic). Similar searches: G. Piarrette (Zenodo 25306194), P. Knowles (Zenodo 25672450), J. Kischkel (Zenodo 25682404), N. Benoit (Zenodo 24449504), Lastovka et al. (arXiv:2610.28518)"
data:
  survey: "ZTF, TESS, Gaia, DESI"
  release: "ZTF DR23, TESS sectors 5 to 110, Gaia DR4, DESI DR1"
  usage_rules: "Public data"
known_check:
  date: "2027-01-02"
  sources: ["NASA Exoplanet Archive", "ExoFOP TOI and CTOI", "exoplanet.eu", "Gaia DR3 and DR4 transit, candidate and binary tables", "Skydex", "Knowles (Zenodo 25672450)", "Kischkel (Zenodo 25682404)", "Lastovka et al. 2026", "SIMBAD (2026-12-28 and 2027-01-02)", "VSX archive copy in VizieR", "VizieR: ZTF, ATLAS, ASAS-SN, Catalina and TESS eclipsing or variable star lists", "arXiv abstracts"]
  result: "No planet, candidate or eclipse entry found for any of the eight. The live VSX site did not answer for any star, so its archived copy was used. The 16 candidates of Piarrette (Zenodo 25306194) are not public yet and may overlap. TIC 411234288 appears as one of 3,000 ordinary comparison stars in the Skydex entry two-red-dwarfs-with-a-hidden-partner. VSX lists TIC 468874215 and TIC 462701173 as variable, not as eclipsing."
reported_to: "not yet"
---

## Plain-language summary

Eight small, cool stars lose 2 to 7% of their light for about two to three hours on every orbit of an unseen companion about the size of Jupiter. Giant planets around such small stars are rare, but brown dwarfs have the same size, so these are candidates only.

## Introduction

Standard core accretion predicts few giant planets around M dwarfs, and only a few dozen are known. ZTF reaches M dwarfs fainter than most ground-based transit surveys observe.

## Methods

We searched ZTF DR23 light curves of 2.23 million red dwarfs for periodic transits and tested each signal in TESS full-frame images and Gaia DR4 photometry. Each candidate had to fit a planet better than two stars eclipsing at twice the period, by at least 6 in chi-square. Of the pairs of equal stars that we hid in the TESS data as a control, about 4% passed this limit and none scored as high as the real signal of its star.

## Results

All eight transits appear in both ZTF and TESS, and for six also in Gaia DR4 (4 sigma or more). None shows a secondary eclipse in TESS. Ranges are 95%; the last column is how much worse a pair of stars fits.

| TIC | G | Period (d) | Radius (Jupiter) | Pair, chi-square |
|---|---|---|---|---|
| 411234288 | 16.1 | 3.259354 | 0.94 (0.83–1.05) | 26 |
| 212895524 | 15.4 | 8.097208 | 1.12 (0.98–1.28) | 22 |
| 298905989 | 16.0 | 3.309400 | 1.14 (1.02–1.27) | 82 |
| 332688495 | 16.8 | 2.197007 | 1.14 (0.96–1.46) | 19 |
| 468874215 | 17.1 | 3.949831 | 1.06 (0.94–1.19) | 9 |
| 462701173 | 16.3 | 5.439040 | 1.13 (0.97–1.35) | 17 |
| 351800948 | 16.2 | 3.415788 | 0.80 (0.70–0.94) | 8 |
| 435879532 | 16.7 | 1.106316 | 1.29 (1.15–1.44) | 48 |

For TIC 411234288 a DESI spectrum shows a single star. Its speed and the Gaia DR4 mean limit the companion to under 33 Jupiter masses (95%) on a circular orbit.

## Discussion

Brown dwarfs are the main alternative for all eight, and the false-positive rate is not measured. We would guess that a third to half are planets. TIC 468874215 and TIC 351800948 have the thinnest margins against a pair of stars, and the 10.4-day rotation of TIC 462701173 is close to twice its orbital period. TIC 298905989 has a companion 0.51 arcsec away and an unusually large Gaia velocity error, TIC 332688495 is probably an unresolved double, and TIC 435879532 is at the upper size limit for a planet and would be larger if a hidden star adds light. Signals that two stars explain almost as well were left out. Radial velocities at orbital phases 0.25 and 0.75 would separate planets from brown dwarfs.
