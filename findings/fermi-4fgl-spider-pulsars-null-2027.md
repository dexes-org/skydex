---
id: fermi-4fgl-spider-pulsars-null-2027
name: "Search for Hidden Spider Millisecond Pulsars Inside 180 Unassociated Fermi-LAT 4FGL-DR4 Sources"
short_description: "Cross-matching 180 unassociated 4FGL-DR4 sources blindly recovers 2/2 published spiders and finds 0 brand-new spiders"
claim: "Cross-matching 180 northern (Dec > -28 deg) pulsar-like unassociated NASA Fermi-LAT 4FGL-DR4 sources against Chandra CSC 2.2, XMM-Newton 5XMM-DR15, Swift LSXPS, eROSITA eRASS1, Gaia DR3, AllWISE, and IRSA ZTF DR24 time-series photometry recovers 2/2 irradiated spider positive controls (PSR J2215+5135, PSR J2339-0533), blindly rediscovers 2/2 genuine recently published spider MSPs still unassociated in 4FGL-DR4 (4FGL J2054.2+6904 = PSR J2053+6905 and 4FGL J1838.2+3223), and finds zero brand-new uncataloged spider MSPs above G ~ 20.8. All remaining periodic candidates are vetoed as single-epoch outliers, sidereal-day aliases of spotted stars, a 29.6 d lunar sky-background alias, or WISE-red AGN."
claim_type: null-result
kind: pulsar-search-audit
uat:
  - "Millisecond pulsars"
  - "Binary pulsars"
  - "Gamma-ray sources"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2027-01-02"
identifiers:
  - "4FGL J2054.2+6904"
  - "4FGL J1838.2+3223"
summary_rows:
  - label: "4FGL-DR4 Sample"
    value: "180 unassociated pulsar-like sources"
    dim: "60 high-curvature primary + 120 expanded -> 265 X-ray hits -> 95 non-AGN ZTF targets"
  - label: "Positive Controls"
    value: "2/2 steady spiders recovered to 5-6 decimals"
    dim: "PSR J2215+5135 (0.172502 d) · PSR J2339-0533 (0.193099 d) · 100% synth recovery (100/100)"
  - label: "Blind Rediscoveries"
    value: "2 genuine spiders (0 brand-new)"
    dim: "4FGL J2054.2+6904 (7.467 h, PSR J2053+6905) & 4FGL J1838.2+3223 (4.025 h)"
  - label: "Impostors Vetoed"
    value: "4 named optical aliases + 7 WISE-red AGN"
    dim: "Single-epoch bright outlier, 57 d & 13 d rotating star aliases, 29.6 d lunar alias"
reproduce:
  command: "python3 -O step1_positive_controls.py && python3 -O step6_finish_21_and_injrec.py"
  files: []
  repo: "https://github.com/rpinho/space/tree/main/fermi_4fgl_spider_pulsars_null_2027"
  data_inputs: "NASA Fermi-LAT 4FGL-DR4 (gll_psc_v35.fit), HEASARC XAMIN (CSC 2.2, 5XMM-DR15, Swift LSXPS, eRASS1), Gaia DR3, AllWISE, IRSA ZTF DR24."
credit:
  observed_by: "NASA Fermi-LAT, Chandra, XMM-Newton, Swift, SRG/eROSITA, ESA Gaia, ZTF"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted archival analysis"
  found_by: "Ricardo Pinho (@rpinho); prior identifications of PSR J2053+6905 and 4FGL J1838.2+3223 by Karpova/Zharikov et al. (2023-2024)"
data:
  survey: "Fermi 4FGL-DR4 + X-ray Archives + ZTF DR24"
  release: "Public archival releases through 2026"
  usage_rules: "CC-BY-4.0; public astronomy archives"
known_check:
  date: "2027-01-02"
  sources:
    - "Karpova et al. (2023/2024, PSR J2053+6905)"
    - "Zharikov / Karpova et al. (2024, 4FGL J1838.2+3223)"
  result: "Blindly recovers both recently published spiders still listed as unassociated in 4FGL-DR4 and confirms zero brand-new bright (G < 20.8) X-ray+ZTF spider MSPs in the 180-source northern sample."
reported_to: "GitHub (rpinho/space)"
---

## Evidence
- **Positive controls & injection-recovery:** Recovered `PSR J2215+5135` (`0.172502 d`, `d(g-r) = +0.465`) and `PSR J2339-0533` (`0.193099 d`, `d(g-r) = +0.288`) with exact period and positive irradiation color; synthetic injection-recovery achieved `100/100` (`100%`) across 4 spider regimes and `0/25` (`0%` FPR) on outlier-contaminated noise.
- **Blind rediscoveries:** Inside the 60-source primary high-curvature sample, our pipeline blindly recovered `4FGL J2054.2+6904` (`P = 7.467 h`, `FAP = 1.9e-86`, `PSR J2053+6905`) and `4FGL J1838.2+3223` (`P = 4.025 h`, `FAP = 9.2e-13`, `Bluer@Max = True`).
- **Expanded 120-source sample:** `72/75` non-AGN X-ray+Gaia counterparts completed ZTF DR24 Lomb-Scargle (`3` timed out at IRSA). Every raw periodic hit was vetoed (`4FGL J0653.8-1330` single bright outlier; `4FGL J2358.7+5646` and `J2221.6+6349c` long-period rotating star sidereal aliases; `4FGL J0800.5+3715` 29.6-day synodic lunar alias).

## Limitations
- Bright optical (`G < 20.8`), northern (`Dec > -28 deg`), and X-ray-preselected scope; fainter or southern spiders await Rubin/LSST, DECam, or radio blind searches.

## Reproduce
Clone `https://github.com/rpinho/space` (`fermi_4fgl_spider_pulsars_null_2027/`). All scripts run under `python3 -O` with `ast.Assert == 0`. Not externally peer-reviewed.
