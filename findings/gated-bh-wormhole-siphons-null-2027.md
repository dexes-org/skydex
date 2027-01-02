---
id: gated-bh-wormhole-siphons-null-2027
name: "Sci-Fi Technosignature Forensics #2: Gated Black Holes (NEOWISE-R) and Wormhole Exit Portals (Fermi 4FGL-DR4)"
short_description: "356 bright AGNs (0 non-blazar shutoffs) and 60 bright unassociated 4FGL-DR4 sources (0 hostless power-law sources)"
claim: "A multi-wavelength primary-data audit of two extreme astrophysical technosignature channels finds zero surviving anomalies. In Search H1 (356 bright Milliquas v8 Type 1 AGNs/quasars with >= 12-epoch NEOWISE-R light curves plus ZTF DR24 optical follow-up), 0/356 non-blazar AGNs exhibit an extreme monotonic shutoff (Delta W1 >= 1.0, Delta W2 >= 1.0, rho_W1 >= 0.75; only known FSRQ blazars PKS 1222+21 and 3C 279 cross 1.0 mag, while the strongest simultaneous MIR+ZTF fader RXS J16083+6018 is radio-loud Roma-BZCAT 5BZU J1608+6018). In Search H2 (top 60 brightest clean high-latitude unassociated Fermi-LAT 4FGL-DR4 sources plus 16/16 positive controls across 7 live radio/X-ray/WISE surveys with 0 query failures), 56/60 have live counterparts and the 4 remaining fields are 3 curved steady MSP candidates and 1 variable orphan blazar (0/60 steady uncurved hostless power-law sources)."
claim_type: null-result
kind: technosignature-audit
uat:
  - "Technosignatures"
  - "Active galactic nuclei"
  - "Black holes"
  - "Gamma-ray sources"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2027-01-02"
viewer: figure
images:
  figure: "findings/assets/gated-bh-wormhole-siphons-null-2027/figure.webp"
  figure_caption: "Summary of Search H1 (356 Milliquas AGNs in 10-yr NEOWISE-R + ZTF) and Search H2 (60 bright high-latitude unassociated Fermi 4FGL-DR4 sources across 7 live radio, X-ray, and WISE surveys)."
identifiers:
  - "RXS J16083+6018"
  - "4FGL J0953.6-1509"
  - "Milliquas v8"
summary_rows:
  - label: "Search H1 (Gated Black Holes)"
    value: "356 bright AGNs/QSOs (0 non-blazar Tier-3)"
    dim: "2-band 10k MC: 70.3% recovery, 0/10,000 std-DRW FPR · RXS J16083+6018 = 5BZU radio-loud"
  - label: "Search H2 (4FGL-DR4 Portals)"
    value: "60 brightest unassoc |b|>20 deg · 0 errors"
    dim: "16/16 positive controls (8/8 blazars, 8/8 MSPs) · 56/60 have live counterparts (31 X-ray)"
  - label: "H2 Survey-Hostless Survivors"
    value: "4/60 total -> 0 steady uncurved power-law"
    dim: "3 curved steady MSP candidates + 1 variable orphan blazar (4FGL J1120.1-2645)"
  - label: "Independent Audit"
    value: "Red-teamed by GPT-6.3 Astra"
    dim: "Fixed X-ray schema (0/60 errors), nu*L_nu factor, 2-band MC, and conditional framing"
reproduce:
  command: "python3 -O scripts/search_h1_gated_bh.py && python3 -O scripts/search_h2_wormhole_siphons.py"
  files: []
  repo: "https://github.com/rpinho/space/tree/main/aliens/gated_bh_wormhole_siphons_2027"
  data_inputs: "Milliquas v8, IRSA NEOWISE-R, ZTF DR23/24, NASA Fermi-LAT 4FGL-DR4 (7,195 sources), HEASARC NVSS, SUMSS, FIRST, eROSITA eRASS1, Swift 2SXPS, 5XMM-DR15, AllWISE."
credit:
  observed_by: "NASA Fermi-LAT, NASA WISE/NEOWISE, ZTF, SRG/eROSITA, Swift, XMM-Newton, VLA/MOST"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted archival analysis and GPT-6.3 Astra red-team audit"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "Milliquas v8 + NEOWISE-R + Fermi 4FGL-DR4 + 7 Multi-Wavelength Archives"
  release: "Public archival releases through Jan 2027"
  usage_rules: "CC-BY-4.0; public astronomy archives"
known_check:
  date: "2027-01-02"
  sources:
    - "Milliquas v8; Roma-BZCAT; Fermi-LAT 4FGL-DR4"
  result: "Honest null result across 356 bright AGNs and 60 brightest clean high-latitude unassociated 4FGL-DR4 sources."
reported_to: "GitHub (rpinho/space)"
---

## Evidence
- **Search H1 (356 AGNs/QSOs):** Positive controls `Mrk 1018`, `NGC 2617`, and `1ES 1927+654` recovered. Two-band 10,000-trial MC shows `70.28%` Tier-3 recovery (`0/10,000` standard-DRW FPR). Excluding known FSRQ blazars `PKS 1222+21` and `3C 279`, `0/356` cross Tier-3; strongest fader `RXS J16083+6018` (`dW1 = +0.772`, `dW2 = +0.895`, `ZTF dg = +0.867`) is radio-loud (`FIRST = 56.4 mJy`, `5BZU J1608+6018`).
- **Search H2 (60 Brightest Clean Unassociated 4FGL-DR4):** Exact 95% error-ellipse containment across 7 live surveys yields `0/60` query failures, `16/16` (`100%`) positive-control recovery, and `56/60` (`93.3%`) fields with live counterparts (`31/60` X-ray). The 4 survey-hostless fields are 3 curved steady MSP candidates (`4FGL J0953.6-1509`, `J1816.4-6405`, `J1106.7-1742`) and 1 variable orphan blazar (`4FGL J1120.1-2645`), leaving `0/60` steady uncurved power-law sources.

## Limitations
- Both exploratory benchmarks (`1.20%` conditional gated-BH bound; `2.21 sr^-1` conditional hostless gamma-ray density benchmark) are strictly conditional on host-galaxy dilution and anisotropic eRASS1/Swift/XMM sky coverage.

## Reproduce
Clone `https://github.com/rpinho/space` (`aliens/gated_bh_wormhole_siphons_2027/`). All scripts run under `python3 -O` with `ast.Assert == 0`. Not externally peer-reviewed.
