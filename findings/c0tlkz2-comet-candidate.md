---
id: c0tlkz2-comet-candidate
name: C0TLKZ2 (comet candidate)
short_description: A faint, fuzzy object on an 11-year orbit that looks like an overlooked comet
claim: Five unlinked tracklets from 2019 fit an 11.3-year Jupiter-family orbit, and 181 stacked ZTF images show an extended profile (4.1 ± 0.3″ FWHM against 2.5″ for asteroids), making C0TLKZ2 a comet candidate.
claim_type: link
status: candidate
kind: comet
uat:
- Short period comets
- Comae
- Comets
moving: true
discoverer: Matt Van Horn (@mvanhorn)
discovered_date: '2027-01-02'
viewer: data-plot
images:
  cutout: findings/assets/c0tlkz2-comet-candidate/cutout.webp
  cutout_label: ZTF g+r stack, 181 frames, 2019-07 to 2020-03
  crosshair: true
  fov_arcsec: 41
  cutouts:
  - src: findings/assets/c0tlkz2-comet-candidate/cutout.webp
    label: C0TLKZ2 · ZTF stack, 181 frames
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/c0tlkz2-comet-candidate/asteroids.webp
    label: 'Comparison: asteroids in the same frames'
    crosshair:
    - 0.5
    - 0.5
coords:
  ra_deg: 49.309458
  dec_deg: 19.74575
  epoch_mjd: 58672.45415
identifiers:
- C0TLKZ2
- P20QoIe
- C15MX12
- C1JP852
- C1M5UV2
summary_rows:
- label: orbit
  value: q 1.979 au · e 0.607 · i 4.9° · P 11.30 yr
  dim: Tisserand 2.59 · perihelion 2019-05-31
- label: arc
  value: 20 positions on 5 nights over 165 d
  dim: 2019-07-08 to 2019-12-20 · rms 0.38″
- label: width
  value: 4.06 ± 0.26″
  dim: asteroids 2.53 ± 0.05″ · S/N 17.5
- label: next look
  value: 2030-10-03 · V 18.9
  dim: 1σ uncertainty 29′ · next perihelion 2030-10-03
viewer_data:
  plot:
    made_from: {"file": "findings/code/c0tlkz2-comet-candidate/profile.csv", "x": "radius_arcsec", "line": ["c0tlkz2", "asteroids"]}
    mode: "scatter"
    x_label: "Distance from center (arcsec)"
    y_label: "Relative brightness"
    series:
      - label: "C0TLKZ2"
        style: line
        points:
          [[0.5, 1], [1.5, 0.7823], [2.5, 0.3962], [3.5, 0.1688], [4.5, 0.1013], [5.5, 0.0673], [6.5, 0.0452], [7.5, 0.0267],
           [8.5, 0.0151]]
      - label: "Asteroids in the same images"
        style: line
        points:
          [[0.5, 1], [1.5, 0.469], [2.5, 0.1254], [3.5, 0.0377], [4.5, 0.0013], [5.5, -0.002], [6.5, -0.0074], [7.5, -0.0014],
           [8.5, -0.0023]]
reproduce:
  command: DE440S=de440s.bsp python3 findings/code/c0tlkz2-comet-candidate/refit.py
  files:
  - path: findings/code/c0tlkz2-comet-candidate/observations.csv
    label: All positions, with weights and exclusions
  - path: findings/code/c0tlkz2-comet-candidate/stations.csv
    label: Observatory coordinates
  - path: findings/code/c0tlkz2-comet-candidate/seeds.json
    label: Starting states for the fit
  - path: findings/code/c0tlkz2-comet-candidate/mpc80.txt
    label: Original MPC 80-column records
  - path: findings/code/c0tlkz2-comet-candidate/orbit.py
    label: N-body orbit fitting library
  - path: findings/code/c0tlkz2-comet-candidate/refit.py
    label: Refits the orbit and the prediction (needs de440s.bsp)
  - path: findings/code/c0tlkz2-comet-candidate/orbits.csv
    label: Orbital elements with uncertainties
  - path: findings/code/c0tlkz2-comet-candidate/ephemeris.csv
    label: Predicted positions with 1-sigma uncertainty
  - path: findings/code/c0tlkz2-comet-candidate/find_orb.txt
    label: Independent Find_Orb solution
  - path: findings/code/c0tlkz2-comet-candidate/profile.csv
    label: Radial brightness profiles of C0TLKZ2 and comparison asteroids
  - path: findings/code/c0tlkz2-comet-candidate/subsets.csv
    label: Profile width in subsets of the data
  - path: findings/code/c0tlkz2-comet-candidate/lightcurve.csv
    label: Binned ZTF light curve
  - path: findings/code/c0tlkz2-comet-candidate/ztf_frames.csv
    label: Per-frame ZTF photometry
  - path: findings/code/c0tlkz2-comet-candidate/photometry.json
    label: All photometric and profile results
  repo: https://doi.org/10.5281/zenodo.25899960
  data_inputs: 'MPC Isolated Tracklet File (https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz); ZTF scimrefdiffimg cutouts from IRSA. Full data, image cutouts and analysis code: https://doi.org/10.5281/zenodo.25899960'
credit:
  observed_by: Mt. Lemmon Survey (G96), Pan-STARRS 2 (F52), Zwicky Transient Facility
  measured_by: The surveys (ITF positions); Matt Van Horn, with analysis by the AI model Grok (ZTF photometry)
  found_by: Matt Van Horn, with analysis by the AI model Grok (linkage and activity)
data:
  survey: MPC Isolated Tracklet File; ZTF
  release: ITF downloaded 2027-01-02; public ZTF difference images from IRSA
  usage_rules: Public data. Credit the observing surveys, the MPC and ZTF.
known_check:
  date: '2027-01-02'
  sources:
  - MPC orbit catalog (MPCORB) and comet elements, propagated with planetary perturbations
  - MPC near-duplicate observation service
  - JPL Small-Body Database (asteroids and comets)
  - Observations of single-opposition catalogued asteroids
  - Skydex, by tracklet identifier and orbit
  - Zenodo and OpenAlex, by tracklet identifier
  result: No catalogued asteroid or comet matches. The orbit resembles that of 137P/Shoemaker-Levy 2, which was elsewhere in 2019. Embargoed lists of ITF linkages on Zenodo (for example 10.5281/zenodo.25872199) could not be checked.
reported_to: Submitted to the Minor Planet Center identifications service on 2027-01-02 13:32 UTC; receipt acknowledged without a reference number; pending
---

## Plain-language summary
Five sightings left unmatched in a public asteroid archive since 2019 belong to one object that circles the Sun every 11 years. In combined images from another telescope it looks slightly fuzzy, the way a faint comet does.

## Introduction
Weakly active Jupiter-family comets can pass through survey pipelines as asteroids when each sighting is isolated. C0TLKZ2 turned up in a search of 2.2 million tracklets in the MPC Isolated Tracklet File.

## Methods
The orbit was fitted with planetary perturbations and checked with Find_Orb. 181 ZTF difference images on 87 nights were stacked along the predicted track and compared with 58 known asteroids measured the same way in the same exposures. Controls were 130 injected point sources of equal brightness and the same measurements at offset positions.

## Results
The source is detected at S/N 17.5, 0.25″ from the prediction. Its FWHM is 4.06 ± 0.26″ against 2.53 ± 0.05″ for asteroids, and no injected point source exceeds 2.75″. Excess light 3–6″ from the center is significant at 4.3σ, and the broadening holds in both bands, in separate parts of the season and after dropping the ten strongest frames. Absolute magnitude fades by 12 ± 2 mag per dex in heliocentric distance under an asteroidal phase law, or 9 ± 4 when the phase slope is fitted too.

## Discussion
The extension shows only in stacks of many nights, and no tail is detected beyond 6″. Distance and phase angle are correlated here, so the fading is weak support. Much of the track crosses the Galactic plane, though the excess persists at |b| > 12°. The decisive test is imaging around the next perihelion on 2030-10-03, when it should reach about magnitude 19 near opposition with a 1σ uncertainty of 29′. Full analysis: [research note](https://doi.org/10.5281/zenodo.25899960).
