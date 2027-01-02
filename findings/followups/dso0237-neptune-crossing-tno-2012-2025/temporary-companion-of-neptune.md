---
parent: dso0237-neptune-crossing-tno-2012-2025
id: temporary-companion-of-neptune
title: "DSO0237 is a temporary companion of Neptune, and Catalina saw it again in December 2026"
kind: follow-up
author: Dan (@spulet)
date: "2027-01-02"
summary: >-
  DSO0237 shares Neptune's orbit for now: all 41 versions of its orbit follow a horseshoe path around the Sun with Neptune for at least the next
  10,000 years. Half are gone within about 40,000 years. A second unlinked Catalina track, of 19 December 2026, is the same object.

reproduce:
  command: "mkdir -p out && python3 findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/itf_search.py dso0237 --cache cache --out out && python3 findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/audit.py dso0237 --cache cache --out out && python3 findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/companion.py --cache cache --out out"
  files:
    - path: findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/chart.csv
      label: The numbers in the chart
    - path: findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/audit.py
      label: Fits the orbit, tests it on held-back nights, adds the unlinked detections and runs it forward with controls (3 to 6 minutes)
    - path: findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/itf_search.py
      label: Searches the Minor Planet Center file of unlinked detections (1 minute)
    - path: findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/companion.py
      label: Runs the orbit 100,000 years back and forward next to Neptune
    - path: findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/companion.json
      label: Results of companion.py
    - path: findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/dyn.py
      label: The forward integration
    - path: findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/orbit.py
      label: Orbit fitting code
    - path: findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/common.py
      label: Downloads and starting orbits
    - path: findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/figure.py
      label: Draws the figure and the chart table
    - path: findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/results.json
      label: Every number quoted here
    - path: findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/itf_tracklets.csv
      label: The matching unlinked detections and their misses
  data_inputs: >-
    The finding's own published positions; JPL DE440 planet positions; the Minor Planet Center's file of unlinked detections and its distant-object list (both downloaded 2 January 2027).

images:
  figure: findings/followups/dso0237-neptune-crossing-tno-2012-2025/assets/temporary-companion-of-neptune/figure.webp
  figure_caption: >-
    (a) Angle between DSO0237 and Neptune as seen from the Sun. The object approaches Neptune from one side, turns back, and comes round to the other side.
    (b) Number of the 41 orbits whose size has changed by less than 1.5 au.

evidence:
  - label: New detection
    value: "track C1P54JP (G96 and V06, 19 December 2026, 8 positions) lies 0.4 arcsec from the prediction, whose error is 0.3 arcsec"
  - label: Orbit with both Catalina tracks
    value: "a 30.553 ± 0.003 au, e 0.1468, i 16.935°, 14.8 years, chi-squared 10.9 for 40 degrees of freedom"
  - label: Companion of Neptune
    value: "41 of 41 orbits for the next 10,000 years, 32 of 41 at 20,000 years"
  - label: Long-term orbit
    value: "21 of 41 orbits change by 1.5 au or more within 40,000 years, all 41 within 10 million; 8 leave the Solar System"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/dso0237-neptune-crossing-tno-2012-2025/code/temporary-companion-of-neptune/chart.csv", "x": "thousand_years", "y": ["object_deg", "rw10_deg"]}
    mode: "scatter"
    x_label: "Thousand years from now"
    y_label: "Angle ahead of Neptune (degrees)"
    series:
      - label: "DSO0237"
        style: points
        points:
          [[-20, 301.1], [-19.8, 311.1], [-19.6, 320.4], [-19.4, 328.6], [-19.2, 334.2], [-19, 335.1], [-18.8, 330.6], [-18.6, 322.9],
           [-18.4, 313.8], [-18.2, 304.2], [-18, 294.4], [-17.8, 284.8], [-17.6, 275.3], [-17.4, 266.1], [-17.2, 257.3], [-17, 249],
           [-16.8, 241], [-16.6, 233.5], [-16.4, 226.3], [-16.2, 219.4], [-16, 212.7], [-15.8, 206.2], [-15.6, 199.8], [-15.4, 193.5],
           [-15.2, 187.2], [-15, 180.8], [-14.8, 174.2], [-14.6, 167.5], [-14.4, 160.6], [-14.2, 153.3], [-14, 145.8], [-13.8, 137.9],
           [-13.6, 129.6], [-13.4, 120.9], [-13.2, 111.7], [-13, 102.1], [-12.8, 92.1], [-12.6, 81.7], [-12.4, 70.9], [-12.2, 59.9],
           [-12, 49], [-11.8, 38.3], [-11.6, 28.8], [-11.4, 21.9], [-11.2, 18.6], [-11, 17.7], [-10.8, 17.7], [-10.6, 21.3],
           [-10.4, 29.2], [-10.2, 39.5], [-10, 50.8], [-9.8, 62.4], [-9.6, 73.9], [-9.4, 85.3], [-9.2, 96.5], [-9, 107.4],
           [-8.8, 118], [-8.6, 128.2], [-8.4, 138.2], [-8.2, 147.9], [-8, 157.5], [-7.8, 166.8], [-7.6, 176], [-7.4, 185.3],
           [-7.2, 194.5], [-7, 203.8], [-6.8, 213.2], [-6.6, 222.7], [-6.4, 232.6], [-6.2, 242.8], [-6, 253.3], [-5.8, 264.1],
           [-5.6, 275.3], [-5.4, 286.7], [-5.2, 298.4], [-5, 310], [-4.8, 321.2], [-4.6, 331.3], [-4.4, 338], [-4.2, 335.2],
           [-4, 325.6], [-3.8, 314.2], [-3.6, 302.2], [-3.4, 290.2], [-3.2, 278.4], [-3, 266.7], [-2.8, 255.4], [-2.6, 244.4],
           [-2.4, 233.7], [-2.2, 223.4], [-2, 213.4], [-1.8, 203.6], [-1.6, 194], [-1.4, 184.5], [-1.2, 175.1], [-1, 165.8],
           [-0.8, 156.4], [-0.6, 146.9], [-0.4, 137.2], [-0.2, 127.4], [0, 117.2], [0.2, 106.9], [0.4, 96.2], [0.6, 85.2],
           [0.8, 74], [1, 62.6], [1.2, 51.1], [1.4, 39.8], [1.6, 29.4], [1.8, 21.5], [2, 23.2], [2.2, 32.1],
           [2.4, 43.1], [2.6, 54.9], [2.8, 66.9], [3, 78.7], [3.2, 90.3], [3.4, 101.6], [3.6, 112.6], [3.8, 123.2],
           [4, 133.6], [4.2, 143.6], [4.4, 153.5], [4.6, 163.3], [4.8, 172.8], [5, 182.4], [5.2, 192], [5.4, 201.7],
           [5.6, 211.6], [5.8, 221.6], [6, 231.8], [6.2, 242.3], [6.4, 253.2], [6.6, 264.4], [6.8, 275.8], [7, 287.6],
           [7.2, 299.4], [7.4, 311.3], [7.6, 322.8], [7.8, 332.9], [8, 340.1], [8.2, 342.9], [8.4, 344.2], [8.6, 347.9],
           [8.8, 353.6], [9, 0.1], [9.2, 6.6], [9.4, 12.1], [9.6, 14.6], [9.8, 11.2], [10, 5.4], [10.2, 358.7],
           [10.4, 352.2], [10.6, 347], [10.8, 345.4], [11, 348.5], [11.2, 354.9], [11.4, 2], [11.6, 8.8], [11.8, 14.1],
           [12, 18.5], [12.2, 25.5], [12.4, 35.9], [12.6, 47.8], [12.8, 60.2], [13, 72.6], [13.2, 84.8], [13.4, 96.9],
           [13.6, 108.7], [13.8, 120.1], [14, 131.1], [14.2, 141.7], [14.4, 152], [14.6, 162.1], [14.8, 172], [15, 181.6],
           [15.2, 191.3], [15.4, 201.2], [15.6, 211.2], [15.8, 221.4], [16, 231.9], [16.2, 242.7], [16.4, 254], [16.6, 265.6],
           [16.8, 277.5], [17, 289.7], [17.2, 302.2], [17.4, 314.7], [17.6, 326.5], [17.8, 336], [18, 335.9], [18.2, 324.2],
           [18.4, 310.8], [18.6, 296.9], [18.8, 282.9], [19, 269], [19.2, 255.4], [19.4, 241.9], [19.6, 228.7], [19.8, 215.7],
           [20, 202.9]]
      - label: "2007 RW10"
        style: points
        points:
          [[-20, 338.9], [-19.8, 344], [-19.6, 349.5], [-19.4, 355.1], [-19.2, 0.6], [-19, 5.9], [-18.8, 11], [-18.6, 15.8],
           [-18.4, 20.4], [-18.2, 24.3], [-18, 26.9], [-17.8, 27.9], [-17.6, 26.9], [-17.4, 23.9], [-17.2, 19.6], [-17, 14.9],
           [-16.8, 10.5], [-16.6, 6.4], [-16.4, 2.7], [-16.2, 359.1], [-16, 355.8], [-15.8, 352.5], [-15.6, 349.5], [-15.4, 346.7],
           [-15.2, 343.9], [-15, 341.4], [-14.8, 339.1], [-14.6, 337.2], [-14.4, 335.6], [-14.2, 334.3], [-14, 333.2], [-13.8, 332.4],
           [-13.6, 331.9], [-13.4, 331.6], [-13.2, 331.6], [-13, 331.7], [-12.8, 332.2], [-12.6, 332.9], [-12.4, 333.7], [-12.2, 334.4],
           [-12, 335], [-11.8, 336.2], [-11.6, 338.4], [-11.4, 341.4], [-11.2, 344.7], [-11, 348.4], [-10.8, 352.2], [-10.6, 356],
           [-10.4, 359.8], [-10.2, 3.6], [-10, 7.5], [-9.8, 11.3], [-9.6, 14.9], [-9.4, 18], [-9.2, 20.3], [-9, 21.5],
           [-8.8, 21.8], [-8.6, 21.7], [-8.4, 21.4], [-8.2, 20.5], [-8, 19.1], [-7.8, 16.9], [-7.6, 14], [-7.4, 10.7],
           [-7.2, 6.9], [-7, 2.7], [-6.8, 358.3], [-6.6, 353.7], [-6.4, 349.1], [-6.2, 344.8], [-6, 340.7], [-5.8, 337.2],
           [-5.6, 334.3], [-5.4, 332.3], [-5.2, 331], [-5, 330.3], [-4.8, 330.2], [-4.6, 330.5], [-4.4, 331.7], [-4.2, 333.4],
           [-4, 335.7], [-3.8, 338.3], [-3.6, 341.4], [-3.4, 345.6], [-3.2, 350.5], [-3, 355.5], [-2.8, 0.5], [-2.6, 5.2],
           [-2.4, 9.8], [-2.2, 14], [-2, 17.9], [-1.8, 21.4], [-1.6, 24.3], [-1.4, 26.4], [-1.2, 27.2], [-1, 26.6],
           [-0.8, 24.5], [-0.6, 21.3], [-0.4, 17.4], [-0.2, 13.3], [0, 9.6], [0.2, 6], [0.4, 2.7], [0.6, 359.5],
           [0.8, 356.4], [1, 353.3], [1.2, 350.4], [1.4, 347.7], [1.6, 345], [1.8, 342.6], [2, 340.5], [2.2, 339],
           [2.4, 338], [2.6, 337.8], [2.8, 338.3], [3, 339.8], [3.2, 342.2], [3.4, 345.2], [3.6, 348.7], [3.8, 352.5],
           [4, 356.2], [4.2, 359.8], [4.4, 3.7], [4.6, 7.8], [4.8, 11.9], [5, 15.7], [5.2, 18.9], [5.4, 21.3],
           [5.6, 23.1], [5.8, 24.2], [6, 24.5], [6.2, 24.1], [6.4, 23], [6.6, 21.3], [6.8, 19.2], [7, 16.5],
           [7.2, 13.4], [7.4, 9.8], [7.6, 5.9], [7.8, 1.5], [8, 356.8], [8.2, 351.8], [8.4, 346.6], [8.6, 341.6],
           [8.8, 337.1], [9, 333.6], [9.2, 331.7], [9.4, 331.6], [9.6, 333.7], [9.8, 336.9], [10, 340.9], [10.2, 345.4],
           [10.4, 350.1], [10.6, 355.2], [10.8, 0.3], [11, 5.6], [11.2, 10.9], [11.4, 16], [11.6, 20.5], [11.8, 24.1],
           [12, 27], [12.2, 29.8], [12.4, 32.3], [12.6, 34.9], [12.8, 37.9], [13, 41.6], [13.2, 46], [13.4, 51],
           [13.6, 56.5], [13.8, 62.4], [14, 68.5], [14.2, 74.6], [14.4, 80.4], [14.6, 85.6], [14.8, 90.5], [15, 95.4],
           [15.2, 100.1], [15.4, 104.5], [15.6, 108.5], [15.8, 112], [16, 115.2], [16.2, 118.2], [16.4, 120.9], [16.6, 123.5],
           [16.8, 126], [17, 128.4], [17.2, 130.4], [17.4, 132.1], [17.6, 133.1], [17.8, 133.6], [18, 134.1], [18.2, 134.6],
           [18.4, 135], [18.6, 135.2], [18.8, 135.1], [19, 134.6], [19.2, 133.6], [19.4, 132.2], [19.6, 130.4], [19.8, 128.3],
           [20, 125.9]]
---

The finding says: "The lap of 169 years is close to Neptune's 165, but whether the two orbits are linked was not tested." We tested it. They are linked, for a while.

**Another detection.** We fitted the 7 published positions with our own N-body code and get the same orbit (a 30.557 ± 0.015 au). We then compared all 8.9 million lines from 2000 to 2026 in the Minor Planet Center's file of unlinked detections with the predicted path. Two tracks match in place and motion:

| Track | Date | Positions | Mean miss E, N (arcsec) | Prediction error (arcsec) |
|---|---|---:|---:|---:|
| C1M6NGP (known to the finding) | 22 Dec 2025 | 8 | -0.08, -0.01 | 0.5 |
| C1P54JP (new here) | 19 Dec 2026 | 8 | -0.16, +0.42 | 0.3 |

Both come from the Catalina Sky Survey, and credit for them belongs to its observers. With the new track left out, all the others together predict it to within 0.2 arcsec. With both, the arc is 14.8 years and the error of the semi-major axis falls from 0.015 to 0.003 au.

**Linked to Neptune now.** We ran the best orbit and 40 variations drawn from the fit's errors, with the Sun and the four giant planets. DSO0237 is now 117° ahead of Neptune. Neptune catches up, and in about 2,000 years the gap is down to about 20°. Neptune's pull then moves the object from a 30.6 au orbit to a slightly smaller and faster one of 29.5 au, so the gap opens again, and it goes round to the other side. Seen from Neptune this path is a horseshoe. In most versions the object also stays near Neptune's direction for some thousand years, about 10,000 years from now.

| Time from now | Versions still tied to Neptune |
|---|---:|
| 10,000 years | 41 of 41 |
| 20,000 years | 32 of 41 |
| 50,000 years | 12 of 41 |

Going back, 40 of 41 were already tied 10,000 years ago and 12 of 41 50,000 years ago. The median is about 27,000 years each way. Simulations by [Alexandersen et al. 2021](https://arxiv.org/abs/2110.09627) give a median of 46,000 years for objects that Neptune catches for a time, and about half of them move on horseshoes.

**Then it leaves.** Half the versions change by 1.5 au or more within 40,000 years, and all do within 10 million. Eight of 41 are thrown out of the Solar System. So this is a passing visitor and not a stable Trojan.

**Checks.** The same code keeps the Trojan 2001 QR322 tied to Neptune for the full 10 million years. It keeps 2007 RW10 beside Neptune from 22,000 years ago to 15,000 years ahead; [de la Fuente Marcos 2012](https://arxiv.org/abs/1209.1577) gives about 12,500 years each way. Half the time step gives the same path for the next 10,000 years. We moved 10,792 objects on the Minor Planet Center's distant list to the first and last dates, and none comes within 5 degrees on both.

**Limits.** The times are statistics: near Neptune tiny errors grow fast, so no single path can be trusted beyond about 15,000 years. We used the published positions and did not measure the images again. The link of C1P54JP has not been sent to the Minor Planet Center.
