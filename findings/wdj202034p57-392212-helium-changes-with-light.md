---
id: wdj202034p57-392212-helium-changes-with-light
name: "WDJ202034.57+392212.12: a white dwarf whose helium lines fade when it is brightest"
short_description: "A hot helium white dwarf whose helium lines weaken and strengthen in step with its 5.3-hour light clock"
claim: "In nine Sloan spectra from four nights of 2021, the helium lines of the white dwarf WDJ202034.57+392212.12 (Gaia DR4 2061416695278519808, G 17.4) are weakest when the star is brightest on its known 5.3151-hour light clock. The change is 9 times its error, and no such change shows in the comparison stars of the same exposures. Broad hydrogen absorption appears to strengthen at the same time, at about 4 times its error. This suggests a surface that differs in hydrogen and helium from side to side. Earlier lists call the star a likely pair."
claim_type: "measurement: new behaviour of a catalogued star (no earlier report found as of 2027-01-02)"
status: candidate
kind: white-dwarf
uat: ["White dwarf stars", "Stellar rotation", "Stellar surfaces"]
moving: false
discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2026-12-26"
viewer: data-plot
coords:
  ra_deg: 305.14384
  dec_deg: 39.36993
  epoch_mjd: 57388.0
identifiers:
  - Gaia DR4 2061416695278519808
  - WDJ202034.57+392212.12
  - VSX NADA-V97
summary_rows:
  - {label: Helium lines, value: "-4.4 +- 0.5 % of the continuum in step with the light", dim: "seven lines together, all with the same sign; a separate reviewer with own code: 8.8 sigma"}
  - {label: Hydrogen lines, value: "+2.7 +- 0.6 % in step with the light", dim: "H beta and H gamma outside the gas-cloud lines; the reviewer finds 3.9 sigma; H alpha shows nothing usable"}
  - {label: Light clock, value: "5.3151 hours", dim: "known before: VSX (0.221447 d), Steen et al. 2024; found again separately in ZTF and Gaia DR4"}
  - {label: Half swing of the light, value: "7.0 % in g, 6.4 % in r, 5.4 % in i, 6.7 % in Gaia G", dim: "same phase in all; smaller toward red"}
  - {label: Not covered, value: "light minimum and the exact maximum", dim: "nine exposures fall on four short pieces of the turn"}
reproduce:
  command: "python3 findings/code/wdj202034p57-392212-helium-changes-with-light/reproduce.py"
  files:
    - {path: findings/code/wdj202034p57-392212-helium-changes-with-light/S11_lines.csv, label: "Line strength in each of the nine exposures"}
    - {path: findings/code/wdj202034p57-392212-helium-changes-with-light/S11_light.csv, label: "Brightness over the 5.3151-hour clock, 12 steps"}
    - {path: findings/code/wdj202034p57-392212-helium-changes-with-light/reproduce.py, label: "Prints the quoted swings from the tables"}
  data_inputs: "SDSS-V DR20 BOSS single exposures; ZTF DR24 light curves; Gaia DR4 epoch photometry"
credit:
  observed_by: "SDSS-V (Apache Point); Zwicky Transient Facility; Gaia (ESA/DPAC)"
  measured_by: "Claude (Anthropic), from public data"
  found_by: "Danielius Stasiulis (@xndanius), with search and analysis by Claude (Anthropic). The light clock is from VSX and Steen et al. 2024 (arXiv:2404.02201). Alejandro Zarco searched SDSS-V visit spectra for the same kind of sign earlier (white-dwarfs-2026); the kind of star was described by Caiazzo et al. 2023 (Janus)"
data:
  survey: "SDSS-V, ZTF, Gaia"
  release: "SDSS-V DR20, ZTF DR24, Gaia DR4"
  usage_rules: "Public data; reduced extracts only"
known_check:
  date: "2027-01-02"
  sources:
    - "Skydex, all pages and tables, 2 January 2027, 13:38 UTC"
    - "97 whole star lists compared at home, among them VSX, SIMBAD variables, ZTF, ATLAS and ASAS-SN variables and the Gaia DR4 tables"
    - "334 arXiv papers on changing, magnetic or turning white dwarfs, full text"
    - "Zenodo: 16 white dwarf packages of September 2026 to January 2027; GitHub: A. Zarco, white-dwarfs-2026, and three other white dwarf projects"
  result: "The star and its light clock are known (VSX type R; Steen et al. 2024, likely binary). No earlier report of changing lines found. NOT read: VizieR tables of Hardy 2023, Guidry 2021 and other white dwarf papers (empty answers on 2 January), Montreal White Dwarf Database, NASA ADS, the SCoPe class table of 2026."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/wdj202034p57-392212-helium-changes-with-light/S11_lines.csv", "x": "phase", "y": ["strength_vs_mean_pct_of_continuum"], "err": "error", "by": "lines"}
    mode: "scatter"
    x_label: "Part of the 5.3151-hour light clock (0 = brightest)"
    y_label: "Line strength against the mean, % of continuum"
    series:
      - label: "helium lines"
        style: points
        points:
          [[0.7923, -0.73, 0.61], [0.8435, -2.77, 0.65], [0.2958, 2.82, 0.58], [0.347, 2.65, 0.69], [0.6654, 1.42, 0.62], [0.7167, 1.32, 0.71], [0.132, -2.61, 0.61], [0.1833, -1.57, 0.59],
           [0.2345, -0.02, 0.6]]
      - label: "hydrogen lines"
        style: points
        points:
          [[0.7923, 0.48, 0.83], [0.8435, 1.36, 0.82], [0.2958, 0.44, 0.73], [0.347, -2.12, 0.89], [0.6654, -2.02, 0.79], [0.7167, -1.63, 0.89], [0.132, 1.8, 0.74], [0.1833, 0.31, 0.74],
           [0.2345, 0.35, 0.74]]
---

## Plain-language summary

A white dwarf is the burnt-out core of a star. This one is hot and shows mainly helium. Its brightness rises and falls every 5.3 hours, and lists of variable stars put that down to a companion. We looked at its public Sloan spectra one exposure at a time. When the star is bright its helium lines are weaker, and hydrogen seems to be stronger. A companion that is heated by the white dwarf would not do that. The simplest reading is one star that turns, with more helium on one side.

## What was done

- The light clock was found again without using the spectra, separately in ZTF green, red and far-red light and in Gaia DR4. Clocks one turn per day away fit far worse, and there is no sign of twice the period.
- Each exposure was divided by the star's own mean spectrum. Line strength was measured against the spectrum beside the line, with the narrow lines of the gas cloud left out.
- A separate reviewer (another copy of the same AI, with own programs, not an outside referee) started from the raw files and agrees on helium.

## What could be wrong

- The star sits in front of a bright gas cloud in Cygnus. Its narrow hydrogen lines spoil H alpha and the middle of H beta. Hydrogen is therefore the weaker half of this result.
- Nine exposures, one telescope, four nights.
- A difference in temperature over an even surface was not ruled out with a model. In hot white dwarfs both elements usually weaken together, which speaks against it.
- No change of speed is seen (about 15 to 20 km/s per exposure). That limits a companion but does not exclude one.

A few hours of spectra of 3 to 5 minutes in a row on a 4 to 8 metre telescope would settle it.
