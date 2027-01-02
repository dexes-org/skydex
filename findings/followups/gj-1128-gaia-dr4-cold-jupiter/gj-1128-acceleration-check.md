---
parent: gj-1128-gaia-dr4-cold-jupiter
id: gj-1128-acceleration-check
title: "GJ 1128: the acceleration holds up, but the companion's mass is still open"
kind: follow-up
author: "Kristof (@Kr1tya3), AI-assisted"
date: "2027-01-02"
summary: "GJ 1128's Gaia DR4 acceleration survives an independent reduction and a brightness-boundary test the original did not run. The data do not show that the companion is a planet: depending on the assumed mass distribution, 32 to 96% of allowed orbits are under 13 Jupiter masses."
evidence:
  - label: Acceleration, own reduction
    value: "0.074 mas/yr² (east 0.032 ± 0.012, north 0.067 ± 0.011); 0 of 1,000 shuffles match it"
  - label: Gaia window classes
    value: "29 passages in class 0, 49 in class 1; both show the same acceleration"
  - label: Similar nearby stars
    value: "2 of 270 quiet stars show one as strong; one of them, GJ 179, has a known Jupiter"
  - label: Chance of under 13 Jupiter masses
    value: "80 to 91% (equal odds per factor in mass), 90 to 96% (light bodies favoured), 32 to 49% (flat in mass)"
reproduce:
  command: "python3 findings/followups/gj-1128-gaia-dr4-cold-jupiter/code/gj-1128-acceleration-check/audit.py"
  files:
    - path: findings/followups/gj-1128-gaia-dr4-cold-jupiter/code/gj-1128-acceleration-check/audit.py
      label: Refits the acceleration and counts control stars (needs numpy)
    - path: findings/followups/gj-1128-gaia-dr4-cold-jupiter/code/gj-1128-acceleration-check/masses.py
      label: Recomputes the mass probabilities (needs numpy and pandas)
    - path: findings/followups/gj-1128-gaia-dr4-cold-jupiter/code/gj-1128-acceleration-check/transits.csv
      label: Gaia DR4 positions of GJ 1128, one per passage
    - path: findings/followups/gj-1128-gaia-dr4-cold-jupiter/code/gj-1128-acceleration-check/controls.csv
      label: The same fit on nearby stars of similar brightness
    - path: findings/followups/gj-1128-gaia-dr4-cold-jupiter/code/gj-1128-acceleration-check/chart.csv
      label: The numbers in the chart
  data_inputs: "Gaia DR4 EpochAstrometryGoldenSample; CNS5; Dieterich et al. 2012 (VizieR J/AJ/144/64)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gj-1128-gaia-dr4-cold-jupiter/code/gj-1128-acceleration-check/chart.csv", "x": "acceleration", "y": ["gain"], "by": "group", "log": "x"}
    mode: "scatter"
    x_label: "Fitted acceleration (mas per year squared)"
    y_label: "Gain over a straight path"
    x_log: true
    series:
      - label: "quiet control star"
        style: points
        points:
          [[0.0062, -8.84], [0.0029, -9.19], [0.0018, -8.68], [0.0059, -8.56], [0.0207, -5.14], [0.0169, -7.23], [0.0158, -7.19], [0.0152, -6.85],
           [0.0277, -2.37], [0.0221, -5.65], [0.0131, -7.23], [0.005, -8.22], [0.0231, -6.5], [0.0081, -9.15], [0.0072, -8.57], [0.0053, -8.93],
           [0.0007, -8.58], [0.0074, -8.39], [0.01, -7.99], [0.0058, -8.45], [0.0086, -8.36], [0.0109, -8.33], [0.0096, -9.48], [0.018, -6.57],
           [0.0041, -9.46], [0.0158, -6.86], [0.0394, -0.44], [0.0091, -8.31], [0.013, -7.78], [0.0176, -7.73], [0.0082, -8.29], [0.042, 0.08],
           [0.0149, -7.7], [0.0208, -6.99], [0.002, -9.01], [0.011, -7.93], [0.0291, -3.07], [0.0127, -7.96], [0.0045, -8.72], [0.0037, -8.14],
           [0.0125, -6.05], [0.0322, -3.94], [0.0114, -8.02], [0.0204, -5.46], [0.0114, -7.34], [0.0297, -1.93], [0.0144, -7.76], [0.0187, -6.16],
           [0.0239, -4.08], [0.0122, -7.4], [0.0086, -7.94], [0.0156, -7.87], [0.0032, -8.79], [0.0157, -7.33], [0.0774, 17.18], [0.017, -7.36],
           [0.0182, -6.45], [0.0147, -7], [0.0085, -7.8], [0.0183, -5.45], [0.0208, -5.29], [0.023, -5], [0.0178, -7.1], [0.0078, -8.8],
           [0.016, -6.22], [0.0185, -6.06], [0.0178, -7.92], [0.0128, -7.28], [0.0022, -9.45], [0.0101, -6.86], [0.0116, -7.13], [0.0155, -8.09],
           [0.0193, -5.02], [0.0178, -5.91], [0.0222, -7.09], [0.1123, -5.68], [0.0127, -7.62], [0.022, -6.06], [0.01, -8.45], [0.0039, -9.23],
           [0.012, -7.5], [0.0115, -7.39], [0.022, -4.86], [0.014, -8.47], [0.0097, -8.49], [0.0098, -8.16], [0.0065, -8.56], [0.0151, -7.09],
           [0.0149, -8.51], [0.0109, -7.91], [0.004, -9.1], [0.0671, 25.81], [0.0033, -9], [0.0114, -8.12], [0.0099, -8.02], [0.0372, 6.64],
           [0.063, -1.79], [0.1413, 23.02], [0.0185, -6.17], [0.0062, -9.67], [0.0028, -9.5], [0.0209, -7.32], [0.0286, -3.98], [0.0033, -9.29],
           [0.0089, -7.71], [0.0091, -8.05], [0.008, -8.33], [0.2611, 74.05], [0.066, 14.58], [0.0567, 5.64], [0.0262, -5.37], [0.044, -2.22],
           [0.0203, -7.12], [0.0039, -7.56], [0.014, -7.66], [0.0028, -8.33], [0.0172, -7.66], [0.02, -5.97], [0.0047, -8.32], [0.0198, -7.33],
           [0.009, -8.26], [0.0175, -7.15], [0.0223, -6.68], [0.0216, -4.98], [0.0218, -7.31], [0.0058, -8.21], [0.0162, -6.34], [0.0133, -5.19],
           [0.0073, -8.46], [0.0224, -1.34], [0.0255, -4.63], [0.0037, -7.73], [0.0394, -0.87], [0.0143, -6.63], [0.002, -8.13], [0.0083, -8.22],
           [0.019, -6.36], [0.0194, -5.89], [0.0119, -7.97], [0.004, -8.28], [0.0182, -7.02], [0.0233, -2.12], [0.0151, -6.54], [0.0155, -6.75],
           [0.0126, -6.52], [0.0079, -7.42], [0.0223, -4.75], [0.023, -5.8], [0.0112, -7.65], [0.0382, -2.45], [0.013, -7.84], [0.0235, -4.49],
           [0.0165, -7.17], [0.025, -6.57], [0.0146, -7.81], [0.0175, -6.36], [0.0241, -4.2], [0.0384, -1.03], [0.0441, 6.3], [0.0064, -7.77],
           [0.0044, -8.64], [0.0168, -6.73], [0.0375, -3.75], [0.0169, -7.13], [0.0146, -5.93], [0.0042, -8.53], [0.0104, -8.1], [0.0029, -9.6],
           [0.0081, -9.24], [0.0105, -8.67], [0.0142, -7.98], [0.0197, -6.43], [0.009, -8.02], [0.1201, 21.64], [0.0079, -7.79], [0.0288, -4.44],
           [0.0418, -4.45], [0.0196, -6.86], [0.0089, -7.55], [0.0179, -6.84], [0.0198, -6.79], [0.0219, -5.16], [0.0114, -6.82], [0.0245, -5.65],
           [0.0341, -4.92], [0.0237, -6.04], [0.0091, -7.87], [0.0061, -8.32], [0.0114, -7.75], [0.0268, -3.46], [0.0311, 0.62], [0.0152, -7.37],
           [0.0094, -8.51], [0.0077, -7.99], [0.0208, -4.93], [0.0165, -5.5], [0.0133, -8.11], [0.0074, -8.86], [0.0277, -1.72], [0.0066, -8.49],
           [0.011, -7.22], [0.0367, -2.93], [0.0124, -8.45], [0.0552, 8.95], [0.0105, -8.64], [0.0134, -8.13], [0.0118, -8.13], [0.02, -6.24],
           [0.0029, -8.21], [0.0189, -5.73], [0.0071, -8.67], [0.0202, -5.27], [0.0108, -8], [0.011, -8.13], [0.0128, -6.68], [0.0095, -8.48],
           [0.0175, -6.32], [0.0271, -2.97], [0.0083, -8.74], [0.0242, -1.31], [0.0102, -9.85], [0.0127, -6.98], [0.011, -7.7], [0.0228, -5.24],
           [0.0136, -7.27], [0.0145, -7.88], [0.0061, -8.62], [0.0115, -8.38], [0.0159, -6.82], [0.0063, -9.08], [0.0056, -8.71], [0.0072, -8.47],
           [0.017, -6.99], [0.0205, -3.78], [0.0124, -6.94], [0.0025, -8.72], [0.0143, -7.06], [0.0072, -8.14], [0.0028, -8.66], [0.0065, -8.53],
           [0.0256, -4.39], [0.0038, -9.01], [0.0211, -4.97], [0.0169, -6.45], [0.0078, -8.18], [0.0263, -3.99], [0.0269, -1.11], [0.0066, -8.33],
           [0.0297, 5.75], [0.0034, -9.12], [0.0129, -7.19], [0.0061, -8.57], [0.003, -8.95], [0.0117, -7.81], [0.0334, -0.54], [0.0078, -8.7],
           [0.0105, -7.53], [0.0095, -8.08], [0.0085, -8.04], [0.0029, -8.5], [0.0081, -7.89], [0.0128, -7.1], [0.0309, -1.25], [0.0149, -6.7],
           [0.008, -7.94], [0.0158, -7.05], [0.0193, -4.66], [0.0114, -7.68], [0.0322, 0.39], [0.0074, -8.33]]
      - label: "GJ 1128"
        style: points
        points:
          [[0.0742, 24.7]]
---

## What was tested

- **Brightness boundary.** At G = 11.16 the star sits where Gaia switches between two ways of reading out its detectors, which could fake a signal. Each class alone gives a matching acceleration (gain 22 and 7; class 1 alone is weak), and adding a class offset and colour term raises the gain from 25 to 34. Gain is twice the log-likelihood improvement, less a penalty for the extra parameters.
- **Detector halves and telescopes.** Both halves of the detector strips show it. The second telescope carries most of the evidence (gain 18, against 1.4 for the first), though the two agree in direction.
- **Control stars.** The same code ran on 270 quiet, unpaired nearby stars of similar brightness. It also recovers the known planets of GJ 317, GJ 179 and GJ 9066 near their published periods.

## What the companion could be

300,000 random orbits were weighted by the Gaia positions, the 27 Gaia velocities and the Hubble limits. A constant acceleration fixes mass divided by distance squared, so a heavier body farther out fits equally well. Within 10 au every well-fitting orbit is under 13 Jupiter masses. Beyond that, a cold brown dwarf a few arcseconds away is not excluded. The parent's 99.5% and "1 Jupiter mass at 6.9 au" therefore rest on its assumed distribution of masses and distances.

The Skydex search of 1,542 M dwarfs (gaia-dr4-life-m-dwarf-companion-limits, by @lbillings-pixel) had also recovered this acceleration (0.033 and 0.061 mas/yr² east and north) from the same Gaia data.

## Limits

- The Hubble magnitudes were turned into masses approximately (15 to 30 Jupiter masses beyond 3 arcseconds, for an old star). That is the main uncertainty in the percentages.
- No new velocities or images were available. The proposed velocity campaign or a deep infrared image would settle it.
