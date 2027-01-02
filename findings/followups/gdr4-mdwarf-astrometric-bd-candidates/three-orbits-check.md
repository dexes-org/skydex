---
parent: gdr4-mdwarf-astrometric-bd-candidates
id: three-orbits-check
title: "All three wobbles recovered from raw Gaia data; the 953-day companion looks more like a twin star"
kind: follow-up
author: "Kristof (@Kr1tya3), AI-assisted"
date: "2027-01-02"
summary: "An independent reduction recovers all three orbits. Nothing as strong appears at under 400 days in 653 distant stars with clean images. The 953-day star is too bright for its type and its Gaia spectra fit a twin better than one star."
evidence:
  - label: Periods, own reduction
    value: "123.9, 154.4 and 984 days (parent: 124.0, 153.3, 952.8)"
  - label: Distant stars with clean images, best period under 400 days
    value: "0 of 329 match the 124-day signal; 0 of 324 match the 153-day signal"
  - label: Distant stars beside the 953-day star, clean images
    value: "8 of 141 show a signal as strong, all at periods over 400 days; 0 of 326 Magellanic Cloud stars do"
  - label: 124-day mass range
    value: "19 to 37 Jupiter masses for eccentricity 0 to 0.8, which fit almost equally well"
  - label: 953-day star, brightness
    value: "0.56 mag above the median of 886 stars of the same colour and metallicity"
  - label: 953-day star, 23 Gaia spectra
    value: "A twin on the sky orbit fits better than one star by 9.5 to 13.2 in chi-square; equal broadening at every date gives 9.7"
reproduce:
  command: "python3 findings/followups/gdr4-mdwarf-astrometric-bd-candidates/code/three-orbits-check/audit.py"
  files:
    - path: findings/followups/gdr4-mdwarf-astrometric-bd-candidates/code/three-orbits-check/period_gain.csv
      label: The numbers in the chart
    - path: findings/followups/gdr4-mdwarf-astrometric-bd-candidates/code/three-orbits-check/audit.py
      label: Refits the orbits on a grid and repeats the comparisons (needs numpy)
    - path: findings/followups/gdr4-mdwarf-astrometric-bd-candidates/code/three-orbits-check/transits.csv
      label: Gaia DR4 positions of the three stars, one per passage
    - path: findings/followups/gdr4-mdwarf-astrometric-bd-candidates/code/three-orbits-check/comparison_stars.csv
      label: The same search on 941 distant stars beside them and 326 Magellanic Cloud stars
    - path: findings/followups/gdr4-mdwarf-astrometric-bd-candidates/code/three-orbits-check/same_colour_metallicity.csv
      label: SDSS-V stars with the colour and metallicity of the 953-day star
    - path: findings/followups/gdr4-mdwarf-astrometric-bd-candidates/code/three-orbits-check/twin_lines.py
      label: Tests the 953-day star's spectra for a twin (needs numpy)
    - path: findings/followups/gdr4-mdwarf-astrometric-bd-candidates/code/three-orbits-check/spectra_953.csv
      label: Its 23 Gaia DR4 spectra and a single-star template
    - path: findings/followups/gdr4-mdwarf-astrometric-bd-candidates/code/three-orbits-check/predicted_line_split.csv
      label: Line separation in km/s that an equal twin would show at each date
    - path: findings/followups/gdr4-mdwarf-astrometric-bd-candidates/code/three-orbits-check/twin_line_comparison.csv
      label: The same test on 24 similar stars, as observed and with a twin added
  data_inputs: "Gaia DR4 EpochAstrometryGoldenSample and GaiaSource; Gaia DR4 EPOCH_SPECTRUM_RVS, EPOCH_PARAMETERS_RVS_SINGLE and MEAN_SPECTRUM_RVS; SDSS DR20 slam_boss_star"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gdr4-mdwarf-astrometric-bd-candidates/code/three-orbits-check/period_gain.csv", "x": "period_d", "y": ["gain_2dlnL"], "by": "group", "log": "x"}
    mode: "scatter"
    x_label: "Best period (days)"
    y_label: "Improvement over a single star (2 x log-likelihood)"
    x_log: true
    series:
      - label: "distant comparison star"
        style: points
        points:
          [[15.8, 14.3], [32.6, 15.8], [31.9, 11.8], [10.8, 16.2], [14.9, 12.8], [402.5, 15.2], [13.8, 21.2], [16.7, 14.3],
           [14.4, 14.6], [11.2, 17.2], [15, 18.3], [41.6, 11.3], [26.9, 19.2], [52.1, 39.1], [11.1, 16.2], [33.2, 11.9],
           [49.5, 12.2], [20.5, 12], [98, 23.1], [50.1, 9.6], [10.5, 13.8], [25.2, 12.3], [19.4, 13.1], [27.3, 12.8],
           [794.4, 20.8], [14.6, 22.7], [837.1, 64], [425.3, 23.7], [11.4, 20.4], [12.1, 24.3], [10.3, 14.2], [10.6, 11.8],
           [13.5, 19.3], [14.5, 21.7], [23.3, 17.1], [85.7, 19.6], [11.1, 18.2], [149.1, 14.6], [37.2, 18], [26.8, 15.9],
           [49.2, 13.6], [960.6, 60.8], [79.7, 18.4], [13.8, 25.5], [12.7, 11.7], [13.2, 14], [267.8, 9], [41.8, 10.1],
           [121.4, 17.3], [19, 11.8], [23.5, 9.9], [11.2, 8], [11.8, 12.1], [20.4, 11.7], [55.1, 28.4], [17, 15.9],
           [39, 18.6], [33.4, 16.9], [17.4, 17.7], [10.7, 13], [93.6, 28.9], [10.2, 16.8], [117.6, 16.1], [28.1, 14.7],
           [10.2, 7.8], [30.3, 26.2], [13, 8.3], [60.4, 7.4], [10.5, 15], [11.3, 25], [111.2, 31.1], [13.4, 14.7],
           [14.1, 21.6], [13.8, 12.5], [10.9, 27.4], [14.9, 20.1], [684.3, 78.8], [11, 7.6], [42.1, 34.4], [30.7, 8.1],
           [87.1, 28], [42.6, 20], [122.3, 10.5], [482, 36.7], [69.1, 14.3], [32.5, 14.8], [13.2, 21.6], [52.3, 20.7],
           [27.6, 11.5], [10.9, 13.8], [21.1, 10], [10.4, 13], [41.5, 9.1], [10.3, 21.7], [10.8, 13.6], [38.4, 9.9],
           [17.8, 21.7], [83.2, 23], [22.9, 20.4], [12.6, 14.3], [15.3, 21.2], [19.3, 18.6], [10.2, 25.3], [12, 6.5],
           [24.7, 21.2], [10.4, 19.7], [10.9, 9.2], [16.1, 14.3], [28.5, 17.4], [115.8, 13.8], [13.7, 6.9], [22.4, 9.6],
           [24.5, 31], [58.6, 10.8], [1106.9, 61.7], [54, 11.1], [23.9, 13.9], [54.4, 16.6], [14.5, 14.9], [27.6, 11.4],
           [19.7, 11.2], [14.6, 17.1], [10.7, 20.2], [1936.6, 45], [12.8, 17.7], [115.9, 15.4], [62.8, 22.2], [31.8, 12.2],
           [13.1, 17.9], [26.7, 19.5], [21.3, 12.9], [14.7, 14.3], [11.2, 10.8], [20.8, 17], [46.5, 15.5], [11.7, 14.9],
           [14.8, 18.3], [984.7, 24.1], [11.1, 6.5], [16.7, 19.1], [10.9, 13.6], [14.3, 16.7], [27, 17.9], [23.3, 19.7],
           [10.9, 20], [19, 10.9], [21, 15.7], [12.3, 11.8], [20.1, 26], [301.4, 16.3], [31.4, 18.5], [806.1, 67.5],
           [18.4, 18.2], [18.6, 12.7], [12.9, 23.5], [32.1, 17.7], [23.7, 11.6], [10.5, 21.6], [14.4, 16.9], [83.4, 16.1],
           [14.8, 22.9], [12.7, 19.4], [14.1, 19.8], [14.8, 18.8], [53.1, 14.8], [15.5, 21], [17.1, 21.3], [11.5, 8.8],
           [11.3, 14.9], [23.3, 13.1], [63.9, 13.7], [36.1, 12.8], [46.2, 16.5], [1005.2, 55.5], [153.7, 12.8], [731, 53.5],
           [15.2, 18.5], [36.9, 22.7], [13.3, 16.5], [13.7, 5.7], [19.8, 14.1], [397.9, 10.3], [20, 18.1], [13.3, 20.6],
           [18.9, 12.5], [10.4, 12.8], [202.2, 17.6], [20.9, 10.1], [13, 16.4], [12.5, 19.2], [25.8, 20.4], [24.9, 13.9],
           [20.7, 7.9], [796.2, 27.7], [30.5, 13.4], [46.1, 7], [125.5, 26.3], [72.7, 35.5], [12.6, 15.8], [10.2, 11.2],
           [12.7, 19.7], [10.3, 11.6], [40.2, 10.1], [19.7, 19.8], [23.1, 22.5], [48, 7.6], [92.8, 11.7], [13.1, 20.7],
           [14.8, 13.5], [25.5, 26.2], [15.3, 15.3], [1404.9, 101.4], [26.2, 24.4], [58.3, 15.6], [26.3, 13.7], [64.1, 12.8],
           [46.9, 7.3], [13.2, 18.8], [12.2, 17.3], [28.6, 17.4], [10.2, 16.5], [139.2, 21.2], [1318.1, 55.6], [10.5, 22.2],
           [37.1, 9.2], [24.2, 14.2], [342.9, 17.9], [28.7, 8.1], [11.8, 16.4], [81.7, 18.2], [19.6, 7], [26.6, 12.4],
           [65.3, 13.4], [29.6, 18], [12.6, 18.3], [18.6, 13], [22.9, 14.7], [29, 12.4], [679.3, 23.6], [11.8, 13],
           [46.2, 14.2], [23.1, 16.8], [10.2, 17.8], [932.5, 39], [264.6, 25.9], [10, 9.2], [18, 33.8], [10.6, 23.9],
           [20.4, 13.3], [11.1, 16], [10.8, 12.4], [1542.7, 81.3], [29.2, 10.9], [10.4, 23.6], [30.1, 16.8], [74.5, 11.4],
           [25, 15.3], [16.8, 21.8], [82.7, 13.8], [106.2, 11.2], [54.6, 18.1], [55, 15.9], [20.5, 11.4], [10.9, 15.5],
           [21.3, 9.1], [12.8, 12.3], [35.6, 18.4], [15.4, 21.8], [13.1, 40.9], [15.6, 11.8], [12.2, 10.4], [70.2, 21.7],
           [10.6, 21.4], [948.5, 37.1], [21.7, 22.3], [27.5, 30.7], [18, 15.1], [23.4, 17.2], [74.6, 15.3], [26, 13.9],
           [15.8, 23.8], [134.5, 6.7], [85.4, 6.8], [15.7, 19.4], [12.3, 17.5], [56.7, 14.1], [57.6, 9.9], [39.8, 21],
           [10.6, 28.1], [30.7, 19.9], [359.4, 17.4], [1080.6, 68.6], [12.7, 17.5], [10.1, 10.2], [23.5, 9.5], [10.8, 9.7],
           [17.2, 22.4], [10.7, 18.5], [11.7, 11.2], [16.6, 16.4], [38.9, 15], [15.4, 13.9], [14.9, 14.2], [16.5, 14],
           [48.4, 10.4], [77.2, 22.9], [588.8, 15.1], [26.1, 22], [29.1, 9.3], [35.5, 13.8], [10.1, 12], [20.7, 15],
           [50.2, 15.4], [33.9, 37.2], [49.2, 16.8], [10.3, 32.1], [22.1, 14], [23.7, 32.7], [24.6, 12.1], [42.7, 12.7],
           [1460.6, 29], [14.3, 12.8], [38.7, 21.5], [41.5, 9], [24.8, 41.4], [17.6, 10.4], [17.8, 11.8], [17.1, 13.3],
           [10.4, 8.5], [13.5, 12.3], [10.4, 12.8], [14.8, 15.2], [1128.6, 81.9], [75.2, 9.2], [12.3, 16.3], [28.2, 8.7],
           [11.6, 13.5], [17.6, 24.9], [35, 16.6], [14.3, 24.5], [16.6, 12.5], [40.8, 12.7], [53.2, 11.4], [17.6, 13.9],
           [12.1, 15.5], [11.1, 13.1], [91.5, 17.6], [11.4, 7.2], [20.7, 20.8], [10.7, 10.4], [13.9, 16.4], [14.7, 23],
           [770.9, 63.4], [10.9, 18.7], [154.1, 17.9], [13.3, 14.2], [16.4, 21.1], [94.9, 15.3], [10, 11.6], [12.2, 19.4],
           [11.5, 17.8], [12.9, 18.3], [10.6, 20.9], [11.1, 16.1], [85.7, 27.1], [62.3, 15.5], [54.8, 14.2], [38, 19.5],
           [981.4, 136.7], [11, 9.5], [13.7, 24.1], [10.4, 15.3], [25.7, 25.7], [21, 21], [15.1, 12.4], [23.4, 18.6],
           [107.5, 19.2], [49.7, 19.1], [12.3, 21.8], [16.5, 13], [11.6, 19.5], [62.2, 30.7], [20, 19.5], [12.6, 20.7],
           [19.1, 34.5], [16.8, 20.6], [16.2, 24.1], [10.4, 13.3], [146.1, 13.3], [49.9, 14.3], [25.1, 25.9], [120.5, 21.6],
           [18.1, 18.5], [21.1, 19.8], [14, 21.6], [14.8, 13.8], [12.4, 27.6], [33, 20.5], [2115.8, 214.5], [29.9, 20.4],
           [33.5, 20.7], [14.3, 10.7], [14.3, 23.5], [11.1, 23], [58.3, 16.9], [13.2, 10.8], [19.3, 8.3], [11.1, 23.3],
           [33.5, 12.6], [23.4, 20], [30.8, 20.9], [44.5, 19], [95.7, 18.2], [29.8, 16.4], [78.7, 20], [908.8, 38.8],
           [15.2, 14.6], [26.4, 14.4], [13.9, 18.1], [60, 14.5], [21.2, 12.3], [10.4, 19.8], [20, 23.1], [12.1, 13.6],
           [355.7, 22.1], [24.7, 18.3], [25.4, 18.3], [15.5, 17.3], [10.6, 10.5], [20.7, 14.3], [105, 13.8], [11, 15.9],
           [12, 19.4], [10.8, 10.1], [19.1, 17.4], [48, 17.1], [42, 20.3], [45.4, 23.5], [12.1, 17.9], [11.5, 23.1],
           [10.4, 19.9], [108.6, 11.7], [371.6, 15.3], [23.8, 22.6], [10.1, 19.8], [26.2, 14.4], [14.5, 22.7], [1035.4, 127],
           [14, 21.3], [96.4, 12.3], [11.4, 18.5], [24.1, 17.7], [58.5, 14.1], [10.1, 20.7], [12.7, 19.2], [17.9, 15],
           [10.9, 13.7], [10.5, 19.9], [73.3, 22.6], [178.6, 71.5], [256, 13.4], [46.1, 59.5], [42.3, 15.5], [11.9, 13.1],
           [10.5, 13.2], [24.8, 13.8], [10.2, 17.4], [20.2, 16.3], [30.8, 29.7], [11.8, 13], [36.8, 18.3], [302.5, 27.3],
           [10.7, 15.7], [984.1, 33.9], [20.2, 17], [32.6, 17.6], [18.2, 14.5], [11.1, 15.2], [24.2, 16.4], [13.3, 26],
           [339.2, 20.1], [12.3, 21.4], [13, 27.5], [105.2, 12], [78.7, 27.4], [10.6, 15.7], [35.2, 17.6], [13.7, 44.3],
           [636.1, 83], [11.7, 13.5], [90.1, 26.6], [23.2, 30.4], [12, 16.5], [1298.5, 117.7], [63.6, 13.2], [28.9, 15.7],
           [44.2, 17.1], [19.2, 46.8], [24.6, 14], [28.1, 12.6], [23, 18.9], [14, 25.2], [506, 17.1], [19.9, 25.2],
           [10.8, 18.4], [12.1, 20.1], [11.4, 18.3], [182.3, 20.7], [13.2, 19.6], [21.2, 17], [29.2, 18.6], [14.2, 13.1],
           [180.1, 22.5], [261.4, 13], [1034, 170.1], [31, 20.5], [18.3, 20.2], [29.2, 17], [21.3, 13.8], [12.9, 17.8],
           [51.4, 16.5], [15.8, 15.4], [12.5, 25.1], [13.1, 14.7], [67.4, 13.7], [542.9, 14.8], [402.3, 19.9], [86.1, 19.8],
           [11.2, 18.1], [17.1, 18.5], [12.9, 13], [10.5, 16.1], [27.9, 16.8], [51.5, 21.3], [17.2, 13], [1733.2, 102.7],
           [23.5, 39.5], [84.6, 18.4], [18.3, 20.4], [20.7, 11], [15, 26.2], [10.7, 24.3], [11.9, 24.1], [20.2, 19.3],
           [28.3, 22.8], [48.6, 18.5], [13.4, 19.8], [179, 19], [10.6, 16.2], [21.8, 16.8], [22.2, 12.6], [18.2, 21.7],
           [28.9, 14], [44.1, 16.2], [18.9, 19.4], [11.1, 23.7], [21.9, 19.3], [54.8, 24], [11.6, 15.3], [22.1, 22.8],
           [23.9, 18.3], [46.3, 10.4], [22.1, 16.2], [11.8, 11.5], [27.3, 14.8], [18.9, 14], [15.2, 18.7], [26.2, 16.4],
           [10, 18.8], [48.6, 16.9], [17.7, 18.1], [12.3, 11.4], [43.9, 20.2], [14.1, 23.9], [51.9, 10.2], [3332.4, 339.8],
           [934.6, 62.8], [1528, 29.3], [2159.8, 49.8], [35, 18.5], [260.7, 14.6], [46.5, 19.7], [77.8, 24.7], [29.1, 18.3],
           [42.1, 41.1], [16.5, 16.9], [24.6, 8.9], [16, 23.4], [29.4, 19.2], [12.1, 16], [42.2, 16.8], [11.3, 14.5],
           [46.5, 22.6], [13.9, 14.2], [38.3, 17.1], [21.7, 13.3], [31.1, 14.3], [729.7, 42.7], [11.9, 14.4], [32.2, 18.1],
           [38.3, 17.4], [12.3, 20.9], [719.9, 37.9], [36.5, 13], [10.1, 14.9], [19.5, 21.4], [12.8, 14.9], [15.7, 20.7],
           [1085.9, 214.3], [11.6, 22.3], [16.2, 23.2], [13.4, 18.5], [13.1, 19.6], [12.2, 19.6], [57.1, 34.1], [109.9, 14.2],
           [18.3, 14.3], [16.4, 17.9], [63.8, 38.7], [10.4, 17.5], [15.1, 19.9], [25, 28.3], [305.4, 16.9], [14.2, 14.4],
           [12.7, 25.2], [16.6, 23.8], [2556, 117.6], [1698.4, 240.1], [12.8, 14.5], [12.1, 15.4], [877.9, 179.7], [19.6, 9],
           [256.4, 26.1], [12.1, 20.9], [19.3, 20.7], [22.1, 16.8], [1772.4, 218.4], [2262.2, 134.4], [97.2, 29], [22.7, 18.6],
           [11.3, 18], [23.8, 34.6], [10.3, 16.9], [10.4, 16.1], [4215.3, 192.5], [12.2, 23.4], [24, 21.9], [16.3, 11.7],
           [603.1, 19.6], [54.8, 21.6], [34.8, 13.3], [17.2, 15.9], [16.3, 16.3], [10.3, 13.3], [26, 23.6], [12.1, 21.7],
           [10.8, 25.2], [16.2, 25.4], [18.8, 22.6], [20.7, 21.3], [12.9, 15.1], [68.8, 27.4], [25.9, 15.7], [10.4, 14.8],
           [70.4, 13.2], [14.9, 16.7], [10.2, 34.9], [13, 15.1], [11.2, 27.1], [10.2, 16], [20.3, 13.7], [84.7, 24.5],
           [15.3, 17.2], [33.9, 14.8], [49.1, 16.3], [200.3, 11.9], [150.1, 13.9], [4809.1, 159.4], [10.1, 19.3], [14.9, 18.7],
           [96, 11.8], [10.5, 15.3], [94.6, 12.2], [30.7, 16.8], [19.3, 11.8], [153.9, 18.9], [13.9, 16.1], [10.8, 12.7],
           [56, 16.6], [18.1, 13.8], [14.4, 28.7], [11.8, 20.9], [38, 17.2], [13.4, 21.4], [74.6, 17], [20.4, 17.8],
           [24.3, 19.3], [1442.9, 48.2], [23.9, 14.9], [691.3, 38.7], [36.6, 10.7], [10.7, 21.4], [11.3, 17.5], [17.3, 26.6],
           [14, 17.8], [170.8, 17.5], [79.8, 17.7], [12.6, 16.7], [705.5, 113.5], [15.5, 15.9], [10.6, 24.5], [11.7, 7.4],
           [39.5, 6.9], [25, 43], [44.3, 5.2], [129.7, 11.5], [11.9, 14.3], [27.4, 11.5], [1690.1, 72.5], [11.6, 10.6],
           [113.1, 9.4], [24.4, 8], [12.9, 6.5], [27, 17.8], [355.7, 29], [21.8, 9.4], [17.1, 7.9], [12.4, 10],
           [36.1, 11.4], [10.9, 18.4], [20.1, 10.7], [989.9, 95], [27.6, 16.5], [17.1, 10.5], [17.9, 23.2], [10, 12.5],
           [35, 10.7], [10.8, 10.7], [10.9, 14.7], [10.1, 9], [11.5, 18.3], [28.3, 19.8], [17.8, 8.3], [156.1, 15.5],
           [10.8, 7.4], [20, 11.3], [19.4, 13.3], [951.3, 68.9], [70.1, 18.9], [116.8, 10.5], [228.6, 61.2], [26.9, 13],
           [32.4, 9.1], [20, 12.1], [25.4, 32.7], [128.8, 29.2], [278.9, 17.2], [11.7, 7.4], [17.5, 23.4], [2254.8, 189.7],
           [11, 6.5], [20.5, 10.6], [41.2, 30.6], [17.8, 11], [474.1, 14.2], [10.1, 9], [246, 52.7], [11.6, 13.6],
           [13.2, 10.6], [12.3, 11.6], [20.8, 20.4], [14.6, 10.5], [4049.5, 15.6], [22.9, 8.5], [20.4, 9.6], [15.2, 12.7],
           [11.8, 6.6], [29.6, 9.7], [20.3, 8.9], [13.1, 13.8], [2860.2, 205.7], [11.4, 15.3], [35.2, 13.6], [121.6, 12.6],
           [14.8, 7], [3038, 88.4], [2080.6, 244.8], [1496.5, 38.8], [74.8, 21.7], [15.6, 12.8], [11.5, 7.8], [11.5, 10.3],
           [10, 9.8], [30.1, 9.2], [12.3, 13.7], [10.8, 17.1], [13.4, 12], [14.4, 10.5], [11.5, 10.8], [14.1, 10],
           [18, 22.8], [370.1, 58.8], [11, 12.6], [12.9, 11.3], [27.2, 20.7], [451, 105.6], [12.5, 8], [1911.8, 164.4],
           [23.1, 18.5], [10.6, 11.2], [21.4, 16.5], [149.1, 12.2], [11.4, 6.8], [18.9, 11.4], [14.4, 16], [11.5, 8.6],
           [20.7, 11.3], [15.1, 17.9], [3539.2, 136.8], [898.4, 59.1], [17.8, 13.4], [15.1, 24.4], [12.9, 14.2], [26.7, 12.9],
           [11.1, 12], [13.3, 12.4], [582.1, 10.9], [12.1, 19.6], [34.6, 17], [42.2, 10.7], [20.4, 12.3], [13.2, 20.7],
           [16.4, 31], [42.7, 11.4], [16.9, 17], [12.2, 15.2], [855.3, 9], [42.3, 12.6], [410.6, 15], [10.6, 8.8],
           [1548.3, 129.1], [27.2, 11], [51.9, 11.5], [56.2, 16.9], [11.8, 21.2], [14.9, 6.4]]
      - label: "124-day star"
        style: points
        points:
          [[123.9, 89.6]]
      - label: "153-day star"
        style: points
        points:
          [[154.4, 140]]
      - label: "953-day star"
        style: points
        points:
          [[984.1, 104.9]]
---

## What was tested

- **The orbits.** Each star was reduced again from the raw detector readings and searched from 10 to 3,000 days. All three periods came back. Orbits fitted with one eighth of the visits left out predict those visits better than a single star in 23 of 24 cases. The miss is the last block of the 953-day star.
- **Can noise do this?** The same search ran on distant stars beside each target, which Gaia scanned in the same pattern. Shuffling whole visits never reached the real signals (0 of 1,000 for the 124-day star, 0 of 200 for each of the others).
- **Scan direction.** Terms that repeat twice per turn, which the parent did not test, weaken the 124-day signal. Adding terms of two and three per turn moves its best period to 359 days by a hair (63.4 against 63.0). This looks harmless: 18% of 60 simulated stars with a real 124-day orbit lost the period the same way, and none of 60 with only a scan-direction error copied the full signal.

## What the companions could be

- **124 days:** the strongest brown dwarf case. An ordinary-star companion would leave a main star fainter than 93 to 98% of stars of its colour. The mass is less certain than the quoted 21.5 (+5.6/-2.4): the data barely limit the eccentricity.
- **153 days:** the orbit is secure, its nature is not. The star sits in the middle of the sequence of 99 young neighbours of similar colour, but that sequence is too broad (0.27 mag) to rule out a faint stellar companion of roughly half to nine tenths of its mass.
- **953 days:** two separate signs now point to a near-twin star.
  - *Brightness.* Stars of the same colour and metallicity (from one SDSS-V spectrum) are typically 0.56 mag fainter. A near-twin would add about 0.7 mag.
  - *Spectra.* Gaia DR4 does hold 23 single-visit spectra of this star. The sky orbit fixes how far apart a twin's lines should be on each date, 9 to 14 km/s typically. That pattern fits better than one star and better than the constant broadening of a rotating star. Of 24 similar stars, 6 gain as much from doubled lines, but all 6 prefer constant broadening. An equal twin added to their spectra passes both tests only 35 to 60% of the time, so the data are near their limit.

## Limits

- The pass rule written in advance (under 1% of all distant stars as strong) failed for all three: 8 of 391, 12 of 397 and 9 of 153. Those stars have blurred images or much longer periods, as real wide binaries do. The cuts on image quality and period were added after seeing this.
- Everything except the SDSS spectrum is Gaia data. The twin test was designed after the orbit fits, and its preference over constant broadening is small (up to 3.5 in chi-square). One Gaia-telescope half of the 953-day data, 23 passages, did not find the period alone.
- One sharp spectrum of the 953-day star, taken when its lines are far apart, would settle the twin question. The 124 and 153-day stars still need new velocities: Gaia has none usable for either.
