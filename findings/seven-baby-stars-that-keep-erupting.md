---
id: seven-baby-stars-that-keep-erupting
name: "Seven erupting stars, led by MGAB-V637"
batch_count: 7
short_description: "Seven probable baby stars that flare up in infrared again and again, years apart"
claim: "Seven infrared-bright stars, three of them already listed as young stars or candidates, have each erupted at least four times since 2014, roughly 2.4 to 4.1 years apart. No repeat had been published for any of them in the sources checked. The eruptions are clear, but a regular timetable is not yet proven."
claim_type: new discovery
kind: variable-star
uat:
  - Young stellar objects
  - Eruptive variable stars
  - Variable stars
moving: false
discoverer: "Andy Turner (@a91t) with Claude (Anthropic)"
discovered_date: "2027-01-02"
viewer: data-plot
coords:
  ra_deg: 82.52205
  dec_deg: 33.48541
identifiers: ["MGAB-V637", "2MASS J05300528+3329075", "[PMD2020] YSO I 10", "SSTCOB4 J00000862+6729268"]
summary_rows:
  - {label: "Auriga (MGAB-V637)", value: "RA 82.5221, Dec +33.4854, every ~860 d"}
  - {label: "Taurus", value: "RA 88.0473, Dec +26.9857, every ~910 d"}
  - {label: "Perseus", value: "RA 61.8819, Dec +50.9884, every ~1,500 d"}
  - {label: "Cepheus", value: "RA 0.0359, Dec +67.4908, every ~1,090 d"}
  - {label: "Puppis", value: "RA 120.5495, Dec -28.2796, every ~1,030 d, next peak about Feb 2027"}
  - {label: "Circinus", value: "RA 229.0229, Dec -58.2892, every ~880 d"}
  - {label: "Carina", value: "RA 164.2107, Dec -63.0213, every ~910 d"}
credit:
  observed_by: "NEOWISE, AllWISE and SPHEREx"
  measured_by: "Andy Turner with Claude (Anthropic)"
  found_by: "Andy Turner with Claude (Anthropic)"
data:
  survey: "NEOWISE single exposures 2014 to 2024; AllWISE catalog; SPHEREx quick-release images 2025 to 2026"
  release: "Public copies at ESA, IRSA and AWS Open Data"
  usage_rules: "Public data"
known_check:
  date: "2027-01-02"
  sources: ["AAVSO VSX", "SIMBAD", "Periodic eruptive young star list (OYCAT, arXiv 2509.24876)", "VarWISE (Paz+2026)", "Variable young stars from unTimely (MNRAS 532, 2683)", "SPICY stars with NEOWISE periods (ApJS 278, 10)", "Web search", "Skydex entries"]
  result: "VSX lists the Auriga star as a young star with no period. The Taurus and Cepheus stars are listed as young star candidates. VarWISE lists the Cepheus, Perseus and Puppis stars as variable with no period. No source gives a repeat for any of the seven. The unTimely catalog of 8 million variables (arXiv 2511.22071) was not searched star by star, but its published columns hold no periods."
reported_to: "not yet"
reproduce:
  files:
    - path: findings/code/seven-baby-stars-that-keep-erupting/perseus-auriga.csv
      label: The numbers in the chart
    - path: findings/code/seven-baby-stars-that-keep-erupting/erupting.csv
      label: "Infrared brightness of all seven stars"
  data_inputs: "NEOWISE single exposures, AllWISE catalog and SPHEREx images (IRSA public cloud buckets)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/seven-baby-stars-that-keep-erupting/perseus-auriga.csv", "x": "year", "y": ["times_quiet"], "by": "star"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Infrared brightness (times quiet level)"
    series:
      - label: "Auriga"
        style: points
        points:
          [[2014.196, 1.071], [2014.72, 1.259], [2015.179, 0.83], [2015.711, 0.945], [2016.162, 1.02], [2016.708, 1.735], [2017.159, 1.372], [2017.713, 0.977],
           [2018.137, 0.994], [2018.71, 1.261], [2019.142, 2.31], [2019.707, 1.019], [2020.139, 1], [2020.712, 1.158], [2021.137, 1.304], [2021.709, 1.678],
           [2022.141, 1.156], [2022.708, 1.229], [2023.139, 1.316], [2023.712, 3.23], [2024.143, 1.413], [2025.704, 0.845], [2026.18, 2.095], [2026.707, 1.063]]
      - label: "Perseus"
        style: points
        points:
          [[2014.155, 2.5], [2014.678, 1.089], [2015.138, 1.037], [2015.668, 1.111], [2016.128, 1.091], [2016.674, 0.92], [2017.126, 1.227], [2017.671, 3.171],
           [2018.104, 3.317], [2018.669, 1.305], [2019.101, 0.998], [2019.673, 0.964], [2020.106, 1.173], [2020.67, 0.885], [2021.103, 1.2], [2021.675, 4.769],
           [2022.1, 3.42], [2022.672, 2.811], [2023.105, 1.265], [2023.669, 1], [2024.102, 1.071], [2025.661, 2.482], [2026.116, 4.948], [2026.657, 4.596]]
---

## Plain-language summary
Baby stars feed on the gas and dust around them, and sometimes they gulp. These seven flare up in infrared light every few years, then settle down, then do it again. If something is setting the rhythm, such as a hidden companion, we can be watching when the next meal arrives.

## Introduction
Many young stars erupt, but only a handful are known to do it repeatedly on a timetable of years. NEOWISE watched the whole sky in infrared for ten years, long enough to catch several eruptions of the same star, and SPHEREx now shows whether they carried on.

## Methods
Red, variable AllWISE sources along the Milky Way were followed through the NEOWISE visits, which come about every six months. Stars with repeated flares were then checked in SPHEREx images from 2025 and 2026. In all, 24 stars were tested that way, including some whose predicted eruption did not come. These seven are the clearest without a published repeat.

## Results
| Star | Eruptions seen by NEOWISE | SPHEREx, 2025 to 2026 | Range at 4.6 microns (mag) |
|---|---|---|---|
| Auriga | 2016, 2019, 2021, 2023 | bright Mar 2026, fainter before and after | 1.5 |
| Taurus | 2016, 2018, 2021, 2023 | brighter Mar 2026, fainter before and after | 1.0 |
| Perseus | 2014, 2018, 2021 | bright through 2026 | 1.8 |
| Cepheus | 2015, 2018, 2021, 2023 to 2024 | faint Jul 2025, bright Jul 2026 | 3.5 |
| Puppis | 2015, 2018, 2021, 2024 | quiet, then rising Oct 2026 | 1.0 |
| Circinus | 2015, 2017, 2019, 2022, 2024 | brighter Sep 2026, from one measurement | 0.7 |
| Carina | 2014, 2016, 2019, 2021, 2024 | bright Jan 2026 | 1.7 |

## Discussion
The timing is suggestive, not proven. Across all 24 stars, the chance of SPHEREx matching the predictions this well by luck is about 1%, but no single star passes on its own. NEOWISE looked only twice a year, so a shorter rhythm could look like a longer one. Only three of the seven are already listed as young stars or candidates, and an aging giant could mimic one of the others. The next test is soon: the Puppis star should peak around February 2027. Infrared images every month would settle the timing, and spectra would show what kind of stars these are.

Claude (Anthropic) wrote the analysis code, ran the search and checks, and drafted this entry, which Andy Turner reviewed.
