---
parent: shcg009-subaru-decam-detached-tno
id: which-nights-decide-the-class
title: "SHCG009: the orbit survives without the 2022 detection, but not without February 2020 as well"
kind: follow-up
author: Dan (@spulet)
date: "2027-01-02"
summary: >-
  The 2022 detection, the page's stated weak point, is not needed for the orbit or the class: without it a is 61.40 ± 0.05 au
  and all 41 orbits stay stable. Without 2022 and February 2020 together, the class can't be settled.

reproduce:
  command: "python3 findings/followups/shcg009-subaru-decam-detached-tno/code/which-nights-decide-the-class/audit.py shcg009 --cache cache --out out"
  files:
    - path: findings/followups/shcg009-subaru-decam-detached-tno/code/which-nights-decide-the-class/chart.csv
      label: The numbers in the chart
    - path: findings/followups/shcg009-subaru-decam-detached-tno/code/which-nights-decide-the-class/audit.py
      label: Fits the orbit, tests it on held-back nights and runs it forward with controls (about 3 minutes)
    - path: findings/followups/shcg009-subaru-decam-detached-tno/code/which-nights-decide-the-class/dyn.py
      label: The 10 million year integration
    - path: findings/followups/shcg009-subaru-decam-detached-tno/code/which-nights-decide-the-class/orbit.py
      label: Orbit fitting code
    - path: findings/followups/shcg009-subaru-decam-detached-tno/code/which-nights-decide-the-class/figure.py
      label: Draws the figure and the chart table
    - path: findings/followups/shcg009-subaru-decam-detached-tno/code/which-nights-decide-the-class/results.json
      label: Every number quoted here
  data_inputs: >-
    The finding's own published positions; JPL DE440 planet positions; the Minor Planet Center distant-object list (downloaded 2 January 2027).

images:
  figure: findings/followups/shcg009-subaru-decam-detached-tno/assets/which-nights-decide-the-class/figure.webp
  figure_caption: >-
    (a) Distance between each measured position and the place predicted from all the other nights. (b) Change in the size of the orbit over
    10 million years, for 41 versions of each fit: all nights, without 2022, and without both February 2020 and 2022.

evidence:
  - label: Independent orbit, all nights
    value: "a 61.365 ± 0.025 au, e 0.4062, i 11.944°, q 36.44 au, chi-squared 39.6 for 28 degrees of freedom; same as the finding"
  - label: Without the 2022 night
    value: "a 61.40 ± 0.05 au; 41 of 41 orbits change by less than 1 au in 10 million years"
  - label: Without February 2020 and 2022
    value: "a is 74 au with an error far larger than that; 11 of 41 orbits stay within 1.5 au"
  - label: 2022 against the prediction from 2019 and 2020
    value: "miss 0.59 arcsec, chi-squared 4.4 for 2 numbers (11% chance)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/shcg009-subaru-decam-detached-tno/code/which-nights-decide-the-class/chart.csv", "x": "a_start_au", "y": ["a_change_au"], "by": "fit", "log": "xy"}
    mode: "scatter"
    x_label: "Semi-major axis today (au)"
    y_label: "Change in semi-major axis (au)"
    x_log: true
    y_log: true
    series:
      - label: "Without February 2020 and 2022"
        style: points
        points:
          [[74.19, 16.646], [70.28, 10.664], [66.18, 3.351], [65.01, 1.932], [75.65, 44.669], [844.77, 315.73], [63.47, 1.858], [64.84, 2.727],
           [63.21, 1.965], [67.44, 5.602], [64.13, 3.245], [77.22, 7.734], [65.83, 0.504], [75.66, 12.243], [67.05, 1.344], [62.4, 0.408],
           [61.49, 0.358], [96.73, 104.559], [69.38, 2.597], [84.13, 0.696], [93.72, 12.593], [66.92, 0.812], [71.34, 10.4], [64.57, 2.819],
           [62.73, 0.414], [90.38, 63.51], [68.15, 6.509], [62.65, 0.294], [65.25, 0.276], [97.63, 45.617], [68.75, 6.775], [72.21, 11.39],
           [80.9, 35.521], [61.54, 0.337], [177.6, 46.681], [66.58, 6.415], [66.72, 3.397], [61.59, 0.239], [79.98, 9.926], [225.01, 126.44],
           [89.09, 25.96]]
      - label: "Without 2022"
        style: points
        points:
          [[61.4, 0.441], [61.47, 0.788], [61.39, 0.477], [61.4, 0.627], [61.43, 0.292], [61.37, 0.479], [61.39, 0.365], [61.45, 0.385],
           [61.34, 0.388], [61.37, 0.366], [61.34, 0.352], [61.45, 0.769], [61.39, 0.335], [61.45, 0.333], [61.4, 0.402], [61.33, 0.352],
           [61.33, 0.481], [61.42, 0.397], [61.39, 0.424], [61.35, 0.214], [61.36, 0.347], [61.36, 0.373], [61.45, 0.313], [61.38, 0.312],
           [61.38, 0.489], [61.4, 0.366], [61.45, 0.344], [61.49, 0.587], [61.42, 0.693], [61.42, 0.666], [61.4, 0.676], [61.44, 0.383],
           [61.37, 0.37], [61.39, 0.348], [61.43, 0.437], [61.41, 0.299], [61.35, 0.514], [61.44, 0.647], [61.31, 0.368], [61.38, 0.65],
           [61.33, 0.531]]
      - label: "All nights"
        style: points
        points:
          [[61.37, 0.649], [61.4, 0.607], [61.35, 0.729], [61.37, 0.254], [61.37, 0.328], [61.33, 0.483], [61.36, 0.678], [61.38, 0.374],
           [61.33, 0.459], [61.36, 0.458], [61.34, 0.378], [61.38, 0.493], [61.36, 0.499], [61.4, 0.883], [61.37, 0.539], [61.32, 0.444],
           [61.34, 0.522], [61.37, 0.382], [61.35, 0.47], [61.34, 0.37], [61.35, 0.414], [61.34, 0.545], [61.39, 0.694], [61.36, 0.397],
           [61.35, 0.283], [61.36, 0.648], [61.38, 0.396], [61.41, 0.409], [61.38, 0.398], [61.38, 0.511], [61.37, 0.492], [61.39, 0.576],
           [61.34, 0.352], [61.36, 0.367], [61.36, 0.646], [61.37, 0.326], [61.34, 0.427], [61.4, 0.482], [61.31, 0.864], [61.36, 0.415],
           [61.33, 0.393]]
---

The finding calls SHCG009 a candidate and lists its own weak points: the last two years of the arc rest on one 5.0σ position of 10 March 2022, and the object was brighter than expected that night. We asked what depends on that night.

**Orbit.** We fitted the 17 published positions with our own N-body code, which uses the JPL DE440 planets, and get the same orbit. We then removed nights and fitted again:

| Positions used | Semi-major axis (au) | Orbits that change by less than 1.5 au in 10 million years |
|---|---:|---:|
| All seven nights | 61.365 ± 0.025 | 41 of 41 |
| Without 10 March 2022 | 61.40 ± 0.05 | 41 of 41 |
| Without 25 February 2020 | 61.41 ± 0.10 | not run |
| Without 1 January 2020 | 61.36 ± 0.03 | not run |
| Without 25 February 2020 and 10 March 2022 | 74, not constrained | 11 of 41 |

**What it means.** The 2022 position is a check on the orbit, not its foundation. Without it, the orbit, the closest distance to the Sun (36.4 au) and the stable class all stay the same. The 2019 and 2020 nights predict the 2022 place to 0.4 arcsec, and the measured position is 0.59 arcsec away. That is a fair match but not a tight one (11% chance).

Any two of the three late nights are enough. Without February 2020 the error grows to 0.10 au, and the remaining nights still predict the February place to 0.2 arcsec. If both February 2020 (5.3σ) and March 2022 (5.0σ) were false, the class would be open: most test orbits would then scatter. So the class rests on two independent detections near 5σ, either of which is enough.

**A small warning.** Chi-squared is 39.6 for 28 degrees of freedom (7% chance), so the position errors may be slightly too small. Scaling them by 1.2 would widen the errors above by the same factor.

**No lasting resonance.** Among Neptune's resonances up to order 12, the closest to this orbit is 17:6, and none of the 41 orbits from all nights is locked in it at any time. This agrees with the finding.

**Known objects.** We moved 10,792 objects on the Minor Planet Center's distant list to the first and last dates. None comes within 1.4 degrees on both.

**Limits.** We used the published positions and did not look at the images again, so this does not test whether each faint detection is real. The fit without both nights is so loose that its 41 test orbits only sketch the range. The new image the finding asks for (15 February 2027) is still the decisive test.
