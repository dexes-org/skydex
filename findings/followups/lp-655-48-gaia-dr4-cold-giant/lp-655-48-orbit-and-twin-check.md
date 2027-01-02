---
parent: lp-655-48-gaia-dr4-cold-giant
id: lp-655-48-orbit-and-twin-check
title: "LP 655-48: the orbit holds up, and Gaia DR4 image shapes disfavour a twin star"
kind: follow-up
author: "Kristof (@Kr1tya3), AI-assisted"
date: "2027-01-02"
summary: "An independent reduction recovers the 3-year orbit of LP 655-48 and about 0.6 Jupiter masses for a dark companion. The quoted image-shape value is from Gaia DR3; the DR4 value is less extreme, but real tight pairs still look very different."
evidence:
  - label: Orbit, own reduction
    value: "1,111 days, eccentricity 0.49, 0.61 Jupiter masses (parent: 1,134 days, 0.31, 0.50)"
  - label: Prediction test
    value: "The orbit beats a single star on left-out data by 52 in log-likelihood; the first and last of 8 blocks slightly disagree"
  - label: Similar nearby stars
    value: "0 of 114 quiet stars pass the same test"
  - label: Image shape in Gaia DR4
    value: "Amplitude 0.149 (above 75% of controls); 14% poorly fitted images (above 98%)"
  - label: Eight known tight pairs
    value: "47 to 91% poorly fitted images in seven; the eighth, Kelu-1, has two peaks in 58%"
reproduce:
  command: "python3 findings/followups/lp-655-48-gaia-dr4-cold-giant/code/lp-655-48-orbit-and-twin-check/audit.py"
  files:
    - path: findings/followups/lp-655-48-gaia-dr4-cold-giant/code/lp-655-48-orbit-and-twin-check/audit.py
      label: Refits the orbit on a coarse grid (so 1,120 days and 0.57 Jupiter masses) and compares image shapes (needs numpy)
    - path: findings/followups/lp-655-48-gaia-dr4-cold-giant/code/lp-655-48-orbit-and-twin-check/transits.csv
      label: Gaia DR4 positions of LP 655-48, one per passage
    - path: findings/followups/lp-655-48-gaia-dr4-cold-giant/code/lp-655-48-orbit-and-twin-check/controls.csv
      label: The same fit on nearby stars of similar brightness
    - path: findings/followups/lp-655-48-gaia-dr4-cold-giant/code/lp-655-48-orbit-and-twin-check/tight_pairs.csv
      label: Gaia DR4 image shapes of eight known tight pairs
    - path: findings/followups/lp-655-48-gaia-dr4-cold-giant/code/lp-655-48-orbit-and-twin-check/image_shape.csv
      label: The numbers in the chart
  data_inputs: "Gaia DR4 EpochAstrometryGoldenSample and all_source_astrometry; Gaia DR3 gaia_source; CNS5; Dupuy & Liu 2017 (VizieR J/ApJS/231/15)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/lp-655-48-gaia-dr4-cold-giant/code/lp-655-48-orbit-and-twin-check/image_shape.csv", "x": "amplitude", "y": ["poor_fit_percent"], "by": "group", "log": "x"}
    mode: "scatter"
    x_label: "Scan-angle amplitude of the image fit (Gaia DR4)"
    y_label: "Poorly fitted images (%)"
    x_log: true
    series:
      - label: "quiet single control"
        style: points
        points:
          [[0.1533, 0], [0.0874, 8], [0.1345, 4], [0.0634, 0], [0.0584, 1], [0.0166, 3], [0.0707, 7], [0.1311, 1],
           [0.1727, 4], [0.0429, 1], [0.0321, 0], [0.0896, 3], [0.1019, 8], [0.0362, 2], [0.0322, 3], [0.0129, 3],
           [0.1136, 6], [0.1174, 1], [0.042, 1], [0.0714, 1], [0.1097, 3], [0.0334, 3], [0.1845, 2], [0.2806, 1],
           [0.217, 4], [0.1003, 1], [0.1549, 1], [0.0246, 1], [0.1332, 0], [0.0266, 0], [0.0849, 8], [0.1858, 2],
           [0.0305, 1], [0.1709, 1], [0.0439, 1], [0.0403, 0], [0.1031, 9], [0.1062, 0], [0.0382, 0], [0.0649, 1],
           [0.0586, 1], [0.0789, 0], [0.0843, 0], [0.159, 0], [0.0657, 7], [0.0461, 2], [0.0438, 5], [0.1403, 1],
           [0.0414, 2], [0.0556, 4], [0.0697, 5], [0.0525, 1], [0.1627, 1], [0.2593, 1], [0.0587, 1], [0.1108, 9],
           [0.083, 1], [0.0388, 1], [0.1642, 0], [0.2005, 0], [0.1937, 17], [0.1385, 0], [0.1953, 0], [0.0438, 1],
           [0.0347, 2], [0.0881, 1], [0.1557, 15], [0.2307, 5], [0.0883, 2], [0.1783, 2], [0.1071, 1], [0.0683, 4],
           [0.0829, 0], [0.0931, 1], [0.1123, 5], [0.1153, 1], [0.1496, 4], [0.0738, 5], [0.0916, 4], [0.1452, 6],
           [0.162, 1], [0.4191, 3], [0.209, 3], [0.2711, 0], [0.0506, 0], [0.1302, 0], [0.2182, 12], [0.1263, 6],
           [0.0536, 5], [0.1352, 1], [0.1579, 0], [0.2279, 4], [0.0551, 0], [0.109, 13], [0.1379, 5], [0.0928, 1],
           [0.1363, 9], [0.1803, 1], [0.0748, 0], [0.172, 5], [0.0379, 1], [0.1107, 2], [0.0892, 1], [0.0854, 0],
           [0.0453, 1], [0.0367, 0], [0.0641, 1], [0.0841, 1], [0.0749, 12], [0.1728, 5], [0.1218, 0], [0.1401, 1],
           [0.0564, 0], [0.1122, 0]]
      - label: "known tight pair"
        style: points
        points:
          [[2.204611, 91], [3.197842, 63], [0.712925, 83], [0.047276, 70], [1.981774, 4], [0.421323, 47], [1.938934, 77], [1.905919, 81]]
      - label: "LP 655-48"
        style: points
        points:
          [[0.1495, 14]]
---

## What was tested

- **The orbit.** Gaia DR4 positions were reduced again from the raw detector readings. The orbit appears in both telescopes and in each half of the detector strips, and none of 300 shuffles of the data comes close.
- **A correction.** The parent lists an image-shape amplitude of 0.00247, in the 2nd percentile of single stars, as Gaia evidence against a twin. That is the Gaia DR3 value. Gaia DR4 gives 0.149, which is ordinary for a star like this, and 14% of its images are poorly fitted, which is high.
- **Does a twin still fit?** Two equal stars on this orbit would be about 120 mas apart. Eight known pairs of very cool stars, mostly 30 to 270 mas apart, show what Gaia DR4 does with such systems. Seven have 47 to 91% poorly fitted images and the eighth shows two peaks. LP 655-48 has 14% and no two-peak images, so the twin explanation remains unlikely.

The Skydex search of 1,542 M dwarfs (gaia-dr4-life-m-dwarf-companion-limits, by @lbillings-pixel) had also recovered this orbit (1,131 days, 0.56 Jupiter masses) from the same Gaia data.

## Limits

- The raised share of poorly fitted images is unexplained. Flares or a faint companion that adds a little light are possible; the mass assumes a dark companion.
- The Keck image, the VLT spectra and the colour comparison in the parent were not re-examined.
- The data cover 1.7 orbits. Velocities are still needed to confirm a planet.
