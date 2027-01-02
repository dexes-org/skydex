---
id: k-dwarf-warm-dust-gone-2026
name: "The bright infrared excess of a K dwarf faded until none was left at 2.4 to 5 micron in 2026"
short_description: "An orange dwarf 3 to 5 times too bright at 4.6 micron from 2010 to 2024 shows no excess there by August 2026"
claim: "The K dwarf (213 pc) was 3 to 5 times brighter at 4.6 micron than its bare photosphere from 2010 to early 2024. SPHEREx shows 2.3 times in August 2025, 1.2 times in February 2026 and 0.98 times in August and September 2026: no excess is left between 2.4 and 5 micron, to within about 10 percent of the star. Warm dust that dispersed or cooled is the most likely cause. Colder dust cannot be excluded."
claim_type: candidate
kind: vanishing-infrared-excess
uat:
  - Circumstellar dust
  - Debris disks
  - Infrared excess
moving: false
discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2026-12-24"
viewer: data-plot
coords:
  ra_deg: 58.83068
  dec_deg: 47.35326
  epoch_mjd: null
identifiers:
  - "Gaia DR4 246657089893122176"
  - "Gaia DR3 246657089893122176"
summary_rows:
  - label: 2010, at 4.6 micron
    value: "4.9 times the bare star"
    dim: "AllWISE"
  - label: February 2024
    value: "3.2 times"
    dim: "NEOWISE"
  - label: August and September 2026
    value: "0.98 times"
    dim: "SPHEREx, error about 0.1"
  - label: visible light 2014 to 2020
    value: "scatter 0.8 %, all within 3 %"
    dim: "Gaia DR4"
  - label: distance
    value: "213 pc"
    dim: "Gaia DR4"
viewer_data:
  export_pill: "Infrared light"
  plot:
    made_from: {"file": "findings/code/k-dwarf-warm-dust-gone-2026/brightness.csv", "x": "year", "y": ["times_4p6"], "err": "error_4p6", "by": "source"}
    mode: timeseries
    y_ref: 1
    x_label: "Year"
    y_label: "Light at 4.6 micron (the bare star = 1)"
    series:
      - label: "AllWISE 2010"
        color: "#6b7280"
        style: points
        points:
          - [2010.4, 4.911, 0.03]
      - label: "NEOWISE"
        color: "#dc2626"
        style: points
        points:
          - [2014.146, 4.108, 0.046]
          - [2014.669, 4.325, 0.041]
          - [2015.132, 4.146, 0.04]
          - [2015.66, 3.914, 0.042]
          - [2016.113, 4.146, 0.041]
          - [2016.664, 3.649, 0.037]
          - [2017.117, 3.771, 0.038]
          - [2017.661, 4.817, 0.047]
          - [2018.095, 4.639, 0.045]
          - [2018.659, 4.108, 0.041]
          - [2019.092, 3.798, 0.038]
          - [2019.663, 3.373, 0.036]
          - [2020.092, 4.594, 0.044]
          - [2020.66, 3.832, 0.039]
          - [2021.094, 3.458, 0.038]
          - [2021.662, 3.298, 0.032]
          - [2022.093, 3.703, 0.035]
          - [2022.663, 3.319, 0.032]
          - [2023.096, 3.266, 0.03]
          - [2023.661, 2.935, 0.029]
          - [2024.094, 3.212, 0.035]
      - label: "SPHEREx"
        color: "#2563eb"
        style: points
        points:
          - [2025.66, 2.315, 0.07]
          - [2026.11, 1.24, 0.07]
          - [2026.65, 0.984, 0.07]
reproduce:
  command: "python3 findings/code/k-dwarf-warm-dust-gone-2026/recompute.py"
  files:
    - path: findings/code/k-dwarf-warm-dust-gone-2026/brightness.csv
      label: Brightness at 3.4 and 4.6 micron, one row a visit
    - path: findings/code/k-dwarf-warm-dust-gone-2026/gaia_dr4_epochs.csv
      label: Gaia DR4 brightness visits
    - path: findings/code/k-dwarf-warm-dust-gone-2026/neowise_visits.py
      label: NEOWISE measurement program
    - path: findings/code/k-dwarf-warm-dust-gone-2026/recompute.py
      label: Prints the quoted numbers
    - path: findings/code/k-dwarf-warm-dust-gone-2026/spherex.csv
      label: SPHEREx by season and wavelength, in units of the bare star
    - path: findings/code/k-dwarf-warm-dust-gone-2026/spherex_images.csv
      label: Every SPHEREx image used
    - path: findings/code/k-dwarf-warm-dust-gone-2026/spherex_photometry.py
      label: SPHEREx measurement program
  repo: null
  data_inputs: "AllWISE, NEOWISE-R single exposures, SPHEREx level 2 images (public Amazon copies at IRSA), 2MASS, Gaia DR4"
credit:
  observed_by: "WISE/NEOWISE, SPHEREx, Gaia, 2MASS"
  measured_by: "Danielius Stasiulis, with Claude (Anthropic)"
  found_by: "Danielius Stasiulis, with Claude (Anthropic). The star stands before in automatic lists by G. Marton et al. (2016), M. Vioque et al. (2020) and Z. Kang et al. (2025). Comparable searches and events: Y. Kochenin (gaia-dr4-anomalies), L. Flink (Zenodo 25410197), T. Lehmann, M. Adkisson and Hendrik (Skydex), A. Canli (Zenodo 25576054)"
data:
  survey: "AllWISE, NEOWISE-R, SPHEREx, Gaia"
  release: "NEOWISE-R 2024, SPHEREx DR1 and QR3, Gaia DR4"
  usage_rules: "Public data"
known_check:
  date: "2027-01-02"
  sources: ["Skydex", "VarWISE", "VSX", "ATLAS 2018", "ASAS-SN", "ZTF", "SIMBAD variables and doubles", "GitHub", "Zenodo", "Kang 2025 (unTimely variables)", "Marton 2016", "warm-dust star lists"]
  result: "We found no earlier report of the loss of this infrared excess. The star is in automatic lists: as an infrared variable up to 2020 (Kang et al. 2025, arXiv 2511.22071) and as dusty (Marton et al. 2016, Vioque et al. 2020). Read: the newest Skydex (2 January 2027), VarWISE, VSX, ATLAS 2018, ASAS-SN and ZTF variable lists, in all 97 star lists kept at home; SIMBAD variables and doubles, GitHub gaia-dr4-anomalies, gaia-dr4-scatterer-search and sci-archive, Zenodo works found up to 26 December 2026; and as whole tables Kang et al. 2025, Marton et al. 2016, Cotten and Song 2016, Patel et al. 2014, Cruz-Saenz de Miera et al. 2014, Theissen and West 2014, Contardo and Hogg 2024, the SPICY list and the young stars of Park et al. 2021. Not read: NASA ADS; galah_lach2026, arXiv 2612.47172, SCoPe, LAMOST Li 2021, the Gaia DR4 automatic classes, ExoFOP; SIMBAD objects that are not variable or double; VizieR tables that appeared after 24 December 2026; Zenodo 25860480 and other works after 26 December 2026 were only looked through by title."
reported_to: "not yet"
---

## Plain-language summary
This orange star was 3 to 5 times brighter in infrared light than a bare star of its kind from 2010 to early 2024. By August 2026 that extra light was gone at the wavelengths we can see. Warm dust close to the star is the most likely source: it may have thinned out, fallen in or cooled. In visible light the star stayed steady from 2014 to 2020, the years Gaia covers.

## Methods
NEOWISE single exposures of 2014 to 2024 were reduced to one median a visit and compared with stars of like brightness in the same exposures. SPHEREx level 2 images were measured with plain apertures (radius 2 pixels), each divided by stars of the same colour at the same wavelength in the same image. Two separate checks repeated the measurement with their own programs and agree. The second used no model of the star: against the same 78 to 124 neighbour stars, the 2010 brightness at 4.6 micron was about 2.1 times that of August 2025, 3.9 times that of February 2026 and 4.9 times that of August and September 2026. Four SPHEREx images have pixels beside the star spoiled by cosmic rays and flagged by the mission. They are marked in the table of images; each season is a median, which such single images hardly move.

## Results
| Year | Source | 4.6 micron, the bare star = 1 |
|---|---|---|
| 2010.40 | AllWISE | 4.91 ± 0.03 |
| 2014.15 | NEOWISE | 4.11 ± 0.05 |
| 2014.67 | NEOWISE | 4.33 ± 0.04 |
| 2015.13 | NEOWISE | 4.15 ± 0.04 |
| 2015.66 | NEOWISE | 3.91 ± 0.04 |
| 2016.11 | NEOWISE | 4.15 ± 0.04 |
| 2016.66 | NEOWISE | 3.65 ± 0.04 |
| 2017.12 | NEOWISE | 3.77 ± 0.04 |
| 2017.66 | NEOWISE | 4.82 ± 0.05 |
| 2018.10 | NEOWISE | 4.64 ± 0.04 |
| 2018.66 | NEOWISE | 4.11 ± 0.04 |
| 2019.09 | NEOWISE | 3.80 ± 0.04 |
| 2019.66 | NEOWISE | 3.37 ± 0.04 |
| 2020.09 | NEOWISE | 4.59 ± 0.04 |
| 2020.66 | NEOWISE | 3.83 ± 0.04 |
| 2021.09 | NEOWISE | 3.46 ± 0.04 |
| 2021.66 | NEOWISE | 3.30 ± 0.03 |
| 2022.09 | NEOWISE | 3.70 ± 0.04 |
| 2022.66 | NEOWISE | 3.32 ± 0.03 |
| 2023.10 | NEOWISE | 3.27 ± 0.03 |
| 2023.66 | NEOWISE | 2.94 ± 0.03 |
| 2024.09 | NEOWISE | 3.21 ± 0.04 |
| 2025.66 | SPHEREx 4.5-5.05 micron | 2.31 ± 0.07 |
| 2026.11 | SPHEREx 4.5-5.05 micron | 1.24 ± 0.07 |
| 2026.65 | SPHEREx 4.5-5.05 micron | 0.98 ± 0.07 |

## Discussion
- **What was known.** The dust itself is not our finding: automatic lists of young-star candidates by Marton et al. (2016) and Vioque et al. (2020) contain the star, and the GitHub project gaia-dr4-scatterer-search (December 2026) marks its infrared excess as "explained". The automatic list of infrared variables by Kang et al. (2025, data to 2020) has the star with an amplitude of 0.51 mag at 4.6 micron, so its variability was listed too. We found no earlier report of the fading of 2025 and 2026.
- **Gone, or only colder?** The data end at 5 micron. Dust cooled to about 300 K or less would not show, so "gone" holds only for warm dust.
- **Not steady before.** The glow also rose in 2017 and early 2020, so the decline was not smooth, and it may return.
- **The star.** Its 8.4 day rotation, steady Gaia velocity and the lack of H-alpha emission in Gaia data speak against a very young star that still gathers gas, but its age is unknown and there is no good spectrum.
- **Comparable case.** TYC 8241-2652-1 (Melis et al. 2012) lost its dust in about two years.
- **Baseline.** The level of the bare star comes from 2MASS and from 1,104 stars of the same colour; it is good to about 5 to 7 percent.
- **Decisive test.** An optical spectrum (lithium, H-alpha) for the age, and observations beyond 5 micron for the dust.
