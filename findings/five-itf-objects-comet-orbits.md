---
id: five-itf-objects-comet-orbits
name: Five objects on comet-like orbits from the ITF
batch_count: 5
short_description: Five overlooked objects that travel on long, stretched orbits like comets
claim: Five candidate linkages in the MPC Isolated Tracklet File give orbits with periods of 9–49 years and Tisserand parameters of 2.2–2.8, including 2010 HW38, previously catalogued as a Jupiter Trojan and now on a 48.7-year orbit.
claim_type: link
status: candidate
kind: asteroid
uat:
- Centaur group
- Asteroid dynamics
- Comet nuclei
moving: true
discoverer: Matt Van Horn (@mvanhorn)
discovered_date: '2027-01-02'
viewer: solar-orbit
images:
  cutout: findings/assets/five-itf-objects-comet-orbits/cutout.webp
  cutout_label: P222JGF · DECam stack, 5 frames, 2026-03
  crosshair: true
  fov_arcsec: 21
coords:
  ra_deg: 133.694329
  dec_deg: 21.445217
  epoch_mjd: 60643.50552
identifiers:
- P222JGF
- CCVVE32
- CPGHXUZ
- C13M155
- 7T164F6
- 8S95851
- 8Y38B4C
- 9ABCE15
- 9B3E77A
- 8T0CAEA
- 8U13FC4
- 8V1C681
- 8X2B930
- 2010 HW38
- NB5008
- NBBh0n
- UX2AF56
- UY2E808
- 2010 RV149
- C0WXRC2
- C0ZN9D2
- H214083
- H469760
summary_rows:
- label: P222JGF
  value: P 45.2 yr · q 3.17 au · i 6.1°
  dim: 7 nights over 475 d · H 16.6
- label: 8S95851
  value: P 42.3 yr · q 2.96 au · i 16.5°
  dim: 5 nights over 464 d · H 14.7
- label: 8T0CAEA = 2010 HW38
  value: P 48.7 yr · q 2.72 au · i 21.9°
  dim: 8 nights over 563 d · H 14.9
- label: NB5008
  value: P 14.2 yr · q 2.38 au · i 23.1°
  dim: 8 nights over 71 d · H 17.0
- label: C0WXRC2 = 2010 RV149
  value: P 9.3 yr · q 2.26 au · i 2.4°
  dim: 9 nights over 3,362 d · H 18.4
viewer_data:
  orbits_file: findings/code/five-itf-objects-comet-orbits/catalog.csv
reproduce:
  command: DE440S=de440s.bsp python3 findings/code/five-itf-objects-comet-orbits/refit.py
  files:
  - path: findings/code/five-itf-objects-comet-orbits/observations.csv
    label: All positions, with weights and exclusions
  - path: findings/code/five-itf-objects-comet-orbits/stations.csv
    label: Observatory coordinates
  - path: findings/code/five-itf-objects-comet-orbits/seeds.json
    label: Starting states for the fit
  - path: findings/code/five-itf-objects-comet-orbits/mpc80.txt
    label: Original MPC 80-column records
  - path: findings/code/five-itf-objects-comet-orbits/orbit.py
    label: N-body orbit fitting library
  - path: findings/code/five-itf-objects-comet-orbits/refit.py
    label: Refits the orbit and the prediction (needs de440s.bsp)
  - path: findings/code/five-itf-objects-comet-orbits/orbits.csv
    label: Orbital elements with uncertainties
  - path: findings/code/five-itf-objects-comet-orbits/heldout.csv
    label: Offsets of extra positions from the orbit fitted without them
  - path: findings/code/five-itf-objects-comet-orbits/ephemeris.csv
    label: Predicted positions with 1-sigma uncertainty
  - path: findings/code/five-itf-objects-comet-orbits/find_orb.txt
    label: Independent Find_Orb solution
  - path: findings/code/five-itf-objects-comet-orbits/catalog.csv
    label: Catalog of the five objects
  - path: findings/code/five-itf-objects-comet-orbits/decam.csv
    label: DECam photometry of P222JGF
  - path: findings/code/five-itf-objects-comet-orbits/ps1.csv
    label: Pan-STARRS 1 detections
  - path: findings/code/five-itf-objects-comet-orbits/sdss.csv
    label: SDSS detection of 2010 HW38
  - path: findings/code/five-itf-objects-comet-orbits/wise.csv
    label: WISE detections of 2010 HW38
  - path: findings/code/five-itf-objects-comet-orbits/photometry.json
    label: Photometric results
  - path: findings/code/five-itf-objects-comet-orbits/comparable.csv
    label: Comparable known asteroids from JPL
  repo: https://doi.org/10.5281/zenodo.25900933
  data_inputs: 'MPC Isolated Tracklet File and MPC observations; PS1 DR2 detection catalog; SDSS DR17 PhotoObjAll; WISE allsky_4band_p1bs_psd; DECam and ZTF images. Full data, image cutouts and analysis code: https://doi.org/10.5281/zenodo.25900933'
credit:
  observed_by: Catalina Sky Survey and Mt. Lemmon Survey (703, G96, V00), Pan-STARRS 1 and 2, Spacewatch (691), Subaru Telescope (T09), WISE (C51), Sloan Digital Sky Survey (645), Magdalena Ridge Observatory (H01), ZTF, DECam program 2024B-763968
  measured_by: The surveys and, for the Subaru tracklets, volunteers of the COIAS citizen science project; Matt Van Horn, with analysis by the AI model Grok (archival measurements)
  found_by: Matt Van Horn, with analysis by the AI model Grok (linkages)
data:
  survey: MPC Isolated Tracklet File; ZTF; DECam; Pan-STARRS 1; SDSS; WISE
  release: ITF downloaded 2027-01-02; PS1 DR2; SDSS DR17; WISE All-Sky single exposures; NOIRLab archive; IRSA
  usage_rules: Public data. Credit the observing surveys, COIAS and the MPC.
known_check:
  date: '2027-01-02'
  sources:
  - MPC orbit catalog (MPCORB) and comet elements, propagated with planetary perturbations
  - MPC near-duplicate observation service
  - JPL Small-Body Database (asteroids and comets)
  - Observations of single-opposition catalogued asteroids
  - Skydex, by tracklet identifier and orbit
  - Zenodo and OpenAlex, by tracklet identifier
  result: 2010 HW38 and 2010 RV149 are the short-arc catalogued objects identified here. No counterpart was found for the other three. Embargoed lists of ITF linkages on Zenodo (for example 10.5281/zenodo.25872199) could not be checked.
reported_to: Submitted to the Minor Planet Center identifications service on 2027-01-02 13:32 UTC; receipt acknowledged without a reference number; pending
---

## Plain-language summary
Joining scattered sightings in a public asteroid archive revealed five objects on long, stretched orbits of the kind comets follow. One had been filed as an asteroid sharing Jupiter's path and turns out to take 49 years to circle the Sun.

## Introduction
Inactive bodies on comet-like orbits are uncommon: JPL lists 14 asteroids with q = 2.3–3.5 au, periods of 30–70 years, i < 30° and arcs over 30 days. These five come from the same search that produced [C0TLKZ2](https://skydex.org/c0tlkz2-comet-candidate), [C087XF5](https://skydex.org/c087xf5-active-candidate) and [P10CifN](https://skydex.org/p10cifn-neo-comet-orbit).

## Methods
Tracklets were linked and fitted with planetary perturbations, then extended with DECam, Pan-STARRS 1, SDSS and ZTF archival data. Find_Orb reproduces every orbit. Of 340 chance linkages from scrambled copies of the archive, one passed the acceptance threshold; P222JGF fell below it and rests on independent confirmation.

## Results
| Object | Nights | Arc (d) | q (au) | e | i (°) | P (yr) | H | Next look |
|---|---|---|---|---|---|---|---|---|
| P222JGF | 7 | 475 | 3.172 | 0.750 | 6.1 | 45.2 | 16.6 | 2027-06-09 |
| 8S95851 | 5 | 464 | 2.962 | 0.756 | 16.5 | 42.3 | 14.7 | 2050-11-08 |
| 8T0CAEA = 2010 HW38 | 8 | 563 | 2.721 | 0.796 | 21.9 | 48.7 | 14.9 | 2059-01-03 |
| NB5008 | 8 | 71 | 2.381 | 0.594 | 23.1 | 14.2 | 17.0 | 2027-11-27 |
| C0WXRC2 = 2010 RV149 | 9 | 3,362 | 2.256 | 0.489 | 2.4 | 9.3 | 18.4 | 2028-07-20 |

P222JGF appears in stacked ZTF images (S/N 8.3) and in five 2026 DECam images 41″ from the prediction (1σ 50″). 2010 HW38 also appears in SDSS data from 2008 and Pan-STARRS 1 data from 2010, under 2″ from the earlier prediction, and WISE thermal emission gives it a diameter near 7 km. Eleven Pan-STARRS 1 detections shrink the 2027 uncertainty for NB5008 from 6.6° to 0.9°. 2010 RV149 shows constant brightness in 161 ZTF images, and a 2019-11-29 tracklet now filed under 2019 VK69 fits it to 0.1″.

## Discussion
None shows resolved activity. 8S95851 has no confirmed archival detection, and its 2007 night and the reassigned 2019 VK69 tracklet need manual action by the MPC. Three lone, faint Pan-STARRS detections were excluded. The next tests are P222JGF in June 2027 (V ≈ 24.2), NB5008 in late 2027 (V ≈ 19.8) and 2010 RV149 in mid-2028 (V ≈ 20.9, 1σ 24″). Full analysis: [research note](https://doi.org/10.5281/zenodo.25900933).

## Corrections
- 2027-01-02: Added six SDSS and Pan-STARRS 1 positions of 2010 HW38, which change its period from 48.64 to 48.70 yr and move its 2059 prediction by 6°. Linked version 2 of the research note. The other four orbits are unchanged.
