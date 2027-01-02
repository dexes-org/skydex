---
id: gaia-dr4-technosignature-swarm-2027
name: "Gaia DR4 Technosignature Audit (2027): SETI Ellipsoids, Project Hephaistos, and 100-pc Mid-IR Excesses"
short_description: "23,649 SETI Ellipsoid stars, Hephaistos DR4+10-yr NEOWISE-R, and 67,781 100-pc stars yield 0 technosignatures"
claim: "A two-prong live audit of ESA Gaia DR4, IRSA AllWISE and 10-year NEOWISE-R (2014-2024), Gaia Science Alerts (27,076 alerts), and ALeRCE ZTF establishes zero convincing technosignatures. Prong 1 identifies 23,649 precision (< 1% distance error) Gaia DR4 stars on the 2024-2027 SN 1987A (13,657) and SN 2023ixf (9,992) SETI Ellipsoids, finding 0 Gaia Science Alerts (2024.0-2025.04) and 0 new ZTF alert onsets in 250 northern targets. Prong 2 confirms all 7 Project Hephaistos M-dwarfs remain astrometrically single in Gaia DR4 with flat, co-moving 10-year NEOWISE-R W1/W2 photometry (vetoing Candidate C's apparent W2 flare as a single bad frame, reducing chi2_nu from 16.13 to 0.791), and screens 67,781 high-latitude 100-pc stars down to 5 quiet faint-W3 M-dwarfs staged for sub-arcsecond follow-up."
claim_type: null-result
kind: technosignature-audit
uat:
  - "Technosignatures"
  - "Infrared excess"
  - "Space astrometry"
  - "Supernovae"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2027-01-02"
viewer: figure
images:
  figure: "findings/assets/gaia-dr4-technosignature-swarm-2027/figure.webp"
  figure_caption: "Summary of the 2027 Gaia DR4 Technosignature Audit across SN 1987A / SN 2023ixf SETI Ellipsoids, Project Hephaistos 10-year NEOWISE-R vetting, and the 67,781-star 100-pc mid-IR excess funnel."
identifiers:
  - "SN 2023ixf"
  - "Project Hephaistos"
summary_rows:
  - label: "Prong 1 (SETI Ellipsoids)"
    value: "23,649 on-ellipsoid Gaia DR4 stars"
    dim: "0 Gaia Alerts (2024.0-2025.04, < 0.0127% bound) · 0/250 new ZTF alert onsets"
  - label: "Prong 2A (Hephaistos A-G)"
    value: "7/7 single in DR4 · flat 10-yr W1/W2"
    dim: "Cand C raw W2 chi2_nu = 16.13 killed by 1 bad L1b frame (21023r010) -> 0.791"
  - label: "Prong 2B (100-pc AllWISE)"
    value: "67,781 stars -> 5 quiet faint-W3 M-dwarfs"
    dim: "55 raw W1-W3 >= 1.5 -> 26 clean (20 VARIABLE young disks, 1 POSSIBLE, 5 NON_VARIABLE)"
  - label: "Independent Audit"
    value: "Red-teamed by GPT-6.3 Astra"
    dim: "All referee caveats (Gaia Jan 2025 end date, ZP shift, non-comparable ZTF MC) applied"
reproduce:
  command: "python3 -O prong1_seti_ellipsoid.py && python3 -O prong2_dyson_hephaistos_audit.py && python3 -O prong2b_100pc_scan.py"
  files: []
  repo: "https://github.com/rpinho/space/tree/main/aliens/technosignature_swarm_2027"
  data_inputs: "ESA Gaia DR4, Gaia Science Alerts (27,076 alerts), ALeRCE ZTF, IRSA AllWISE, 10-year NEOWISE-R L1b single-exposure archive."
credit:
  observed_by: "ESA Gaia, NASA WISE/NEOWISE, ZTF/ALeRCE"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted archival analysis and GPT-6.3 Astra red-team audit"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "Gaia DR4 + NEOWISE-R + AllWISE + ZTF"
  release: "Public archival releases through Dec 2026"
  usage_rules: "CC-BY-4.0; public astronomy archives"
known_check:
  date: "2027-01-02"
  sources:
    - "Davenport et al. (2022, AJ 164, 117); Cabrales et al. (2024)"
    - "Suazo et al. (2024, Project Hephaistos); Ren et al. (2024); JWST follow-up (arXiv:2607.09460)"
  result: "Extends SETI Ellipsoid and Hephaistos audits to Gaia DR4 and full 10-year NEOWISE-R L1b exposures; resolves Candidate C's apparent W2 flare as a single-frame PSF outlier."
reported_to: "GitHub (rpinho/space)"
---

## Evidence
- **Prong 1 (SETI Ellipsoids):** Rationalized geometric delay formula verified to `< 1e-12 yr` by independent half-angle check. Across `80,043` precision Gaia DR4 shell stars (`parallax_over_error >= 100`), `23,649` cross the 2024-2027 SN 1987A (`13,657`) or SN 2023ixf (`9,992`) ellipsoids with `0` Gaia Science Alerts (`2024.0-2025.04`, before Gaia's 15 Jan 2025 end of science operations) and `0/250` new ZTF alert onsets.
- **Prong 2A (Project Hephaistos):** All 7 M-dwarfs remain astrometrically single in Gaia DR4 (`RUWE = 0.968-1.042`, `0` NSS entries, `0` `< 6"` optical neighbors) with co-moving (`R = 0.823-1.265`) flat 10-year NEOWISE-R W1/W2 photometry (`chi2_nu = 0.45-1.75` after removing single bad frame `21023r010` on Candidate C).
- **Prong 2B (100-pc Scan):** `67,781` clean high-latitude stars (`|b| > 20 deg`, `d < 100 pc`) narrow to `55` `W1 - W3 >= 1.5` candidates and `5` quiet faint-W3 (`11.13-11.53 mag`) M-dwarfs staged for sub-arcsecond follow-up.

## Limitations
- Gaia Science Alerts cover `2024.0-2025.04` only, and binomial alert bounds are not completeness-calibrated optical beacon rates. No 100-pc Dyson-sphere population limit is claimed without sub-arcsecond mid-IR resolution of the 5 remaining faint-W3 M-dwarfs.

## Reproduce
Clone `https://github.com/rpinho/space` (`aliens/technosignature_swarm_2027/`). All scripts have `ast.Assert == 0` and include the verbatim `GPT-6.3 Astra` red-team audit. Not externally peer-reviewed.
