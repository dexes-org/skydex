---
id: gaia-dr4-d6-hvs-null-2027
name: "Exhaustive Gaia DR4 Search for Uncataloged Hypervelocity D^6 White Dwarfs and Unbound Ejected Stars"
short_description: "All-sky Gaia DR4 scan of 17,416 high-velocity stars finds 0 uncataloged D^6 white dwarfs above 5-sigma parallax"
claim: "An exhaustive 10-slice indexed scan of ESA Gaia DR4 (17,416 unique stars with pm >= 18 mas/yr and v_tan > 600 km/s or |RV| > 600 km/s, parallax_over_error > 5, RUWE < 1.4, visibility_periods_used >= 12) recovers 2/2 known D^6 supernova-survivor white dwarfs above 5-sigma parallax (D^6-1 and D^6-2) and finds zero uncataloged D^6 white dwarfs or Galactic-Center Hills ejecta (v_gc > 800 km/s). Subtracting Gaia DR4's tentative_parallax_bias (-0.055 to -0.065 mas) in 100,000-trial covariance-sampled Monte Carlo kinematics eliminates hundreds of spurious distant-giant HVS artifacts, leaving only two uncataloged borderline-unbound halo stars near the Milky Way escape boundary (Gaia DR4 2486648389207917952 and 2106311133727343872; v_gc ~ 547-621 km/s)."
claim_type: null-result
kind: hypervelocity-star-audit
uat:
  - "Hypervelocity stars"
  - "White dwarf stars"
  - "Space astrometry"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2027-01-02"
identifiers:
  - "Gaia DR4 5805243926609660032"
  - "Gaia DR4 1798008584396457088"
summary_rows:
  - label: "Gaia DR4 Sample"
    value: "17,416 unique hits (10 indexed slices)"
    dim: "poe > 5, RUWE < 1.4, vis >= 12; 119 top candidates hydrated with full covariance"
  - label: "D^6 Positive Controls"
    value: "2/2 recovered (D^6-1, D^6-2)"
    dim: "100% recovery for known D^6 WDs with poe > 5; 6 fainter known D^6 WDs have poe < 5"
  - label: "Uncataloged D^6 / Hills HVS"
    value: "0 confirmed survivors"
    dim: "All 31 faint DR4 RVS |RV| ~ 674-993 km/s hits fail spectroscopic reliability vetting"
  - label: "Borderline Halo Survivors"
    value: "2 non-WD halo stars (547-621 km/s)"
    dim: "PS1-Gaia dPM <= 2.4 mas/yr; bound in DR3 or heavy-halo potential; r_min_GC >= 8.7 kpc"
reproduce:
  command: "python3 -O query_gaia_dr4.py && python3 -O hydrate_and_vet.py && python3 -O final_vetting.py"
  files: []
  repo: "https://github.com/rpinho/space/tree/main/gaia_dr4_d6_hvs_null_2027"
  data_inputs: "ESA Gaia DR4 (gaiadr4.gaia_source), Gaia DR3 (gaiadr3.gaia_source), Pan-STARRS1 DR2, 2MASS/SDSS."
credit:
  observed_by: "ESA Gaia (DR3, DR4); Pan-STARRS1"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted archival analysis"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "ESA Gaia DR4 + Gaia DR3 + Pan-STARRS1 DR2"
  release: "Public archival releases through Dec 2026"
  usage_rules: "CC-BY-4.0; public astronomy archives"
known_check:
  date: "2027-01-02"
  sources:
    - "Shen et al. (2018) D^6-1/2/3 catalog"
    - "El-Badry et al. (2023) hypervelocity white dwarf catalog"
  result: "Recovers 2/2 known D^6 stars with Gaia DR4 parallax_over_error > 5 and confirms zero uncataloged D^6 white dwarfs above that astrometric threshold."
reported_to: "GitHub (rpinho/space)"
---

## Evidence
- Queried `gaiadr4.gaia_source` across 10 indexed proper-motion and radial-velocity staircase slices (`17,416` unique hits) with strict quality cuts (`parallax_over_error > 5`, `ruwe < 1.4`, `astrometric_excess_noise < 1.0`, `ipd_frac_multi_peak <= 2`, `visibility_periods_used >= 12`).
- Demonstrated that failing to subtract Gaia DR4's `tentative_parallax_bias` (`-0.055` to `-0.065 mas`) inflates distances of distant giants by `40-75%` and creates hundreds of spurious `v_tan > 1,000 km/s` candidates.
- After bias-corrected 100,000-trial covariance-sampled Monte Carlo kinematics, Pan-STARRS1 DR2 multi-epoch PM checks, and RK4 Milky Way orbit integration, only 5 astrometric stars remain unbound (`P_unbound >= 0.80`): known `D^6-1`, known `D^6-2`, known binary-suspect halo giant `6319177312362752384`, and two marginal non-WD halo stars (`2486648389207917952`, `2106311133727343872`).
- All 31 new faint Gaia DR4 RVS `|RV| ~ 674-993 km/s` hits fail reliability vetting (faint M dwarfs, low RVS S/N `5.3-7.1`, `rv_renormalised_gof = 28.0`, or mis-assigned hot subdwarf templates).

## Limitations
- Strictly restricted to `parallax_over_error > 5`; six known fainter `D^6` white dwarfs (`D^6-3` and five El-Badry+23 systems) fall below `poe = 5` in Gaia DR4.

## Reproduce
Clone `https://github.com/rpinho/space` (`gaia_dr4_d6_hvs_null_2027/`). All scripts run under `python3 -O` with `ast.Assert == 0`. Not externally peer-reviewed.
