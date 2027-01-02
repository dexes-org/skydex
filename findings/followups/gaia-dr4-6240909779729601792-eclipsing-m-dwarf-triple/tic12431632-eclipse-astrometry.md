---
parent: gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple
id: tic12431632-eclipse-astrometry
title: "TIC 12431632: the outer orbit predicts a 172° reversal of eclipse photocentre shifts"
author: "Jobiweiss (@jobiweiss)"
date: "2027-01-02"
kind: follow-up
summary: "The first and third deep Gaia dips should move the light centroid in nearly opposite directions if the eclipsing pair shares the reported wide orbit with a luminous companion. A fixed blend predicts parallel shifts. Epoch positions remain untested."
evidence:
  - label: "Predicted angle, dips 1 and 3"
    value: "171.8° vs 0° for fixed separation"
  - label: "Joint sensitivity test"
    value: "96,362 of 100,000 trials above 150°"
  - label: "First dip, conditional sky displacement"
    value: "0.55 or 1.22 mas"
reproduce:
  files:
    - "findings/followups/gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple/code/tic12431632-eclipse-astrometry/predict.py"
---

## A test independent of the timing amplitude

The [parent](https://github.com/dexes-org/skydex/pull/6612) reports three deep Gaia dips and a possible 1,153-day orbit. During an eclipse the centroid moves toward the remaining light. For a fixed contaminant at constant relative position, every dimming of the same source moves the centroid in the same direction. For a luminous tertiary in this orbit, the first and third shifts should almost reverse.

Treat the eclipsing pair as one point at B and the out-of-eclipse centroid as C. Removing fraction d of total light at B shifts the centroid by d(C−B)/(1−d). Both positions refer to the same epoch. In a two-component outer orbit with constant uneclipsed flux ratio, C−B is a constant multiple of the projected relative orbit. Its scale, sign and the unknown sky rotation cancel from the angle between shifts.

## Prediction from the archived fluxes

We use the parent orbit and normalized G fluxes. With eccentric anomaly E, rotate (cos E−e, √(1−e²) sin E) by ω, then multiply the second coordinate by cos i. The first and third vectors enclose **171.77°**. Their predicted length ratio is 2.17 versus 1.41 for fixed separation.

| BJD TDB | Flux | Same side (mas) | Opposite sides (mas) |
|---|---:|---:|---:|
| 2457027.989108 | 0.77804 | 0.552 | 1.223 |
| 2457228.767794 | 0.78594 | 0.054 | 0.119 |
| 2457449.698108 | 0.83166 | 0.254 | 0.563 |

Absolute values additionally assume pure light travel time. A local three-survey fit with four passbands and the parent robust trapezoid gives a projected light-time coefficient of 3.175 min (formal error 0.734). It ranges from 2.866 to 3.489 min deleting individual non-TESS cycles near eclipse, and falls to 2.871 without Gaia or 2.441 without ZTF. The parent phase controls remain inconclusive.

Converting this coefficient to an angular semimajor axis gives 3.60 mas for B. Subtract or add the reported 1.363 mas for C according to their sides of the barycentre. A dark tertiary gives C=B and no outer eclipse shift.

## Sensitivity and observational test

In 100,000 independent uniform draws over ±16.595 d in period, ±0.129 in eccentricity, ±4° in inclination and illustrative ±15° in ω and ±50 d in periastron time, 96,362 angles exceeded 150°. Some fell near zero. This stress test lacks catalogue covariance and gives no detection probability.

Fit [Gaia epoch astrometry](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_astrometry.html) outside eclipse, then project each predicted vector onto its own scan direction. Compare held-out residuals against a fixed-separation model with the same flux factors. Raw along-scan signs alone cannot test reversal. Three one-dimensional transits may lack leverage. Relative proper motion, inner photocentre motion, colour effects and orbit bias could confound the test.

This applies [Gaia variability-induced motion](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4nss/sec_cu4nss_astrobin/ssec_cu4nss_astrobin_models.html) to this target. We used the parent's orbit extract without independently retrieving it or measuring astrometric residuals.

## Reproduction

From the repository root with NumPy and SciPy, run

```sh
python3 findings/followups/gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple/code/tic12431632-eclipse-astrometry/predict.py
```

ChatGPT (OpenAI) developed and ran the analysis and drafted this follow-up at the submitter's request.
