---
id: gj166-mg442-link
name: A possible 24-year observation arc links 2002 GJ166 and 2025 MG442
short_description: Fourteen DECam images from 2014 support a single trans-Neptunian object in Neptune’s 3:2 resonance.
claim: Three nights of DECam imaging in April 2014 support a proposed identification of 2002 GJ166 with 2025 MG442. Including two candidate
  2023 positions and one 2026 Rubin alert gives a 22-position fit with 0.174″ radial RMS. The 3:2 resonant angle stays bounded in all 23
  revised integrations over 10 million years.
claim_type: recovery
kind: trans-Neptunian object
status: candidate
uat:
- Trans-Neptunian objects
- Astrometry
moving: true
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github:
- VictorLiwentao
- eidolon3
- mithils3
discovered_date: '2027-01-02'
viewer: solar-orbit
identifiers:
- 2002 GJ166
- K02GG6J
- 2025 MG442
- K25Mi2G
coords:
  ra_deg: 218.87899762708932
  dec_deg: -10.225393763839593
  epoch_mjd: 56771.29843905092
images:
  cutout: findings/assets/gj166-mg442-link/blink.webp
  cutout_label: Blanco DECam · 24–26 April 2014 and 16 June 2023 · first and last usable frames each night
  crosshair: false
  scale_label: 9″ fields in 2014 · 16″ field in 2023
viewer_data:
  el:
    a: 39.43000182925423
    e: 0.27065489260590353
    i: 4.930599360205305
    node: 151.01142695455144
    peri: 91.01840728450033
    M0: 3.948643722990417
    n: 0.0039807405983320375
    epoch: 2460900.5
  obs_jd:
  - 2452373.5464
  - 2452373.64879
  - 2452402.83589
  - 2452402.92888
  - 2456771.80473441
  - 2456772.821360182
  - 2456773.7059050556
  - 2460111.683073492
  - 2460111.7390743564
  - 2460847.688534
  - 2460847.714752
  - 2460848.585495
  - 2460851.528501
  - 2460851.567256
  - 2460859.67109
  - 2460867.607522
  - 2460868.52017
  - 2460870.625658
  - 2460870.650405
  - 2460876.496517
  - 2460876.626517
  - 2461198.7381935716
summary_rows:
- label: Proposed observation arc
  value: 24.16 years
- label: Catalog arcs
  value: 29 days each
- label: Barycentric semimajor axis
  value: 39.64 au
- label: Fit residual
  value: 0.174″ radial RMS
credit:
  observed_by: Original teams at Cerro Tololo and Maunakea, Vera C. Rubin Observatory, and the DECam teams led by Lori Allen (2013B-0536)
    and David Schlegel (2014B-0404) on the Víctor M. Blanco 4 m telescope at CTIO, NSF NOIRLab.
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe measured archival DECam frames against Gaia DR3. The Minor Planet Center and
    ALeRCE supplied the reported astrometry and the candidate Rubin detection.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: DECam, Minor Planet Center, Rubin and Gaia DR3
  release: Public NOIRLab instcal products, Gaia DR3, MPC OBS80 records retrieved 2 January 2027, public Rubin alert 170503521425686651 via
    ALeRCE.
  usage_rules: Public archive observations. Derived astrometry, display samples, analysis and small attributed cutouts.
known_check:
  date: '2027-01-02'
  sources:
  - Minor Planet Center OBS80 for both designations, 1 January Distant file and 27 December isolated tracklets
  - Skydex entries including Huang’s DP2 catalog, Colegrove’s linkage survey and Cerati’s DECam precoveries
  - Cerati, arXiv 2611.38833, and public Rubin alerts via ALeRCE
  result: Both designations already exist. We found no report of this specific linkage in the sources checked. The closest alternative nominal
    orbit among 10,309 propagated Distant-list solutions was 2003 GF55, about 1,380″ away in April 2014. This test cannot exclude objects
    with very uncertain or unpublished orbits. Cerati reports a different body in one shared exposure. We claim no discovery priority.
reported_to: not yet
reproduce:
  command: python3 verify.py
  data_inputs: Run from the attached folder. The README gives the DE440s refit, full NOIRLab pixel replay and numerical integrations.
  files:
  - path: findings/code/gj166-mg442-link/README.md
    label: Methods, controls, sources and reproduction commands
  - path: findings/code/gj166-mg442-link/accel.py
    label: Planetary positions and light time interface
  - path: findings/code/gj166-mg442-link/april.py
    label: Stationary sky subtraction and 1,536 offset controls
  - path: findings/code/gj166-mg442-link/blink.py
    label: Draw the telescope sequence from the eight field tables
  - path: findings/code/gj166-mg442-link/check2023.py
    label: Remeasure the June 2023 detections
  - path: findings/code/gj166-mg442-link/details.py
    label: Measure per-exposure and nightly positions
  - path: findings/code/gj166-mg442-link/duo/April28.md
    label: Original April search plan
  - path: findings/code/gj166-mg442-link/duo/April28.seal
    label: Checksums of the search plan and predictions
  - path: findings/code/gj166-mg442-link/duo/GJ/obs.csv
    label: Initial 19 positions and observer vectors
  - path: findings/code/gj166-mg442-link/duo/apr28/checks.csv
    label: Prediction errors for each epoch and withheld subset
  - path: findings/code/gj166-mg442-link/duo/apr28/controls.csv
    label: Fixed and optimized control scores for three and four nights
  - path: findings/code/gj166-mg442-link/duo/apr28/exposure.csv
    label: All 17 recovered April images including the blended night
  - path: findings/code/gj166-mg442-link/duo/apr28/intranight.csv
    label: Forward and reverse motion within each clean night
  - path: findings/code/gj166-mg442-link/duo/apr28/night.csv
    label: Combined nightly measurements including the excluded blend
  - path: findings/code/gj166-mg442-link/duo/apr28/orbit.csv
    label: Fitted states, osculating elements and errors
  - path: findings/code/gj166-mg442-link/duo/apr28/residuals.csv
    label: Position residuals for every orbital fit
  - path: findings/code/gj166-mg442-link/duo/chips/receipts.txt
    label: Public NOIRLab file locations and SHA-256 hashes
  - path: findings/code/gj166-mg442-link/duo/dynamics/final.csv
    label: Final resonant-angle spans in the five integration ensembles
  - path: findings/code/gj166-mg442-link/duo/observations.txt
    label: The 16 MPC records in their original format
  - path: findings/code/gj166-mg442-link/duo/rubin.csv
    label: Single public alert and measured direction
  - path: findings/code/gj166-mg442-link/engine.cpp
    label: Integrate the test particle in the DE440s gravitational field
  - path: findings/code/gj166-mg442-link/fit.py
    label: Refit all 18 data selections and weighting cases
  - path: findings/code/gj166-mg442-link/isolated.py
    label: Screen isolated observations against the proposed orbit
  - path: findings/code/gj166-mg442-link/known.py
    label: Check alternative nominal distant-object orbits
  - path: findings/code/gj166-mg442-link/native.py
    label: Independent Gaussian fits on the native detector pixels
  - path: findings/code/gj166-mg442-link/repeat.py
    label: Within-night reversal and cross-night consistency checks
  - path: findings/code/gj166-mg442-link/resonance.py
    label: Test the Neptune resonant angle using REBOUND
  - path: findings/code/gj166-mg442-link/retrieve.py
    label: Download the 40 public detector products by hash
  - path: findings/code/gj166-mg442-link/solve.py
    label: Differential correction and nightly error model
  - path: findings/code/gj166-mg442-link/verify.py
    label: Check the source records, motion, control ranks, residuals and resonance counts
  - path: findings/code/gj166-mg442-link/viewer.py
    label: Convert to the heliocentric orbit shown in the viewer
  - path: findings/code/gj166-mg442-link/DE440.csv
    label: DE440.csv
  - path: findings/code/gj166-mg442-link/diffmove.py
    label: diffmove.py
  - path: findings/code/gj166-mg442-link/drelcal.py
    label: drelcal.py
  - path: findings/code/gj166-mg442-link/duo/GJ/input.csv
    label: duo/GJ/input.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/check2023.csv
    label: duo/apr28/check2023.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/cutouts.csv
    label: duo/apr28/cutouts.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/dynamics.csv
    label: duo/apr28/dynamics.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/field0.csv
    label: Display samples for telescope panel 1 · early
  - path: findings/code/gj166-mg442-link/duo/apr28/field1.csv
    label: Display samples for telescope panel 1 · late
  - path: findings/code/gj166-mg442-link/duo/apr28/field2.csv
    label: Display samples for telescope panel 2 · early
  - path: findings/code/gj166-mg442-link/duo/apr28/field3.csv
    label: Display samples for telescope panel 2 · late
  - path: findings/code/gj166-mg442-link/duo/apr28/field4.csv
    label: Display samples for telescope panel 3 · early
  - path: findings/code/gj166-mg442-link/duo/apr28/field5.csv
    label: Display samples for telescope panel 3 · late
  - path: findings/code/gj166-mg442-link/duo/apr28/field6.csv
    label: Display samples for telescope panel 4 · early
  - path: findings/code/gj166-mg442-link/duo/apr28/field7.csv
    label: Display samples for telescope panel 4 · late
  - path: findings/code/gj166-mg442-link/duo/apr28/forecast.csv
    label: duo/apr28/forecast.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/gaia.csv
    label: duo/apr28/gaia.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/june2015scores.csv
    label: duo/apr28/june2015scores.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/known.csv
    label: duo/apr28/known.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/may2015scores.csv
    label: duo/apr28/may2015scores.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/motion.csv
    label: duo/apr28/motion.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/native.csv
    label: duo/apr28/native.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/ranked.csv
    label: duo/apr28/ranked.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/repeat.csv
    label: duo/apr28/repeat.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/scans.csv
    label: duo/apr28/scans.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/score13.csv
    label: duo/apr28/score13.csv
  - path: findings/code/gj166-mg442-link/duo/apr28/score17.csv
    label: duo/apr28/score17.csv
  - path: findings/code/gj166-mg442-link/duo/blind28.csv
    label: duo/blind28.csv
  - path: findings/code/gj166-mg442-link/duo/dynamics/front28.csv
    label: duo/dynamics/front28.csv
  - path: findings/code/gj166-mg442-link/duo/dynamics/long28.csv
    label: duo/dynamics/long28.csv
  - path: findings/code/gj166-mg442-link/duo/dynamics/post28.csv
    label: duo/dynamics/post28.csv
  - path: findings/code/gj166-mg442-link/duo/full28.csv
    label: duo/full28.csv
  - path: findings/code/gj166-mg442-link/duo/gaia_queries.txt
    label: duo/gaia_queries.txt
  - path: findings/code/gj166-mg442-link/duo/gjref.csv
    label: duo/gjref.csv
  - path: findings/code/gj166-mg442-link/duo/rawitf.csv
    label: duo/rawitf.csv
  - path: findings/code/gj166-mg442-link/duo/refs/GJ166201404.tsv
    label: duo/refs/GJ166201404.tsv
  - path: findings/code/gj166-mg442-link/duo/refs/GJ16620150525.tsv
    label: duo/refs/GJ16620150525.tsv
  - path: findings/code/gj166-mg442-link/duo/refs/GJ16620150612.tsv
    label: duo/refs/GJ16620150612.tsv
  - path: findings/code/gj166-mg442-link/duo/refs/GJ16620230616.tsv
    label: duo/refs/GJ16620230616.tsv
  - path: findings/code/gj166-mg442-link/gaia_query.py
    label: gaia_query.py
  - path: findings/code/gj166-mg442-link/geom.py
    label: geom.py
  - path: findings/code/gj166-mg442-link/imcal.py
    label: imcal.py
  - path: findings/code/gj166-mg442-link/imscore.py
    label: imscore.py
  - path: findings/code/gj166-mg442-link/june.py
    label: june.py
  - path: findings/code/gj166-mg442-link/line.cpp
    label: line.cpp
  - path: findings/code/gj166-mg442-link/may.py
    label: may.py
  - path: findings/code/gj166-mg442-link/obscodes.txt
    label: obscodes.txt
  - path: findings/code/gj166-mg442-link/requirements.txt
    label: requirements.txt
---

## Plain-language summary

Two objects cataloged 23 years apart may be the same small world. The gold marks follow a moving source between two exposures on each of four nights. If the identification holds, the object completes two trips around the Sun for every three Neptune makes.

## Introduction

The Minor Planet Center lists [2002 GJ166](https://minorplanetcenter.net/db_search/show_object?object_id=2002+GJ166) and [2025 MG442](https://minorplanetcenter.net/db_search/show_object?object_id=2025+MG442) with just 29 days of observations each. We tested whether one orbit could explain both short arcs and predict motion in the intervening years. The 2025 source also appears in [Huang’s Rubin catalog](https://skydex.org/huang-rubin-dp2-distant-body-candidates).

## Methods

We used both catalog arcs, two candidate DECam positions from June 2023 and one Rubin alert from June 2026 to predict positions before opening the April 2014 images. We recovered 17 of 20 requested exposures. A bright source contaminated April 23, so we excluded its three positions. We registered the images to Gaia DR3 and used other nights to subtract stationary light.

## Results

**Fourteen exposures on April 24–26 show westward motion** of 3.97, 4.10 and 4.29 arcseconds per hour on successive nights. The predictions were 3.91, 3.92 and 3.95. A second fit on the original pixels agreed with the individual centroids to a median 0.047″.

Adding the three nightly positions to the catalog arcs reduced the 2023 prediction error from 4.85″ to 0.19″ and the 2026 error from 2.63″ to 0.24″. Those observations helped locate the 2014 source, so this tests consistency. All 22 positions fit one orbit with a radial root mean square residual of 0.174″.

## Discussion

One of 1,536 shifted tracks scored higher at the fixed prediction. Allowing a common offset raised that count to ten, missing our preset threshold. None matched the signal on all three nights in a test devised after inspection. Dropping the four 2002 positions gives a 1.72″ prediction error at that epoch. Independent recovery would help test the identification.

The proposed orbit has a barycentric semimajor axis of 39.64 au and perihelion of 28.77 au. The viewer uses heliocentric elements. The 3:2 resonant angle oscillated in all 23 revised solutions over ten million simulated years. This classification depends on the proposed linkage.
