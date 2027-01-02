---
parent: j0821-2348-changing-look-agn-xray
id: desi-quasar-check
title: "A public DESI spectrum confirms a quasar, but it was already active before it brightened"
kind: correction
author: "Kristof (@Kr1tya3), AI-assisted"
date: "2027-01-02"
summary: "DESI DR1 shows a broad-line quasar at redshift 0.701. The twelvefold brightening holds up. X-rays in 2008 and 2010, and two old plates, show it was active before, so this is a quasar recovering from a faint spell, not a first awakening."
evidence:
  - label: DESI spectrum, 3 November 2021
    value: "Quasar at z = 0.7012 with broad Mg II and H beta"
  - label: X-rays while faint, Swift 2008 and 2010
    value: "57 counts where 4.4 are expected by chance; at most 23 in 10,483 other spots at the same distance from the image center"
  - label: Brightness on older plates
    value: "r = 19.4 ± 0.3 in 1955 and 19.75 ± 0.17 in 1989, against 20.9 in 2003 to 2004"
  - label: Narrow [O III] light
    value: "Normal for its present brightness; 7 times too strong for its faint level, unmatched in 576 quasars of that level"
  - label: Broad lines while faint
    value: "Unknown: no spectrum from before the rise found"
reproduce:
  command: "python3 findings/followups/j0821-2348-changing-look-agn-xray/code/desi-quasar-check/audit.py"
  files:
    - path: findings/followups/j0821-2348-changing-look-agn-xray/code/desi-quasar-check/brightness_since_1955.csv
      label: The numbers in the chart
    - path: findings/followups/j0821-2348-changing-look-agn-xray/code/desi-quasar-check/audit.py
      label: Recomputes the numbers from the tables (needs numpy)
    - path: findings/followups/j0821-2348-changing-look-agn-xray/code/desi-quasar-check/desi_spectrum.csv
      label: DESI DR1 spectrum, target 39628345024974449
    - path: findings/followups/j0821-2348-changing-look-agn-xray/code/desi-quasar-check/narrow_line_comparison.csv
      label: Line strengths of J0821 (first row) and 1,389 DESI quasars
    - path: findings/followups/j0821-2348-changing-look-agn-xray/code/desi-quasar-check/swift_counts.csv
      label: X-ray counts in each Swift observation
    - path: findings/followups/j0821-2348-changing-look-agn-xray/code/desi-quasar-check/swfind.py
      label: Finds Swift observations in the HEASARC public bucket
    - path: findings/followups/j0821-2348-changing-look-agn-xray/code/desi-quasar-check/swcount.py
      label: Counts the X-rays (needs astropy, scipy and swfind.py)
    - path: findings/followups/j0821-2348-changing-look-agn-xray/code/desi-quasar-check/xpos.py
      label: Counts X-rays in random spots (run after swcount.py)
    - path: findings/followups/j0821-2348-changing-look-agn-xray/code/desi-quasar-check/galaxy_infrared_colors.csv
      label: Infrared color of 2,340 DESI galaxies at this redshift
    - path: findings/followups/j0821-2348-changing-look-agn-xray/code/desi-quasar-check/plate_neighbours.csv
      label: Plate and Sloan magnitudes of J0821 and its neighbours
  data_inputs: "DESI DR1 main/dark healpix 4824 and neighbours; Swift XRT target 00038140; USNO-B1.0; GSC 2.3; SDSS DR17; Gaia DR4 epoch photometry; the parent's photometry.csv"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/j0821-2348-changing-look-agn-xray/code/desi-quasar-check/brightness_since_1955.csv", "x": "year", "y": ["magnitude"], "err": "error", "by": "source"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Magnitude (brighter is up)"
    invert_y: true
    series:
      - label: "Photographic plates"
        style: points
        points:
          [[1955, 19.44, 0.31], [1989.92, 19.75, 0.17]]
      - label: "Sloan"
        style: points
        points:
          [[2003.08, 20.89, 0.05], [2004.13, 20.9, 0.05]]
      - label: "Pan-STARRS"
        style: points
        points:
          [[2010.02, 21.02, 0.07], [2011.08, 20.98, 0.06], [2012.06, 20.78, 0.06]]
      - label: "Gaia"
        style: points
        points:
          [[2014.71, 19.97, 0.01], [2014.93, 19.8, 0.02], [2015.19, 19.78, 0.01], [2015.74, 19.68, 0.01], [2016.25, 19.32, 0.04], [2016.72, 18.83, 0.03], [2017.29, 18.82, 0.01], [2017.82, 18.53, 0.01],
           [2017.89, 18.53, 0.01], [2018.33, 18.39, 0.01], [2018.4, 18.38, 0.03], [2018.86, 18.23, 0.03], [2018.91, 18.21, 0.01], [2019.28, 18.2, 0.01], [2019.42, 18.19, 0.01], [2019.79, 18.18, 0.01],
           [2019.93, 18.23, 0.01]]
      - label: "ZTF"
        style: points
        points:
          [[2018.29, 18.41, 0.01], [2018.39, 18.38, 0.01], [2018.74, 18.26, 0.02], [2019.06, 18.2, 0.02], [2019.27, 18.25, 0.02], [2019.44, 18.22, 0.03], [2019.78, 18.21, 0.01], [2020.08, 18.26, 0.01],
           [2020.17, 18.26, 0.01], [2020.42, 18.14, 0.02], [2020.76, 18.06, 0.01], [2021.02, 18.1, 0.01], [2021.26, 18.07, 0.01], [2021.44, 18.05, 0.02], [2021.69, 18.16, 0.01], [2021.89, 18.21, 0.01],
           [2022.29, 18.23, 0.02], [2022.44, 18.25, 0.02], [2022.68, 18.32, 0.01], [2022.97, 18.26, 0.01], [2023.29, 18.24, 0.02], [2023.44, 18.12, 0.02], [2023.71, 18.22, 0.01], [2024.04, 18.24, 0.01],
           [2024.25, 18.31, 0.02], [2024.45, 18.22, 0.04], [2024.69, 18.45, 0.02], [2024.99, 18.54, 0.01], [2025.23, 18.58, 0.02], [2025.39, 18.37, 0.01], [2025.69, 18.34, 0.02]]
---

## What holds up

Jacob West-Roberts predicted that a spectrum would show broad lines. It does. DESI observed the object on 3 November 2021, in its bright state, and the spectrum is public in DR1. It shows a quasar at redshift 0.7012 with broad Mg II and Hβ. Its brightness matches ZTF that month to about 0.1 mag.

The twelvefold brightening is real. Gaia DR4 follows it from G = 19.97 in September 2014 to 18.2 in 2019. The rise had begun by late 2014: the parent's last four Pan-STARRS points, from November and December 2014, are already brighter. The broad lines, and no source in the FIRST radio survey, also argue against a blazar.

## What needs changing

**It was not quiet before.**

- **X-rays.** Swift looked nearby in October 2008 and June 2010 and caught this object in all four observations. It is listed as 2SXPS J082124.2+234801. At this redshift the catalog flux means about 10⁴⁵ erg/s, far more than a galaxy without an active black hole gives.
- **Infrared color.** In 2010 it already had W1 − W2 = 1.00, typical of dust heated by a quasar. Only 10 of 2,340 DESI galaxies at this redshift are as red.

**It was not the first time.** The parent mentions a brighter 1955 plate. Set against neighboring stars, the plates give r = 19.4 ± 0.3 in 1955 and 19.75 ± 0.17 in 1989. Blue plates agree. So it faded by about a magnitude before Sloan imaged it in 2003.

**Its outer gas remembers a bright past.** Narrow [O III] light comes from gas so far out that it should barely react within a few years. Here it is normal for a quasar as bright as this one is now, but 7 times the average for its faint level. None of 576 DESI quasars of that fainter luminosity has as much, against 7 of 50 as luminous as it is now.

Together these fit a long-lived quasar that went through a faint spell, not a galaxy that has just woken up.

**Smaller points.** The eROSITA likelihood is 101; the 29.0 in the parent is the number of counts. Gaia DR3 already listed the object as a quasar candidate at redshift 0.716, and SIMBAD now lists it as a quasar from DESI. The infrared has been nearly level since 2022, and there are no points between 2010 and 2014, so "rising steadily for 14 years" says too much.

## What stays open

- "Changing-look" means that broad lines appeared or vanished. The only spectrum we found is from the bright state, so this is untested. A spectrum during a future faint spell would settle it.
- We do not know why it dimmed. Dust may have played a part, although the matching rise in both infrared bands favors a real change in power.
- Plates are rough. On the 1955 blue plate, 5 of 229 neighbors of similar plate brightness are misjudged by as much as the change we claim. On the 1955 red plate and both plates from about 1989 it is 0 of 682.
- The [O III] comparison assumes that its light at 5100 Å was 5.6 times fainter, from Pan-STARRS. Some quasars do have unusual [O III]: 6 of all 1,389 lie as far above the average for their luminosity.
