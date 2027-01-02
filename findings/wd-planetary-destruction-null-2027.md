---
id: wd-planetary-destruction-null-2027
name: "Multi-Archive Search for Uncataloged Planet-Shredding White Dwarfs (Gaia DR3, AllWISE, NEOWISE-R, ZTF DR24)"
short_description: "Scanning 313 IR-excess and 72 high-variability white dwarfs blindly recovers 3/3 known systems and 0 uncataloged dippers"
claim: "An all-sky Northern/Equatorial (Dec > -28 deg) multi-archive search of 313 clean AllWISE mid-IR-excess white dwarfs (G < 18.5, W1-W2 >= 0.25) plus an unbiased sample of 72 high-Gaia-scatter white dwarfs (G < 18.0, no IR pre-cut) in IRSA ZTF DR24 and NEOWISE-R blindly recovers 3 known transiting-debris white dwarfs (WD 1145+017, ZTF J0923+4236, ZTF J0328-1219; 3/3 targeted positive controls including ZTF J0139+5245) and finds zero uncataloged bright active dippers. Synthetic injection-recovery achieves 100% completeness at >= 0.25 mag and >= 4% duty cycle (0/2,000 noise, 0/500 CV, 0/500 ZZ Ceti FPR), establishing 95% Poisson upper limits of < 0.97% (IR-excess) and < 4.2% (high-scatter) for uncataloged bright systems."
claim_type: null-result
kind: white-dwarf-debris-audit
uat:
  - "White dwarf stars"
  - "Debris disks"
  - "Infrared astronomy"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2027-01-02"
identifiers:
  - "WD 1145+017"
  - "ZTF J0923+4236"
summary_rows:
  - label: "Sweep A (AllWISE IR-Excess)"
    value: "313/313 WDs scanned in ZTF DR24"
    dim: "3 known transiting-debris WDs blindly recovered · 3 impostors vetoed · 0 uncataloged"
  - label: "Sweep B (Unbiased High-Var)"
    value: "72 clean WDs (no AllWISE pre-cut)"
    dim: "Recovers known ZTF J0328-1219 · 0 uncataloged survivors"
  - label: "Injection-Recovery"
    value: "100% at >= 0.25 mag, >= 4% duty cycle"
    dim: "0/2,000 Gaussian noise · 0/500 CV outbursts · 0/500 ZZ Ceti pulsators"
  - label: "95% CL Upper Limits"
    value: "< 0.97% (IR-excess) · < 4.2% (high-var)"
    dim: "Total active rate among G < 18.5 IR-excess WDs: 3/313 = 0.96% [0.20%, 2.78%]"
reproduce:
  command: "python3 -O 01_positive_controls.py && python3 -O 04_injection_recovery.py"
  files: []
  repo: "https://github.com/rpinho/space/tree/main/wd_planetary_destruction_null_2027"
  data_inputs: "ESA Gaia DR3, IRSA AllWISE, IRSA NEOWISE-R, IRSA ZTF DR24, Pan-STARRS DR2."
credit:
  observed_by: "ESA Gaia, NASA WISE/NEOWISE, ZTF, Pan-STARRS"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted archival analysis"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "Gaia DR3 + AllWISE + NEOWISE-R + ZTF DR24"
  release: "Public archival releases through 2026"
  usage_rules: "CC-BY-4.0; public astronomy archives"
known_check:
  date: "2027-01-02"
  sources:
    - "Vanderburg et al. (2015, WD 1145+017)"
    - "Vanderbosch et al. (2020/2021, ZTF J0139+5245, ZTF J0328-1219)"
    - "Guidry et al. (2021) & Aungwerojwit et al. (2024, ZTF J0923+4236)"
  result: "Blindly recovers all 3 known G < 18.5 Northern/Equatorial IR-excess transiting-debris WDs and finds zero uncataloged survivors."
reported_to: "GitHub (rpinho/space)"
---

## Evidence
- **Positive controls:** `WD 1145+017`, `ZTF J0139+5245`, and `ZTF J0328-1219` all pass our ZTF DR24 dipping selection (`red_chi2 >= 2.2`, `skew >= +0.5`, `n_dip(>5sig) >= 3`).
- **Sweep A (`313` IR-excess WDs):** Yielded `6` raw dippers: `3` known systems (`ZTF J0923+4236`, `ZTF J0328-1219`, `WD 1145+017`) and `3` cleanly vetoed impostors (`J0219+1236` blended extended galaxy + `2.05"` red neighbor; `J0049+3841` bad-pixel `sharp/chi` frames; `J1237-0151` cloudy high-airmass shallow frames).
- **Sweep B (`72` high-Gaia-scatter WDs, no IR cut):** Recovered `ZTF J0328-1219` and `0` uncataloged survivors.

## Limitations
- Restricted to `G < 18.5` (`G < 18.0` in Sweep B) and `Dec > -28 deg`. Future discoveries require fainter targets (`18.5 < G < 20.5`, Rubin/LSST) or Southern-hemisphere coverage.

## Reproduce
Clone `https://github.com/rpinho/space` (`wd_planetary_destruction_null_2027/`). All scripts execute cleanly under `python3 -O` with `ast.Assert == 0`. Not externally peer-reviewed.
