---
id: decam-retrograde-object-and-centaur
name: "OS16, a backwards-orbiting icy body"
batch_count: 2
short_description: "A new object that circles the Sun backwards beyond Saturn, and a new Centaur (both candidates)"
claim: "OS16, a candidate found in the public OrbitSift-D25 catalogue of Dark Energy Camera detections, circles the Sun backwards: 60 detections on 5 nights from July to September 2021 give an inclination of 143.1 ± 0.1° and a closest approach to the Sun of 14.81 ± 0.01 au. A second candidate, OS17, is a Centaur with a = 23.5 ± 0.2 au and an inclination of 31.8°, seen on 6 nights from January to March 2022. Neither is in the lists of known objects we checked."
claim_type: new discovery
kind: centaur
uat:
  - Centaur group
  - Trans-Neptunian objects
  - Small Solar System bodies
moving: true
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2027-01-02"
viewer: solar-orbit
viewer_data:
  el: {a: 98.0, e: 0.84887, i: 143.0349, node: 348.7323, peri: 359.5607, M0: -0.10804, n: 0.00101591, epoch: 2459460.5}
  obs_jd: [2459409.93, 2459410.85, 2459438.83, 2459467.63, 2459468.6]
images:
  cutouts:
    - src: "findings/assets/decam-retrograde-object-and-centaur/move1.webp"
      label: "OS16 · DECam VR · 2021-09-10 01:58 UT"
      crosshair: [0.190, 0.427]
    - src: "findings/assets/decam-retrograde-object-and-centaur/move2.webp"
      label: "OS16 · DECam VR · 2021-09-10 02:45 UT"
      crosshair: [0.380, 0.474]
    - src: "findings/assets/decam-retrograde-object-and-centaur/move3.webp"
      label: "OS16 · DECam VR · 2021-09-10 03:25 UT"
      crosshair: [0.539, 0.513]
    - src: "findings/assets/decam-retrograde-object-and-centaur/move4.webp"
      label: "OS16 · DECam VR · 2021-09-10 04:36 UT"
      crosshair: [0.830, 0.584]
  fov_arcsec: 56
coords:
  ra_deg: 352.635177
  dec_deg: -5.127738
  epoch_mjd: 59467.11527
identifiers: ["OS16", "OS17"]
summary_rows:
  - label: OS16 orbit
    value: "i = 143.1 ± 0.1°"
    dim: "backwards; a about 100 au (90 to 115), closest to the Sun 14.81 ± 0.01 au"
  - label: OS16 observed
    value: "5 nights, 60 detections"
    dim: "2021-07-13 to 2021-09-10, magnitude about 24.2 (VR)"
  - label: OS17 orbit
    value: "a = 23.5 ± 0.2 au"
    dim: "Centaur; e = 0.51, i = 31.8°, closest to the Sun 11.5 au"
  - label: OS17 observed
    value: "6 nights, 21 detections"
    dim: "2022-01-25 to 2022-03-08, magnitude about 23.8"
  - label: Seen in a second year
    value: "neither"
    dim: "both are missing from later CFHT images"
reproduce:
  command: "python3 findings/code/decam-retrograde-object-and-centaur/fit_orbits.py"
  files:
    - path: findings/code/decam-retrograde-object-and-centaur/fit_orbits.py
      label: "Fits both orbits and predicts each night from the others"
    - path: findings/code/decam-retrograde-object-and-centaur/positions_os16.csv
      label: "OS16 detections"
    - path: findings/code/decam-retrograde-object-and-centaur/positions_os17.csv
      label: "OS17 detections"
    - path: findings/code/decam-retrograde-object-and-centaur/states.json
      label: "Starting orbits, the Sun and giant planets"
  repo: null
  data_inputs: "OrbitSift-D25, https://doi.org/10.5281/zenodo.25800843; real-or-junk scores, https://huggingface.co/tangata/orbitsift-d25-real-or-junk; CFHT MegaCam images 2810054 and 2810055 (OS16) and 2877721 to 2877723 (OS17) from the Canadian Astronomy Data Centre"
credit:
  observed_by: "The Dark Energy Camera on the Blanco telescope at CTIO (NSF NOIRLab), programs 2019A-0308 and 2019A-0337, and MegaCam on the Canada-France-Hawaii Telescope"
  measured_by: "Gioele Cerati (OrbitSift-D25 catalogue) and Misha Sychoff (@TangataNui, network that scores its detections). Orbits by Wentao Li, with AI assistance from Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from Claude Opus 5.6 (Anthropic)"
data:
  survey: "DECam and CFHT MegaCam public archives"
  release: "OrbitSift-D25 (Zenodo 10.5281/zenodo.25800843)"
  usage_rules: "Catalogue and scores CC BY 4.0. The catalogue's Gaia-based column is CC BY-NC; we used it only to skip detections on known stars, and none of it is published here."
known_check:
  date: "2027-01-02"
  sources:
    - "Minor Planet Center distant-object list, comets and unidentified observations"
    - "Distant-object lists of Cerati, Huang et al., Giorgi and Landi"
    - "All Skydex pages, and the data files of those about the Solar System"
  result: "No match in any list of known objects. Another team's 17 sightings of OS16 from 9 September 2021 (local date; station W84, label IWY51Rx) are in the Minor Planet Center's unidentified file, not linked to an orbit."
reported_to: "not yet"
---

## Plain-language summary

We found a faint icy body, OS16, that circles the Sun in the opposite direction to the planets and never comes closer to the Sun than about 15 times Earth's distance. Of the 10,687 distant objects listed by the Minor Planet Center, only 180 go backwards, and only 22 of those stay beyond Saturn's distance; the same search also turned up a new Centaur, OS17, between Saturn and Uranus.

## Introduction

The planets formed from one rotating disk, so a body that goes the other way must have been turned around or come from elsewhere, and where the distant ones come from [is still debated](https://arxiv.org/abs/1608.01808). Each new one helps to test the ideas.

## Methods

We searched [OrbitSift-D25](https://doi.org/10.5281/zenodo.25800843), a public catalogue of Dark Energy Camera detections, a second time after our [first search](https://skydex.org/decam-saturn-trojan-candidate-and-outer-solar-system-finds). This time we first removed likely false detections with [Misha Sychoff's network](https://huggingface.co/tangata/orbitsift-d25-real-or-junk), then linked the rest across nights and fitted orbits under the pull of the Sun and giant planets. The same search on a scrambled sky, which holds no real objects, gave no link with an evidence score above 22.1; OS16 scores 33 and OS17 scores 41. We then looked for both in the camera images themselves.

## Results

**OS16.** The object is at the predicted place in the real images of all four nights we opened, with a signal of 10 to 25 sigma when the images of a night are added along its path. The orbit has a = 98 au (68% range 89 to 113), e = 0.85 and i = 143.0 ± 0.1°; a second fit, with the attached code and the catalogue's own positions, gives a = 107 au (101 to 116) and i = 143.1°. It was nearly at its closest point to the Sun, 14.81 au, when it was seen. At 4% to 10% reflectivity it would be about 13 to 20 km across.

![Four image tiles, from July, August and September 2021, each with OS16 as a bright dot in the center.](findings/assets/decam-retrograde-object-and-centaur/four-nights.webp)

**OS17.** This is a Centaur, an icy body on an unstable orbit among the giant planets. It was 11.8 au from the Sun, and would be about 10 to 16 km across for the same reflectivities. It appears in the images of all four nights we opened, and the spots where it was on 27 January and 6 March are empty on other nights.

![Six image tiles from January and March 2022. The top four show OS17 in the center, and the lower two show the same places empty on another night.](findings/assets/decam-retrograde-object-and-centaur/centaur.webp)

| Object | Nights | Seen | Distance (au) | Closest to Sun (au) | a (au) | e | i (°) |
|---|---:|---|---:|---:|---:|---:|---:|
| OS16 | 5 | July to September 2021 | 14.8 | 14.81 | 90 to 115 | 0.85 | 143.1 |
| OS17 | 6 | January to March 2022 | 11.8 | 11.5 | 23.5 | 0.51 | 31.8 |

## Discussion

Both objects were seen in one season only, so we call them candidates. We looked for OS16 in two Canada-France-Hawaii images from October 2022, along nearly the whole line where its orbit allows it to be, and did not find it, although it should have been bright enough. It could lie in front of a star or have faded, or the link between its nights could be wrong, which we think unlikely because each night is predicted by the others to about 1 arcsecond. OS17 is also missing from three short images of June 2023, but it may be too faint for them. A sighting of either in another year would settle it. The search found no Trojan of Uranus, no object like Sedna and no visitor from outside the Solar System; we did not measure how many such objects it could have missed.
