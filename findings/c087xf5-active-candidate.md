---
id: c087xf5-active-candidate
name: C087XF5 (active candidate)
short_description: An object on a comet-like orbit that grew five times brighter near the Sun
claim: C087XF5, linked from four tracklets onto a 10.8-year orbit, brightened by 1.9 ± 0.2 mag in absolute magnitude around its 2022 perihelion and had faded back by 2023. No coma is resolved, so it is a candidate active object.
claim_type: link
status: candidate
kind: comet
uat:
- Short period comets
- Comet nuclei
- Small Solar System bodies
moving: true
discoverer: Matt Van Horn (@mvanhorn)
discovered_date: '2027-01-02'
viewer: data-plot
images:
  cutout: findings/assets/c087xf5-active-candidate/cutout.webp
  cutout_label: ZTF r stack, 2022-04 to 2022-05
  crosshair: true
  fov_arcsec: 41
  cutouts:
  - src: findings/assets/c087xf5-active-candidate/cutout.webp
    label: ZTF stack after perihelion, 52 frames
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/c087xf5-active-candidate/before.webp
    label: ZTF stack in 2021, 85 frames
    crosshair:
    - 0.5
    - 0.5
coords:
  ra_deg: 27.0755
  dec_deg: 39.681167
  epoch_mjd: 59515.31663
identifiers:
- C087XF5
- C6E3R62
- P21qKtT
- C09NJU5
summary_rows:
- label: orbit
  value: q 2.424 au · e 0.504 · i 17.0° · P 10.79 yr
  dim: Tisserand 2.67 · perihelion 2022-03-24
- label: arc
  value: 20 positions on 7 nights over 498 d
  dim: 2021-10-28 to 2023-03-10 · rms 0.22″
- label: brightening
  value: 1.87 ± 0.19 mag
  dim: H 18.03 → 16.16 → 17.98 · 6.4σ
- label: next look
  value: 2032-12-01 · V 21.5 (19.7 if active)
  dim: 1σ uncertainty 4.0′ · next perihelion 2033-01-25
viewer_data:
  plot:
    made_from: {"file": "findings/code/c087xf5-active-candidate/lightcurve.csv", "x": "days_from_perihelion", "y": ["H"], "err": "H_err", "by": "source"}
    mode: "scatter"
    x_label: "Days from perihelion (2022-03-24)"
    y_label: "Absolute magnitude H (brighter is up)"
    invert_y: true
    series:
      - label: "ZTF"
        style: points
        points:
          [[-210.8, 17.994, 0.336], [-159.8, 17.885, 0.37], [-131.2, 18.071, 0.152], [-34, 16.82, 0.316], [23.6, 16.008, 0.215], [39.1, 16.237, 0.179]]
      - label: "Survey tracklets"
        style: points
        points:
          [[-146.9, 17.497, 0.15], [-139.9, 17.517, 0.15], [-52, 16.859, 0.15], [-22, 16.185, 0.21]]
      - label: "DECam"
        style: points
        points:
          [[299.6, 17.998, 0.066], [356.7, 17.956, 0.102]]
reproduce:
  command: DE440S=de440s.bsp python3 findings/code/c087xf5-active-candidate/refit.py
  files:
  - path: findings/code/c087xf5-active-candidate/observations.csv
    label: All positions, with weights and exclusions
  - path: findings/code/c087xf5-active-candidate/stations.csv
    label: Observatory coordinates
  - path: findings/code/c087xf5-active-candidate/seeds.json
    label: Starting states for the fit
  - path: findings/code/c087xf5-active-candidate/mpc80.txt
    label: Original MPC 80-column records
  - path: findings/code/c087xf5-active-candidate/orbit.py
    label: N-body orbit fitting library
  - path: findings/code/c087xf5-active-candidate/refit.py
    label: Refits the orbit and the prediction (needs de440s.bsp)
  - path: findings/code/c087xf5-active-candidate/orbits.csv
    label: Orbital elements with uncertainties
  - path: findings/code/c087xf5-active-candidate/heldout.csv
    label: Offsets of extra positions from the orbit fitted without them
  - path: findings/code/c087xf5-active-candidate/ephemeris.csv
    label: Predicted positions with 1-sigma uncertainty
  - path: findings/code/c087xf5-active-candidate/find_orb.txt
    label: Independent Find_Orb solution
  - path: findings/code/c087xf5-active-candidate/lightcurve.csv
    label: Absolute magnitude against days from perihelion
  - path: findings/code/c087xf5-active-candidate/ztf_frames.csv
    label: Per-frame ZTF photometry
  - path: findings/code/c087xf5-active-candidate/decam.csv
    label: DECam photometry
  - path: findings/code/c087xf5-active-candidate/photometry.json
    label: All photometric and profile results
  repo: https://doi.org/10.5281/zenodo.25899960
  data_inputs: 'MPC Isolated Tracklet File; ZTF scimrefdiffimg cutouts from IRSA; DECam instcal images from the NOIRLab archive. Full data, image cutouts and analysis code: https://doi.org/10.5281/zenodo.25899960'
credit:
  observed_by: Catalina Sky Survey (V00, G96), Pan-STARRS 2 (F52), Zwicky Transient Facility, DECam programs 2022B-297190 and 2023A-881453 (DESIRT, PIs Palmese and Wang) and 2020B-0053 (PIs Narayan and Rest)
  measured_by: The surveys (ITF positions); Matt Van Horn, with analysis by the AI model Grok (ZTF and DECam measurements)
  found_by: Matt Van Horn, with analysis by the AI model Grok (linkage and brightening)
data:
  survey: MPC Isolated Tracklet File; ZTF; DECam
  release: ITF downloaded 2027-01-02; public ZTF difference images from IRSA; NOIRLab Astro Data Archive
  usage_rules: Public data. Credit the observing surveys, the MPC, ZTF and NOIRLab.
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
An object about a kilometer across, on an 11-year orbit, gave off more than five times its usual light as it passed closest to the Sun in 2022. A year later it was back to normal, which hints that it briefly behaved like a comet.

## Introduction
Some bodies on Jupiter-family orbits show activity only as a change in brightness. C087XF5 was linked from four tracklets in the MPC Isolated Tracklet File spanning 125 days.

## Methods
The orbit predicted positions in 2023 DECam images, where the object appears 4″ away (1σ uncertainty 14″). Forced photometry on 150 ZTF difference images and 28 DECam images was reduced to absolute magnitude H with G = 0.15. Uncertainties come from resampling nights, and known asteroids in the same ZTF exposures served as controls.

## Results
H went from 18.03 ± 0.14 in late 2021 to 16.16 ± 0.14 just after perihelion on 2022-03-24, a 6.4σ change. It is 1.8 mag in r alone and 1.7 mag without phase correction, 11 of 12 post-perihelion nights lie above the earlier level, and control asteroids shift by 0.1 mag. DECam gives H = 17.98 ± 0.05 in 2023, implying a diameter of 0.9–1.5 km for albedos of 0.14–0.05.

## Discussion
No coma is resolved (2.67 ± 0.19″ against 2.50″), but the post-perihelion stack has S/N 8 at 3.1 au from Earth. The viewing aspect changed by about 40°, and a change this large from shape alone would be extreme. Four lone, faint DECam detections were left out of the orbit. Photometry and deep imaging in late 2032, when V ≈ 21.5 is expected if quiet and 19.7 if active, would settle it. Full analysis: [research note](https://doi.org/10.5281/zenodo.25899960).
