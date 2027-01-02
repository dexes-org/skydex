---
parent: tess-hd-86976-rapid-oscillation
id: six-sector-repeat-and-source
title: "The 1170 µHz signal repeats in four more TESS sectors, but not as one steady oscillation"
kind: follow-up
author: Dan (@spulet)
date: "2027-01-02"
summary: >-
  Sectors 62, 63, 89 and 90, not used in the finding, all show the 1170 µHz signal at a similar strength. One steady
  sinusoid does not fit all six sectors. The pixels agree with HD 86976; four faint neighbors remain possible.

reproduce:
  command: "python3 findings/followups/tess-hd-86976-rapid-oscillation/code/six-sector-repeat-and-source/hd86976_audit.py --cache cache --out out"
  files:
    - path: findings/followups/tess-hd-86976-rapid-oscillation/code/six-sector-repeat-and-source/sectors.csv
      label: The numbers in the chart
    - path: findings/followups/tess-hd-86976-rapid-oscillation/code/six-sector-repeat-and-source/hd86976_audit.py
      label: Downloads the public data, runs every test and draws the figure (about 1 min plus downloads)
    - path: findings/followups/tess-hd-86976-rapid-oscillation/code/six-sector-repeat-and-source/results.json
      label: Every number quoted here
  data_inputs: >-
    MAST, TIC 286760054: SPOC 120 s light curves (sectors 36, 99), TESS-SPOC 200 s (62, 63), QLP 200 s (62, 63, 89,
    90) and TESScut 11 x 11 pixel cutouts (62, 63, 89, 90, 99). Gaia neighbor list from the parent finding.

images:
  figure: findings/followups/tess-hd-86976-rapid-oscillation/assets/six-sector-repeat-and-source/figure.webp
  figure_caption: >-
    (a) Spectra of the six sectors; orange marks the new ones. (b) Fitted frequency; the band is the best shared value.
    (c) Measured position of the signal, with HD 86976 at the centre. Small gray stars inside the contours would need
    to vary by more than 100%.

evidence:
  - label: Four new sectors
    value: "21-31 ppm at 1170.00-1170.10 µHz; at most 2 of 478 control windows are as high in any of them"
  - label: All six sectors
    value: "1170.086 (1170.068-1170.102) µHz, 32.1 ± 2.3 ppm; amplitude steady (χ² = 3.4 for 5 dof)"
  - label: One steady sinusoid
    value: "Fails: fit worse by Δχ² = 66; 200 simulated steady signals give 9.5 typically and 26 at most"
  - label: Signal position
    value: "5 ± 8\" east, 14 ± 9\" south of HD 86976 (χ² = 3.4 for 2 dof, so consistent with it)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tess-hd-86976-rapid-oscillation/code/six-sector-repeat-and-source/sectors.csv", "x": "year", "y": ["f_uHz"], "err": "f_err"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Frequency (µHz)"
    series:
      - label: "Fitted frequency"
        style: points
        points:
          [[2021.217, 1170.066, 0.035], [2023.155, 1170.036, 0.047], [2023.223, 1169.996, 0.053], [2025.154, 1170.04, 0.051], [2025.234, 1170.092, 0.037], [2026.052, 1170.168, 0.03]]
---

The finding rests on sectors 36 and 99. TESS also observed HD 86976 in sectors 62, 63, 89 and 90, in full-frame images only. We used those four as a fresh test.

**Does it repeat? Yes.** The rule was fixed before we opened the new data: the highest peak within 0.35 µHz of 1170.1 µHz must be beaten by fewer than 1% of equal windows elsewhere between 1000 and 1340 µHz. All four sectors pass, in both pipelines where two exist. The weakest case is sector 62 in the TESS-SPOC light curve (21 ppm, 2 of 478 windows as high); QLP gives 28 ppm for the same sector. Added over six sectors, the signal improves the fit by χ² = 182. The highest value elsewhere in the band is 37.

**Is it one steady oscillation? No.** The amplitude is steady, but a single frequency and phase cannot follow all six sectors. The loss is Δχ² = 66, against 26 at most in 200 simulated steady signals. The two pipelines agree on the phase to 0.02 cycles, so pipeline timing is not the cause. Changing phase or frequency is known in rapidly oscillating Ap stars, but six visits cannot say how this one changes. We see no rotational sidelobes at the 3.98 d period above about 10 ppm.

**Which star?** We fitted the star's own image and its gradients to the signal in each pixel, with errors from 332 other frequencies. HD 86976 fits. Of 42 Gaia neighbors within the parent's list, 38 are excluded at 99% by position, or would have to vary by more than 100%. Four remain:

| Gaia DR4 neighbor | G | Distance | Semi-amplitude needed |
|---|---:|---:|---:|
| 5418903273219242624 | 18.70 | 1.7" | 43% |
| 5418903273219246208 | 17.78 | 8.2" | 18% |
| 5418903268920557696 | 18.03 | 24.6" | 23% |
| 5418903200201081088 | 16.93 | 40.4" | 8% |

Variations that large every 14 minutes would be unusual, so HD 86976 is much the likelier source. The 1.7" neighbor cannot be separated with TESS.

**Limits.** The position errors assume noise near 1170 µHz behaves like noise at nearby frequencies. The 200 s exposures dull the signal by 9%, which we corrected. The TARS light curves are about twice as noisy and show the peak clearly in only two of the four sectors. This supports the pulsation candidate but does not prove it. Time-resolved spectroscopy is still the deciding test.
