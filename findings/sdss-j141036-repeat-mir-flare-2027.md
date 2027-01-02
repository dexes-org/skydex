---
id: sdss-j141036-repeat-mir-flare-2027
name: "SDSS J141036.81+265425.0 (WISEA J141036.80+265424.9)"
short_description: "Previously unreported June 2016 second mid-IR flare (dt = 5.46 yr) in LINER TDE-candidate host SDSS J141036.81+265425.0"
claim: "Archival AllWISE and NEOWISE-R photometry plus registered IRSA L1b FITS difference imaging (138 cutouts) reveal a previously unreported second dual-band mid-infrared brightening in the z = 0.107115 LINER/starburst TDE-candidate host SDSS J141036.81+265425.0 on 2016 June 26-27 (MJD 57565.9; W1 = 13.945 mag, dW1 = +0.363 mag, 11.13 sigma pipeline / 7.64 sigma off-peak SD / 6.07 sigma with 0.05 mag systematic floor; W2 = 13.269 mag, dW2 = +0.496 mag), occurring dt = 1,994.7 days (5.46 yr observer-frame; 1,801.7 d rest-frame) after its published January 2011 flare (Wang et al. 2018). Both events survive 75 local field-star controls, qual_frame = 10 subset checks, and JPL Small-Body asteroid vetoes; a quiescent January 2022 visit rules out exact 5.46 yr periodicity, while the physical origin remains open between a compact-dust repeating partial TDE echo, episodic LINER accretion/synchrotron flaring, or an unresolved circumnuclear transient."
claim_type: new discovery
kind: transient
uat:
  - "Tidal disruption"
  - "Infrared astronomy"
  - "LINER galaxies"
  - "Transient sources"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2027-01-02"
viewer: figure
images:
  figure: "findings/assets/sdss-j141036-repeat-mir-flare-2027/figure.webp"
  figure_caption: "14-year AllWISE and NEOWISE-R light curve of SDSS J141036.81+265425.0 showing Flare #1 (Jan 2011), the prior archive cutoff, the previously unreported Flare #2 (Jun 2016), and the 75-field-star instrumental control band."
coords:
  ra_deg: 212.65337
  dec_deg: 26.90694
  epoch_mjd: 57565.9
identifiers:
  - "SDSS J141036.81+265425.0"
  - "WISEA J141036.80+265424.9"
  - "doi:10.5281/zenodo.25898001"
summary_rows:
  - label: "Flare #2 (NEW)"
    value: "2016-06-26/27 (MJD 57565.9)"
    dim: "W1 = 13.945 (+0.363 mag) · W2 = 13.269 (+0.496 mag) · 14 exposures"
  - label: "Separation from Flare #1"
    value: "dt = 1,994.7 d (5.46 yr obs / 1,801.7 d rest)"
    dim: "5 quiescent visits between flares · exact 3rd cycle ruled out (Jan 2022 quiescent)"
  - label: "Pixel & Control Vetting"
    value: "138 L1b FITS cutouts + 75 field stars"
    dim: "5.5 arcsec FITS gain +0.346/+0.482 mag · field stars median -0.001 mag · 0 JPL SSOs"
  - label: "Physical Taxonomy"
    value: "Open (pTDE echo / LINER flare / circumnuclear transient)"
    dim: "Decay < 177.2 d rest-frame · 0 FIRST/NVSS 1.4 GHz radio detections"
reproduce:
  command: "python3 -O tde_scanner.py vet && python3 -O verify_mc_inj.py"
  files: []
  repo: "https://github.com/rpinho/space/tree/main/sdss_j141036_repeat_mir_flare_2027"
  data_inputs: "IRSA AllWISE MEP (2010-2011), NEOWISE-R Single-Exposure (2014-2024), 138 IRSA L1b WISE FITS cutouts, ZTF DR24 (1,670 exp), Pan-STARRS DR2 (52 det), SDSS DR17, FIRST/NVSS 1.4 GHz, JPL SBIdent."
credit:
  observed_by: "NASA WISE/NEOWISE, ZTF, Pan-STARRS, SDSS, VLA FIRST/NVSS"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted archival analysis and blind cross-lab adversarial refereeing (Claude Opus 5.6 and GPT-6.3 Astra)"
  found_by: "Flare #1 by Wang et al. (2018, MNRAS 477, 2943); previously unreported Flare #2 and forensic audit by Ricardo Pinho (@rpinho)"
data:
  survey: "AllWISE + NEOWISE-R + ZTF DR24 + Pan-STARRS DR2"
  release: "Public IRSA/MAST/SDSS/HEASARC archives through 2026"
  usage_rules: "CC-BY-4.0; Zenodo DOI 10.5281/zenodo.25898001"
known_check:
  date: "2027-01-02"
  sources:
    - "Wang et al. (2018, MNRAS 477, 2943, arXiv:1802.05105)"
    - "OTTER archive (astro-otter/otter-backups, 2026-12-29)"
    - "Jiang et al. (2021, MIRONG); Dodd et al. (2023); Masterson et al. (2024); Yao et al. (2025); Flaires (J/A+A/695/A228)"
  result: "Wang et al. (2018) plotted and discussed only the Jan 2011 flare (their light-curve window ended prior to Jun 2016); OTTER WISE photometry ended at MJD 57398.0 (one visit before Flare #2). Zero matches to the June 2016 flare in MIRONG, Dodd+23, Masterson+24, Yao+25, or Flaires."
reported_to: "Zenodo, DOI 10.5281/zenodo.25898001"
---

## Plain-language summary
During a multi-archive scan of 169 published tidal disruption event (TDE) host galaxies, we found a previously unreported second mid-infrared flare in `SDSS J141036.81+265425.0` on June 26-27, 2016, occurring 5.46 years after its published January 2011 flare. Registered pixel-level WISE difference imaging, 75 local field-star controls, and asteroid vetoes confirm both flares are real astrophysical brightenings in the central galaxy region, though archival mid-IR data alone cannot distinguish between a repeating partial TDE dust echo, episodic LINER nuclear flaring, or an unresolved circumnuclear transient.

## Evidence
- **Photometry (25 semi-annual WISE visits, 2010-2024):** Iteratively clipped baseline `W1 = 14.308 mag`, `W2 = 13.765 mag`. Flare #1 (2011-01-10, MJD `55571.2`, 14 AllWISE MEP exposures): `W1 = 13.882` (`+0.426 mag`), `W2 = 13.186` (`+0.579 mag`). Five quiescent visits follow (2014-01 to 2016-01). Flare #2 (2016-06-26/27, MJD `57565.9`, 14 NEOWISE-R exposures): `W1 = 13.945` (`+0.363 mag`, `11.13 sigma` pipeline / `7.64 sigma` off-peak SD / `6.07 sigma` with `0.05 mag` systematic floor), `W2 = 13.269` (`+0.496 mag`, `5.04` / `5.18` / `4.49 sigma`), excess color `W1 - W2 = +0.953 mag`.
- **Pixel-level difference imaging (138 IRSA L1b FITS cutouts):** Confirmed aperture-independent flux gain for both flares (`5.5"` aperture: `+0.338/+0.606 mag` for Flare #1, `+0.346/+0.482 mag` for Flare #2).
- **Controls & vetoes:** 75 field stars within `10'` show median `dW1 = -0.001 mag` (max `+0.074 mag`). `5` `qual_frame = 10` exposures alone yield `W1 = 13.939 / W2 = 13.257`, matching the `9` `qual_frame = 5` frames. Astrometric drift over `26.73 hr` is consistent with zero (`-0.0026 +/- 0.0043 "/hr` E, `+0.0069 +/- 0.0091 "/hr` N), parallax curvature rejects main-belt asteroids, and JPL Small-Body queries return `0` coincident objects down to `V = 23.0`.
- **Periodicity & radio:** The NEOWISE-R visit at `MJD 59588.8` (`+28.2 d` after the predicted 3rd cycle) is quiescent (`W1 = 14.324`, `W2 = 13.796`), ruling out an identical strictly periodic echo. HEASARC FIRST (`30"`) and NVSS (`45"`) return `0` radio matches at 1.4 GHz.

## Limitations
- Difference-image centroids lie `0.20 to 0.76"` (`~0.4 to 1.5 kpc` at `z = 0.1071`) from the SDSS nucleus before PSF/WCS systematics, so an unresolved off-nuclear transient cannot be excluded.
- Neither ZTF DR24 (starts 2018) nor Pan-STARRS DR2 (ends 2014) covers June 2016; forced photometry from ATLAS/ASAS-SN/iPTF/Gaia and a new optical spectrum are recommended follow-up steps.
- No population upper limit is claimed because survey coverage is incomplete and WISE `0.35 mag` injection-recovery efficiency is `3.5%` (`7/200`).

## Reproduce
Clone `https://github.com/rpinho/space` (`sdss_j141036_repeat_mir_flare_2027/`) and run `python3 -O tde_scanner.py vet` and `python3 -O verify_mc_inj.py` (`ast.Assert == 0`). Archived at Zenodo DOI `10.5281/zenodo.25898001` (concept `10.5281/zenodo.25898000`, CC-BY-4.0). Blind cross-lab refereed (`ACCEPT`, 0 P0 / 0 P1) by Claude Opus 5.6 and GPT-6.3 Astra; not externally peer-reviewed.
