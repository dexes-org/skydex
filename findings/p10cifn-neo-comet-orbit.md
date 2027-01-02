---
id: p10cifn-neo-comet-orbit
name: P10CifN (near-Earth candidate)
short_description: A rare kilometer-scale object on a comet's orbit that reaches Earth's distance from the Sun
claim: P10CifN is a candidate near-Earth object on a 24.5-year, comet-like orbit (q = 1.031 au, Tisserand parameter 1.82), linked from four 2017 tracklets and confirmed in six DECam images.
claim_type: link
status: candidate
kind: asteroid
uat:
- Near-Earth objects
- Amor group
- Comet dynamics
moving: true
discoverer: Matt Van Horn (@mvanhorn)
discovered_date: '2027-01-02'
viewer: solar-orbit
images:
  cutout: findings/assets/p10cifn-neo-comet-orbit/171022_052240.webp
  cutout_label: DECam z · 2017-10-22
  cutouts:
  - src: findings/assets/p10cifn-neo-comet-orbit/171022_052240.webp
    label: DECam z · 2017-10-22
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/p10cifn-neo-comet-orbit/171027_060525.webp
    label: DECam g · 2017-10-27
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/p10cifn-neo-comet-orbit/171116_034324.webp
    label: DECam r · 2017-11-16
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/p10cifn-neo-comet-orbit/171116_034523.webp
    label: DECam g · 2017-11-16
    crosshair:
    - 0.5
    - 0.5
  crosshair: true
  fov_arcsec: 21
coords:
  ra_deg: 42.359063
  dec_deg: 9.402125
  epoch_mjd: 57968.58997
identifiers:
- P10CifN
- YU8B7B3
- P10ErHf
- P10ENsq
summary_rows:
- label: orbit
  value: q 1.031 au · e 0.878 · i 8.1° · P 24.50 yr
  dim: Tisserand 1.82 · perihelion 2017-02-19
- label: arc
  value: 19 positions on 8 nights over 105 d
  dim: 2017-08-03 to 2017-11-16 · rms 0.34″
- label: size
  value: 1.4–2.3 km
  dim: H 17.06 · assumed albedo 0.14–0.05
- label: Earth MOID
  value: 0.097 au
- label: next look
  value: 2041-03-09 · V 20.7
  dim: 1σ uncertainty 0.8° · next perihelion 2041-09-15
viewer_data:
  el:
    a: 8.434245
    e: 0.87775
    i: 8.128
    node: 150.44145
    peri: 123.70586
    M0: 10.03347
    n: 0.04023785
    epoch: 2458053.5
  obs_jd:
  - 2457969.095
  - 2458013.863
  - 2458042.831
  - 2458048.725
  - 2458053.754
  - 2458054.98
  - 2458070.853
  - 2458073.656
reproduce:
  command: DE440S=de440s.bsp python3 findings/code/p10cifn-neo-comet-orbit/refit.py
  files:
  - path: findings/code/p10cifn-neo-comet-orbit/observations.csv
    label: All positions, with weights and exclusions
  - path: findings/code/p10cifn-neo-comet-orbit/stations.csv
    label: Observatory coordinates
  - path: findings/code/p10cifn-neo-comet-orbit/seeds.json
    label: Starting states for the fit
  - path: findings/code/p10cifn-neo-comet-orbit/mpc80.txt
    label: Original MPC 80-column records
  - path: findings/code/p10cifn-neo-comet-orbit/orbit.py
    label: N-body orbit fitting library
  - path: findings/code/p10cifn-neo-comet-orbit/refit.py
    label: Refits the orbit and the prediction (needs de440s.bsp)
  - path: findings/code/p10cifn-neo-comet-orbit/orbits.csv
    label: Orbital elements with uncertainties
  - path: findings/code/p10cifn-neo-comet-orbit/heldout.csv
    label: Offsets of extra positions from the orbit fitted without them
  - path: findings/code/p10cifn-neo-comet-orbit/ephemeris.csv
    label: Predicted positions with 1-sigma uncertainty
  - path: findings/code/p10cifn-neo-comet-orbit/find_orb.txt
    label: Independent Find_Orb solution
  - path: findings/code/p10cifn-neo-comet-orbit/decam.csv
    label: DECam photometry and widths
  - path: findings/code/p10cifn-neo-comet-orbit/comparable.csv
    label: Comparable known asteroids from JPL
  repo: https://doi.org/10.5281/zenodo.25899960
  data_inputs: 'MPC Isolated Tracklet File; DECam instcal images from the NOIRLab archive. Full data, image cutouts and analysis code: https://doi.org/10.5281/zenodo.25899960'
credit:
  observed_by: Pan-STARRS 1 (F51), Mt. Lemmon Survey (G96), Dark Energy Survey (2012B-0001) and DECaLS (2014B-0404)
  measured_by: The surveys (ITF positions); Matt Van Horn, with analysis by the AI model Grok (DECam measurements)
  found_by: Matt Van Horn, with analysis by the AI model Grok (linkage)
data:
  survey: MPC Isolated Tracklet File; DECam
  release: ITF downloaded 2027-01-02; NOIRLab Astro Data Archive
  usage_rules: Public data. Credit the observing surveys, the MPC and NOIRLab.
known_check:
  date: '2027-01-02'
  sources:
  - MPC orbit catalog (MPCORB) and comet elements, propagated with planetary perturbations
  - MPC near-duplicate observation service
  - JPL Small-Body Database (asteroids and comets)
  - Observations of single-opposition catalogued asteroids
  - Skydex, by tracklet identifier and orbit
  - Zenodo and OpenAlex, by tracklet identifier
  result: No catalogued asteroid or comet matches. Embargoed lists of ITF linkages on Zenodo (for example 10.5281/zenodo.25872199) could not be checked.
reported_to: Submitted to the Minor Planet Center identifications service on 2027-01-02 13:32 UTC; receipt acknowledged without a reference number; pending
---

## Plain-language summary
An object roughly two kilometers wide follows a long, stretched orbit like a comet's, coming as close to the Sun as Earth does once every 24.5 years. Only a handful of asteroids on similar orbits are known.

## Introduction
Near-Earth objects with periods of decades and Tisserand parameters below 2 are rare and may be dormant comets. The JPL database lists seven asteroids with q < 1.3 au, periods of 20–200 years and arcs over 30 days.

## Methods
Four tracklets from Pan-STARRS 1 and Mt. Lemmon in the MPC Isolated Tracklet File were linked and fitted with planetary perturbations. The resulting orbit was used to search archival DECam images, whose astrometry was tied to Gaia DR3. Find_Orb gives an independent solution within about 1σ.

## Results
Six DECam detections on four nights (S/N 17–26) lie 0.1–0.7″ from the predictions. The joint 105-day arc gives q = 1.03109 au, e = 0.87775, i = 8.128° and P = 24.50 ± 0.01 yr, with a minimum distance of 0.097 au from Earth's orbit. At 3.0–3.5 au from the Sun the image is consistent with a point source, and H = 17.06 corresponds to 1.4–2.3 km for albedos of 0.14–0.05.

## Discussion
Perihelion on 2017-02-19 happened 29° from the Sun as seen from Earth, so any activity near perihelion went unobserved. All data come from one apparition. Recovery is expected around 2041-03-09 at V ≈ 20.7, with a formal 1σ uncertainty of 0.8°. Full analysis: [research note](https://doi.org/10.5281/zenodo.25899960).
