---
id: boyajian-zero-ir-dippers-null-2027
name: "Multi-Archive Search for Boyajian-Class Zero-IR-Excess Anomalous Dippers (ASAS-SN, ZTF DR24, TESS)"
short_description: "Vetting 19,253 ASAS-SN variables (261 ZTF/TESS light curves) finds 0 uncataloged Boyajian-class dippers (f_95 < 1.47%)"
claim: "Mining 19,253 ASAS-SN variable stars cross-filtered on Gaia EDR3/DR3 main-sequence kinematics and AllWISE zero-IR-excess cuts (376 candidates; 261 vetted with full IRSA ZTF DR24 or MAST TESS light curves) yields zero surviving uncataloged Boyajian-class aperiodic dippers or exoring/exomoon transit anomalies. All 31 apparent deep (> 5%) skewed dippers resolve cleanly as 19 ZTF PSF/centroid-blend artifacts and 12 detached, eccentric, long-period, or 1-day-aliased eclipsing binaries missed by ASAS-SN, setting a 100,000-trial MC completeness-adjusted 95% CL upper limit of f_95 < 1.47% at 20% dip depth."
claim_type: null-result
kind: dipper-star-audit
uat:
  - "Eclipsing binary stars"
  - "Debris disks"
  - "Infrared astronomy"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2027-01-02"
identifiers:
  - "ASAS-SN Variable Stars"
  - "ZTF DR24"
  - "MAST TESS"
summary_rows:
  - label: "Sample Mined"
    value: "19,253 ASAS-SN variables -> 261 vetted LCs"
    dim: "115 ZTF DR24 multi-band + 146 MAST TESS FITS light curves"
  - label: "Apparent Deep Dippers (>5%)"
    value: "31 investigated -> 0 uncataloged anomalies"
    dim: "19 ZTF PSF/centroid-blend artifacts + 12 detached/eccentric/aliased EBs"
  - label: "Injection-Recovery (1k/bin)"
    value: "TESS 100% (5-40%) · ZTF 50.5% (20%)"
    dim: "0/10,000 null false alarms in both ZTF and TESS"
  - label: "95% CL Upper Limit (20% depth)"
    value: "f_95 < 1.47% (N_eff = 204.07)"
    dim: "100,000-trial MC Poisson check: P(k=0 | f_95) = 0.0501"
reproduce:
  command: "python3 -O injection_recovery_mc.py"
  files: []
  repo: "https://github.com/rpinho/space/tree/main/boyajian_zero_ir_dippers_null_2027"
  data_inputs: "ASAS-SN Variable Stars Database, Gaia EDR3/DR3, AllWISE, IRSA ZTF DR24, MAST TESS (SPOC, TESS-SPOC, QLP)."
credit:
  observed_by: "ASAS-SN, ESA Gaia, NASA WISE, ZTF, NASA TESS"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted archival analysis"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "ASAS-SN + ZTF DR24 + TESS + AllWISE + Gaia"
  release: "Public archival releases through 2026"
  usage_rules: "CC-BY-4.0; public astronomy archives"
known_check:
  date: "2027-01-02"
  sources:
    - "ASAS-SN Variable Stars Database"
    - "Boyajian et al. (2016) KIC 8462852 benchmark"
  result: "Honest null result across 261 full ZTF/TESS light curves of dust-free main-sequence ASAS-SN variables."
reported_to: "GitHub (rpinho/space)"
---

## Evidence
- Queried `19,253` ASAS-SN variables (`V = 8.5-16.5`, `amplitude >= 0.06-0.10 mag`, `parallax_over_error >= 10`), isolating `376` Gaia main-sequence zero-IR-excess (`W1-W3 < 0.30`, `W1-W4 < 0.50`) aperiodic or long-period stars and vetting `261` with full ZTF DR24 (`115`) or MAST TESS (`146`) light curves.
- Every one of the `31` deep (`> 5%`) skewed dippers was resolved: `19` ZTF PSF/centroid-blend artifacts (e.g., `ASASSN-V J063853.22+274858.9` with `corr(mag, RA) = -0.929` and `0.27"` centroid shift) and `12` periodic detached/eccentric/aliased eclipsing binaries (including `P = 76.3225 d` eccentric EB `TIC 457864064` and `P = 24.77 d` / `22.009 d` long-period EBs).
- Synthetic asymmetric dip injection-recovery (`1,000` trials/bin, `0/10,000` null false alarms) yields `N_eff = 204.07` at `20%` depth and a 95% CL upper limit `f_95 < 1.47%`.

## Limitations
- Applies strictly to bright (`V = 8.5-16.5`), dust-free main-sequence variables already flagged by ASAS-SN; shallow (`< 5%`) dips in ground-based ZTF cadence remain unconstrained.

## Reproduce
Clone `https://github.com/rpinho/space` (`boyajian_zero_ir_dippers_null_2027/`) and run `python3 -O injection_recovery_mc.py` (`ast.Assert == 0`). Not externally peer-reviewed.
