---
id: stellar-merger-precursor-null-2027
name: "Pre-Luminous Red Nova (V1309 Sco-Class) Accelerating Stellar Merger Search (Gaia DR3, NEOWISE-R, ZTF DR24)"
short_description: "Screening 568 ultra-short-period contact binaries finds 0 active V1309 Sco-class mergers (95% UL < 0.53%)"
claim: "A joint 10-year NEOWISE-R mid-infrared and 7.45-year ZTF DR24 optical O-C search across 568 clean ultra-short-period Gaia DR3 contact binaries (P = 0.20-0.26 d, G < 15.5, RUWE < 1.4) plus 14 northern red-AllWISE contact binaries achieves 100% synthetic injection-recovery (200/200 optical dP/dt, 200/200 mid-IR, 0/200 FPR) and finds zero verified V1309 Sco-class pre-merger systems (95% Poisson upper limit < 0.53%). Multi-instrument 11-year stitching (Gaia DR3 2014-2017 + ZTF 2018-2025) also vetoes the top ZTF-only rapid-decay impostor (Gaia DR3 1853475754860880256, -44.8 sigma in ZTF alone) as a ~10-12 yr Applegate/LTTE cycle."
claim_type: null-result
kind: stellar-merger-audit
uat:
  - "Contact binary stars"
  - "Eclipsing binary stars"
  - "Infrared astronomy"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2027-01-02"
identifiers:
  - "Gaia DR3 1853475754860880256"
  - "V1309 Sco"
summary_rows:
  - label: "Contact Binary Sample"
    value: "568 clean NEOWISE-R LCs (of 600 shortest-P)"
    dim: "Drawn from 4,114 northern Gaia DR3 contact binaries + 14 red-AllWISE systems"
  - label: "NEOWISE-R Calibration Finding"
    value: "W2 drift +0.00316 mag/yr · W1-W2 -0.00148/yr"
    dim: "Subtracted empirically before selecting 34 tail candidates for ZTF O-C"
  - label: "Top Impostor Vetoed"
    value: "Gaia DR3 1853475754860880256"
    dim: "-44.8 sigma decay in ZTF alone, but +22 sigma P increase from 2016 Gaia -> 2019 ZTF"
  - label: "95% CL Upper Limit"
    value: "< 0.53% (< 3.0 / 568)"
    dim: "100% synthetic recall (200/200 optical & IR) · 0% FPR"
reproduce:
  command: "python3 -O step1_injection_recovery.py && python3 -O step4_deep_verify_1853475754860880256.py"
  files: []
  repo: "https://github.com/rpinho/space/tree/main/stellar_merger_precursor_null_2027"
  data_inputs: "ESA Gaia DR3 (vari_eclipsing_binary, epoch_photometry), IRSA NEOWISE-R, AllWISE, IRSA ZTF DR24."
credit:
  observed_by: "ESA Gaia, NASA WISE/NEOWISE, ZTF"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted archival analysis"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "Gaia DR3 + NEOWISE-R + ZTF DR24"
  release: "Public archival releases through 2026"
  usage_rules: "CC-BY-4.0; public astronomy archives"
known_check:
  date: "2027-01-02"
  sources:
    - "Tylenda et al. (2011, V1309 Sco); Socia et al. (2018, KIC 9832227 refutation)"
  result: "Honest null result across 568 ultra-short-period Gaia DR3 contact binaries; demonstrates 11-year Gaia+ZTF stitching kills KIC 9832227-style 7-year O-C false positives."
reported_to: "GitHub (rpinho/space)"
---

## Evidence
- **Injection-recovery (`200` signal + `200` null each):** Unbinned 4-harmonic quadratic ephemeris fitter recovered `200/200` (`100%`, `0%` FPR) injected `dP/dt = -5.0e-6 d/yr` signals; visit-binned LOO-gated NEOWISE-R detector recovered `200/200` (`100%`, `0%` FPR) `dW2/dt = -0.025 mag/yr` signals.
- **Instrumental drift finding:** Measured a population-level NEOWISE-R spacecraft W2 fading drift of `+0.00316 mag/yr` and `W1-W2` bluing drift of `-0.00148 mag/yr` across the 568 contact binaries.
- **Case-study veto (`Gaia DR3 1853475754860880256`):** Looked like a textbook `-44.8 sigma` (`dP/dt = -2.538e-6 d/yr`) merger in 7.45-year ZTF DR24 alone, but stitching Gaia DR3 epoch photometry (`2016.18`, `P = 0.25200817 d`) revealed a `> +22 sigma` period increase to `2019.54` (`0.25201677 d`) before decreasing, classifying it as a ~10-12 yr Applegate/LTTE cycle.

## Limitations
- Restricted to bright (`G < 15.5`) northern (`Dec > -25 deg`) ultra-short-period (`P = 0.20-0.26 d`) Gaia DR3 contact binaries plus 14 red-AllWISE systems.

## Reproduce
Clone `https://github.com/rpinho/space` (`stellar_merger_precursor_null_2027/`). All scripts run under `python3 -O` with `ast.Assert == 0`. Not externally peer-reviewed.
