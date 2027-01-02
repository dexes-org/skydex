---
parent: cd-30-11223-orbital-decay-20yr-timing
id: independent-retiming-clock-test
title: "Independent re-timing confirms the orbital decay; passing 5σ depends on the SuperWASP clock"
kind: follow-up
author: Dan (@spulet)
date: "2027-01-02"
summary: >-
  Re-timing the raw SuperWASP, Gaia and TESS data gives Pdot = (-1.16 ± 0.20)e-12, 5.9σ with the finding's 6 s clock
  error. If the SuperWASP clock offset is left free, the evidence is 3.1σ. Our control-star check finds no such offset.

reproduce:
  command: "python3 findings/followups/cd-30-11223-orbital-decay-20yr-timing/code/independent-retiming-clock-test/cd30_audit.py --cache cache --out out"
  files:
    - path: findings/followups/cd-30-11223-orbital-decay-20yr-timing/code/independent-retiming-clock-test/epochs.csv
      label: The numbers in the chart
    - path: findings/followups/cd-30-11223-orbital-decay-20yr-timing/code/independent-retiming-clock-test/cd30_audit.py
      label: Downloads the raw light curves, times them, tests the clock, refits and draws the figure (about 20 s plus downloads)
    - path: findings/followups/cd-30-11223-orbital-decay-20yr-timing/code/independent-retiming-clock-test/results.json
      label: Every number quoted here
  data_inputs: >-
    Raw light curves from the parent author's repository at commit accce58: SuperWASP (CD-30 11223, EC 10246-2707),
    Gaia DR4 CCD photometry, TESS sectors 11, 38, 64, 102, and the Barlow et al. 2013 eclipse times of EC 10246-2707.

images:
  figure: findings/followups/cd-30-11223-orbital-decay-20yr-timing/assets/independent-retiming-clock-test/figure.webp
  figure_caption: >-
    (a) Our re-timed epochs against a constant period. (b) Decay rate for each assumed SuperWASP clock error; blue
    points show the clock error we measure on the control star EC 10246-2707.

evidence:
  - label: Our decay rate
    value: "Pdot = (-1.163 ± 0.196)e-12 s/s, 5.9σ with a shared 6 s clock error (the finding: -1.140 ± 0.201, 5.68σ)"
  - label: SuperWASP clock offset left free
    value: "(-1.13 ± 0.36)e-12 s/s, 3.1σ; Gaia and TESS alone give 2.9σ"
  - label: Clock error needed to remove the decay
    value: "SuperWASP would have to run 35 s early; EC 10246-2707 gives -3.8 ± 3.6 s"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/cd-30-11223-orbital-decay-20yr-timing/code/independent-retiming-clock-test/epochs.csv", "x": "year", "y": ["oc_s"], "err": "err_s"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Seconds"
    series:
      - label: "Arrival time minus constant period"
        style: points
        points:
          [[2006.508, -25.53, 5.49], [2007.333, -29.74, 2.6], [2008.272, -21.35, 3.62], [2017.75, -10.19, 6.72], [2019.332, -0.37, 0.74], [2019.372, 0.37, 1], [2021.344, -0.32, 0.74], [2021.381, -0.65, 0.61],
           [2023.28, -0.18, 0.67], [2023.314, -0.21, 0.65], [2026.252, -3.46, 0.63], [2026.287, -3.22, 0.63]]
---

We wrote a new timing code and did not use the author's epochs or scripts. The raw light curves do come from the author's archive, and we took the published period only to count cycles.

**Timing.** We timed the twice-per-orbit brightness wave caused by the stretched hot subdwarf, with the once-per-orbit wave and two higher harmonics fitted alongside. Slow drifts were removed night by night. We then shuffled each SuperWASP night's residuals, put the known wave back, and timed it again 300 times. The bias is below 0.2 s in every season.

**Result.** The decay is confirmed at the same rate:

| Assumption about the SuperWASP clock | Pdot (1e-12 s/s) | Significance |
|---|---:|---:|
| Shared 6 s error (the finding's choice) | -1.16 ± 0.20 | 5.9σ |
| Shared 10 s error | -1.15 ± 0.26 | 4.5σ |
| Set by our EC 10246-2707 offset | -1.06 ± 0.17 | 6.3σ |
| Same, plus 5 s of scatter per season | -1.03 ± 0.19 | 5.4σ |
| Offset left free | -1.13 ± 0.36 | 3.1σ |
| No SuperWASP; Geier et al. 2013 period + Gaia + TESS | -1.02 ± 0.26 | 3.9σ |
| Gaia + TESS only | -1.10 ± 0.39 | 2.9σ |

Every version gives a similar rate. Only the error bar changes.

**Is the clock good enough?** We measured it again on EC 10246-2707, an eclipsing star seen by the same camera in the same seasons. SuperWASP minus the Barlow et al. 2013 eclipse times is -3.8 ± 3.6 s overall, and +7 ± 9, +1 ± 4 and -4 ± 5 s in 2006, 2007 and 2008. We used 4.7 s as the error in the fits, adding 3 s for the reference times and method. Removing the decay needs an offset of -35 s. The +11.9 ± 4.2 s offset from Lohr et al. 2014, quoted in the author's erratum, would make the decay faster, not weaker.

**What it means.** The orbit is very likely shrinking, and the claim stands. The step from about 3σ to above 5σ comes from trusting the SuperWASP clock, and that rests mainly on one control star seen in the same seasons.

**Limits.** Our Gaia epoch is less precise than the finding's (6.7 s against 4.6 s) and matters little. With so few groups of epochs, a distant third star could imitate part of the signal, as the author notes. One more TESS-quality timing (0.7 s) from late 2028 on would give 5σ with the clock offset left free, if the decay continues at this rate.
