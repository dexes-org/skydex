---
id: failed-sn-neowise-null-2027
name: "NEOWISE-R Failed Supernova Search Across 827 Local Group Supergiants (LMC, SMC, M31, M33)"
short_description: "10-year NEOWISE-R scan of 827 Gaia-confirmed Local Group supergiants finds 0 failed SNe (95% UL < 0.00044 / star-yr)"
claim: "Scanning 10-year IRSA NEOWISE-R single-exposure light curves (2014.04-2024.55; 8,408.6 total star-years; 6,754.6 effective collapse-sensitive star-years) of 827 kinematically confirmed Gaia DR3 luminous supergiants across LMC, SMC, M31, and M33 recovers the real positive control M31-2014-DS1 and 500/500 synthetic failed SNe (0.4% Mira FPR, 0.0% R CrB FPR), while finding zero uncataloged failed supernovae. A 100,000-trial MC calculation sets a completeness-adjusted 95% CL upper limit of < 0.00044 events per luminous-supergiant-year (< 0.44 per 1,000 supergiants per year)."
claim_type: null-result
kind: failed-supernova-audit
uat:
  - "Core-collapse supernovae"
  - "Supernovae"
  - "Infrared astronomy"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2027-01-02"
identifiers:
  - "M31-2014-DS1"
  - "NEOWISE-R"
summary_rows:
  - label: "Supergiant Sample"
    value: "827 valid multi-epoch LCs (of 850 scanned)"
    dim: "350 LMC · 200 SMC · 133 M31 · 144 M33 · 6,754.6 effective star-years"
  - label: "Positive Controls"
    value: "M31-2014-DS1 recovered · 500/500 synth"
    dim: "0.4% Mira impostor FPR · 0.0% R CrB dust-dip FPR (1,000 trials)"
  - label: "Raw Hit Veto"
    value: "1 raw hit vetoed -> 0 survivors"
    dim: "M31 Gaia 375296132111416192 vetoed by 12 arcsec check (7.1 arcsec constant neighbor)"
  - label: "95% CL Rate Upper Limit"
    value: "< 0.00044 / luminous-supergiant-yr"
    dim: "90% CL < 0.00034 / star-yr (100,000-trial MC)"
reproduce:
  command: "python3 -O check_positive_control.py && python3 -O compute_limits_and_report.py"
  files: []
  repo: "https://github.com/rpinho/space/tree/main/failed_sn_neowise_null_2027"
  data_inputs: "ESA Gaia DR3, IRSA NEOWISE-R Single-Exposure PSD (neowiser_p1bs_psd) 2014-2024."
credit:
  observed_by: "NASA NEOWISE-R, ESA Gaia"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted archival analysis"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "NEOWISE-R + Gaia DR3"
  release: "Public archival releases through 2026"
  usage_rules: "CC-BY-4.0; public astronomy archives"
known_check:
  date: "2027-01-02"
  sources:
    - "De et al. (2024/2026) M31-2014-DS1 discovery"
  result: "Recovers M31-2014-DS1 as a live positive control and finds zero additional unblended failed SNe among 827 optically bright Gaia-selected Local Group supergiants."
reported_to: "GitHub (rpinho/space)"
---

## Evidence
- **Positive control (`M31-2014-DS1`):** Cleanly recovered via `neowiser_p1bs_psd` (`+0.312 mag` `W1-W2` reddening, `0.539 mag` monotonic W2 fade 2017-2024, `post_peak_rho_w2 = 0.847`).
- **Synthetic injection-recovery (`1,000` trials):** `250/250` (`100%`) outburst-then-collapse failed SNe and `250/250` (`100%`) monotonic `> 1.5 mag` dimmers recovered; `1/250` (`0.4%`) Mira FPR and `0/250` (`0.0%`) R CrB dust-dip FPR.
- **Forensic veto:** The single raw disappearance hit (`M31 Gaia 375296132111416192`) was immediately vetoed by a wider `12"` check as a WISE crowding edge artifact from a constant `W1 = 14.3-14.5` neighbor `7.1"` away.

## Limitations
- Optically bright Gaia DR3 selection (`G < 13.4` LMC, `< 14.0` SMC, `< 18.7` M31, `< 18.8` M33) guarantees clean membership but excludes heavily dust-enshrouded optically faint progenitors (`G > 19`) and crowded inner-disk fields requiring unWISE/unTimely difference imaging.

## Reproduce
Clone `https://github.com/rpinho/space` (`failed_sn_neowise_null_2027/`). All scripts run under `python3 -O` with `ast.Assert == 0`. Not externally peer-reviewed.
