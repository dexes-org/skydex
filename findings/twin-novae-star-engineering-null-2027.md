---
id: twin-novae-star-engineering-null-2027
name: "Sci-Fi Technosignature Forensics #1: Twin Novae (ZTF BTS) and Star-Engineering (Gaia DR4 + Hipparcos-2)"
short_description: "7,130 ZTF supernovae (RA-stratified p = 0.503) and 3,604 <50 pc Gaia DR4 FGK stars yield 0 engineering anomalies"
claim: "Translating two megascale astrophysical engineering hypotheses into live primary-data tests yields zero statistically significant anomalies. In Search G1 (7,130 deduplicated spectroscopically classified ZTF BTS supernovae over 8.63 yr, after scrubbing 7 duplicate-IAUID pipeline artifacts), 2 observed sibling pairs within dt < 30 d match the RA-stratified seasonal 10,000-trial MC expectation of 1.69 (p = 0.503), with 0 quiescent-host twins. In Search G2 (3,604 quiet, isolated < 50 pc Gaia DR4 FGK dwarfs, 2,808 matched to Hipparcos-2 over 26.25 yr with exact 3D inertial perspective correction), 0 unexplained stars exceed active mass-ejecting thruster accelerations a >= 1e-6 m/s^2 (95% CL < 0.11%), 2 surviving DR4 direct-acceleration stars are JerkColour binary solutions, and 0/2,439 metal-rich thin-disk stars exceed 180 km/s (95% CL < 0.123%)."
claim_type: null-result
kind: technosignature-audit
uat:
  - "Technosignatures"
  - "Supernovae"
  - "Type Ia supernovae"
  - "Space astrometry"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2027-01-02"
viewer: figure
images:
  figure: "findings/assets/twin-novae-star-engineering-null-2027/figure.webp"
  figure_caption: "Twin Novae ZTF BTS seasonal Monte Carlo clustering audit and 26.25-year Hipparcos-2 to Gaia DR4 3D-perspective-corrected proper-motion anomaly and kinematics forensics."
identifiers:
  - "ZTF BTS"
  - "HIP 57939"
  - "HIP 108870"
summary_rows:
  - label: "Search G1 (ZTF BTS Twins)"
    value: "7,130 unique SNe (7 dup IAUIDs scrubbed)"
    dim: "dt < 30 d: 2 obs vs 1.69 seasonal MC (p = 0.503) · 0 quiescent-host twins"
  - label: "Search G2 (26.25-yr PMa)"
    value: "2,808 quiet < 50 pc Hip-Gaia DR4 FGKs"
    dim: "Groombridge 1830 16.5s -> 0.18s (3D) · eps Ind A 14.2s control · 0 unexplained"
  - label: "G2 Kinematics & Chemistry"
    value: "0/2,439 kicked thin-disk stars (< 0.123%)"
    dim: "18/18 v_LSR > 180 km/s are metal-poor halo · 11 calibrated refractory |z|>4 outliers"
  - label: "Independent Audit"
    value: "Audited & reproduced by GPT-6.3 Astra"
    dim: "All 6 10k MC p-values reproduced to machine precision; 6 code revisions applied"
reproduce:
  command: "python3 search_g1_twin_novae.py && python3 search_g2_star_engineering.py"
  files: []
  repo: "https://github.com/rpinho/space/tree/main/aliens/twin_novae_star_engineering_2027"
  data_inputs: "ZTF Bright Transient Survey (10,635 transients), ESA Gaia DR4 (gaia_source, nss_two_body_orbit, nss_multiple_orbits, nss_acceleration_astro, gaia_exoplanet_candidates, ap_chem), Hipparcos-2."
credit:
  observed_by: "ZTF BTS, ESA Gaia DR4, ESA Hipparcos-2"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted archival analysis and GPT-6.3 Astra red-team audit"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "ZTF BTS + Gaia DR4 + Hipparcos-2"
  release: "Public archival releases through Jan 2027"
  usage_rules: "CC-BY-4.0; public astronomy archives"
known_check:
  date: "2027-01-02"
  sources:
    - "ZTF Bright Transient Survey live catalog (2027-01-02)"
    - "ESA Gaia DR4 & Hipparcos-2 astrometric catalogs"
  result: "Honest null result across 7,130 ZTF supernovae and 3,604 quiet < 50 pc Gaia DR4 FGK dwarfs."
reported_to: "GitHub (rpinho/space)"
---

## Evidence
- **Search G1 (Twin Novae):** Scrubbing 7 duplicate-IAUID entries in live ZTF BTS (`10,635` total -> `7,130` unique classified SNe) eliminated 6 false `dt <= 8 d` pipeline twins. Across 45 all-time sibling pairs (`< 60"`, `|dz| < 0.005`), 13 occur within 365 d (`p = 0.251`), 2 within 30 d (`p = 0.503`), and 1 within 7 d (`p = 0.348`) under RA-stratified seasonal MC; 12/13 contain core-collapse SNe in star-forming spirals and 0 occur in quiescent hosts.
- **Search G2 (Star-Engineering):** Exact 3D inertial backward propagation (`J2017.5 -> J1991.25`) eliminates Groombridge 1830's `16.5 sigma` linear perspective artifact (`0.18 sigma`) while recovering known super-Jupiter host `eps Ind A` at `14.2 sigma`. All 24 quiet `PMa > 5 sigma` stars are Gaia DR4 exoplanet candidates (`11`) or known wide binaries/companions; `0` unexplained stars exceed `a >= 1e-6 m/s^2` (`< 0.11%` 95% CL).

## Limitations
- Passive Shkadov mirrors (`3.21e-13 m/s^2`) lie `1.48 million times` below current Hipparcos-Gaia PMa sensitivity (`4.75e-7 m/s^2`). The illustrative quiescent-host twin bound (`< 27.7 Gpc^-3 yr^-1`) is assumption-dependent pending full light-curve injection efficiency.

## Reproduce
Clone `https://github.com/rpinho/space` (`aliens/twin_novae_star_engineering_2027/`). Independently audited and reproduced by `GPT-6.3 Astra`. Not externally peer-reviewed.
