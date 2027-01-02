---
id: wdj112513p32-094929-hydrogen-and-carbon-in-turn
name: "WDJ112513.32+094929.68: hydrogen and carbon take turns in a magnetic white dwarf"
short_description: "Its hydrogen lines and carbon bands grow and fade in opposite step, most likely every 31 minutes"
claim: "The magnetic white dwarf WDJ112513.32+094929.68 (Gaia DR4 3915335961340525056, G 18.8) changes its spectrum: its hydrogen lines and its C2 carbon bands grow and fade in opposite step, most likely every 31.2 minutes. Neighbouring values, 30.5 or, less likely, 31.9 minutes, are not fully excluded. This rests on 86 Sloan exposures from 2020 and 2021."
claim_type: "measurement: new behaviour of a catalogued star (no earlier report found as of 2027-01-02)"
status: candidate
kind: white-dwarf
uat: ["White dwarf stars", "Stellar rotation", "Stellar surfaces"]
moving: false
discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2026-12-26"
viewer: data-plot
coords:
  ra_deg: 171.30542
  dec_deg: 9.8248
  epoch_mjd: 57388.0
identifiers:
  - Gaia DR4 3915335961340525056
  - WDJ112513.32+094929.68
summary_rows:
  - {label: Hydrogen beta region, value: "half swing 6.8 +- 0.4 %", dim: "light in the region against the star's mean spectrum"}
  - {label: C2 band 4600-4700 A, value: "half swing 4.1 +- 0.3 %", dim: "opposite phase to hydrogen"}
  - {label: C2 band 5080-5160 A, value: "half swing 1.8 +- 0.3 %", dim: "opposite phase to hydrogen"}
  - {label: Empty region 5300-5500 A, value: "0.3 +- 0.2 %", dim: "no change, as it should be"}
  - {label: Clock, value: "most likely 31.21 minutes", dim: "if the star has two like halves it turns in twice that"}
  - {label: Second telescope, value: "three DESI spectra agree", dim: "size 0.86 +- 0.10 of the prediction in the hydrogen and carbon regions"}
  - {label: Light, value: "no sure change of brightness", dim: "Gaia DR4 half swing 0.55 +- 0.17 %"}
reproduce:
  command: "python3 findings/code/wdj112513p32-094929-hydrogen-and-carbon-in-turn/reproduce.py"
  files:
    - {path: findings/code/wdj112513p32-094929-hydrogen-and-carbon-in-turn/S9_exposures.csv, label: "Light in four regions in each of the 86 exposures"}
    - {path: findings/code/wdj112513p32-094929-hydrogen-and-carbon-in-turn/S9_binned.csv, label: "The same in ten steps of the 31.21-minute clock"}
    - {path: findings/code/wdj112513p32-094929-hydrogen-and-carbon-in-turn/reproduce.py, label: "Prints the quoted swings from the tables"}
  data_inputs: "SDSS-V DR20 BOSS single exposures; ZTF DR24 light curves; Gaia DR4 epoch photometry; DESI DR1"
credit:
  observed_by: "SDSS-V (Apache Point); Zwicky Transient Facility; Gaia (ESA/DPAC); DESI"
  measured_by: "Claude (Anthropic), from public data"
  found_by: "Danielius Stasiulis (@xndanius), with search and analysis by Claude (Anthropic). The star, its carbon and its magnetic field are from Manser et al. 2024 (arXiv:2402.18641). Woojae Myung described another carbon white dwarf whose C2 bands change as it turns (Zenodo 24815787), and Josh Ludan carbon white dwarfs that turn in colour (Skydex)"
data:
  survey: "SDSS-V, DESI, ZTF, Gaia"
  release: "SDSS-V DR20, DESI DR1, ZTF DR24, Gaia DR4"
  usage_rules: "Public data; reduced extracts only"
known_check:
  date: "2027-01-02"
  sources:
    - "Skydex, all pages and tables, 2 January 2027, 13:38 UTC"
    - "97 whole star lists compared at home, among them VSX, SIMBAD variables, ZTF, ATLAS and ASAS-SN variables and the Gaia DR4 tables"
    - "334 arXiv papers on changing, magnetic or turning white dwarfs, full text"
    - "Zenodo: 16 white dwarf packages of September 2026 to January 2027; GitHub: A. Zarco, white-dwarfs-2026, and three other white dwarf projects"
  result: "The star is known as a magnetic white dwarf with carbon (Manser et al. 2024). Related work on other carbon white dwarfs: Josh Ludan's Skydex page carbon-white-dwarfs-turning-in-colour, whose sample table holds this star without a trusted period, and Myung 2026 (doi:10.5281/zenodo.24815787), carbon bands that change in SDSS J0832-0408. No earlier report of a changing spectrum or a clock found. NOT read: VizieR tables of Hardy 2023, Guidry 2021 and other white dwarf papers (empty answers on 2 January), Montreal White Dwarf Database, NASA ADS, the SCoPe class table of 2026."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/wdj112513p32-094929-hydrogen-and-carbon-in-turn/S9_binned.csv", "x": "phase", "y": ["light_vs_mean_pct"], "err": "error", "by": "region"}
    mode: "scatter"
    x_label: "Part of the 31.21-minute clock"
    y_label: "Light in the region against the mean, %"
    series:
      - label: "C2 band 4600-4700 A"
        style: points
        points:
          [[0.05, 5.04, 0.57], [0.15, 2.64, 0.81], [0.25, 1.37, 1.02], [0.35, -1.39, 0.76], [0.45, -3.42, 0.75], [0.55, -4.06, 0.58], [0.65, -3.11, 0.71], [0.75, -0.53, 0.9],
           [0.85, 0.83, 1.02], [0.95, 2.69, 0.69]]
      - label: "C2 band 5080-5160 A"
        style: points
        points:
          [[0.05, 2.05, 0.53], [0.15, 0.74, 0.75], [0.25, 0, 0.91], [0.35, -0.81, 0.7], [0.45, -1.45, 0.7], [0.55, -1.59, 0.55], [0.65, -1.53, 0.65], [0.75, 0.02, 0.81],
           [0.85, 1.18, 0.9], [0.95, 1.35, 0.64]]
      - label: "empty region 5300-5500 A"
        style: points
        points:
          [[0.05, 0.1, 0.32], [0.15, 0.63, 0.46], [0.25, 0.15, 0.55], [0.35, -0.23, 0.43], [0.45, -0.26, 0.43], [0.55, -0.26, 0.34], [0.65, -0.39, 0.41], [0.75, 0.25, 0.5],
           [0.85, 0.84, 0.54], [0.95, -0.15, 0.4]]
      - label: "hydrogen beta 4830-4890 A"
        style: points
        points:
          [[0.05, -6.8, 0.66], [0.15, -6.4, 0.93], [0.25, -1.84, 1.16], [0.35, 3.06, 0.9], [0.45, 5.89, 0.91], [0.55, 6.11, 0.71], [0.65, 5.79, 0.84], [0.75, 2.42, 1.03],
           [0.85, -1.34, 1.15], [0.95, -5.11, 0.8]]
---

## Plain-language summary

This white dwarf shows both hydrogen and carbon. In its public Sloan spectra the two take turns: when the hydrogen lines are deep, the carbon bands are shallow, and the other way round. The whole cycle most likely lasts about 31 minutes. The simplest reading is one star that turns, with a surface that is not the same all over.

## What was done

- Exposure by exposure the spectra were divided by the star's own mean spectrum, and a search over all clocks from 18 to 72 minutes was made.
- Shuffled exposures never come near the signal, and comparison stars from the same exposures stay quiet. One of them is a known turning magnetic star, and the same program finds its published clock.
- A separate reviewer (another copy of the same AI, with own programs, not an outside referee) found the same clock from the raw files without using our program.

## What could be wrong

- The telescope looks only at night, so clocks that differ by one turn per day are hard to tell apart. When nights are drawn anew at random, 31.2 minutes wins in a little over half of the draws, and 30.5 or 31.9 minutes in the rest. With the DESI spectra added 31.2 stays best.
- Exposures last 15 minutes, half the cycle. A faster clock could not be tested, and the true change is larger than the one measured.
- No model of the atmosphere was made. We do not say that one side has no hydrogen or no carbon.
