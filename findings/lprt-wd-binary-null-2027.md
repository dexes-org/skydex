---
id: lprt-wd-binary-null-2027
name: "Multi-Archive Search for Long-Period Radio Transients (LPRTs) and Radio-Active WD/M-Dwarf Binaries"
short_description: "3-channel RACS Stokes V + LoTSS DR3 + Gaia DR3/ZTF search finds 0 new >5-sigma LPRTs (f_LPRT < 0.0513%)"
claim: "A three-channel radio/optical search across all 221 RACS-low2 Stokes V circularly polarized sources, 6,635 clean northern Gaia DR3 white dwarfs and WD-MS bridge stars (d < 100 pc), and 9,848 northern Gaia DR3 non-single-star low-mass binaries (M_G > 8, d < 300 pc) cross-matched against LOFAR LoTSS DR3 (144 MHz), LoTSS DR2, RACS-low1/low2/mid, MAST TIC v8.2, Pan-STARRS DR2, and ZTF DR24 recovers positive controls AR Sco and ILT J1101+5521 while finding zero uncataloged > 5-sigma LPRTs. This sets a 95% CL upper limit on 144 MHz radio-loud (S_144 > 0.5 mJy) local WD/bridge LPRTs of f_LPRT < 0.0513% (space density rho_LPRT < 1.63e-6 pc^-3)."
claim_type: null-result
kind: radio-transient-audit
uat:
  - "Radio astronomy"
  - "White dwarf stars"
  - "Pulsars"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2027-01-02"
identifiers:
  - "AR Sco"
  - "ILT J1101+5521"
  - "LoTSS DR3"
summary_rows:
  - label: "Channel 1 (RACS Stokes V)"
    value: "221 sources (52 variable/transient)"
    dim: "All apparent short-P ZTF hits vetoed as dMe starspot rotation or flare aliases"
  - label: "Channel 2 (100 pc WDs x LoTSS DR3)"
    value: "6,635 WDs/bridge stars (5,839 in footprint)"
    dim: "3 matches < 2 arcsec vs 4.60 MC expected (all vetoed as extended/steady radio galaxies)"
  - label: "Channel 3 (300 pc NSS x LoTSS DR3)"
    value: "9,848 low-mass NSS binaries"
    dim: "2 low-significance compact matches (0.514 MC expected, P = 0.0951); 0 > 5-sigma"
  - label: "95% CL Upper Limit (d < 100 pc)"
    value: "f_LPRT < 0.0513% (< 1 in 1,949)"
    dim: "rho_LPRT (S_144 > 0.5 mJy) < 1.63e-6 pc^-3"
reproduce:
  command: "python3 -O final_vet_and_mc.py"
  files: []
  repo: "https://github.com/rpinho/space/tree/main/lprt_wd_binary_null_2027"
  data_inputs: "CASDA RACS-low1/low2/mid & Stokes V (AS110), ASTRON VO LoTSS DR2/DR3, ESA Gaia DR3/DR4, MAST TIC v8.2, Pan-STARRS DR2, ZTF DR24."
credit:
  observed_by: "ASKAP/RACS, LOFAR/LoTSS, ESA Gaia, ZTF, Pan-STARRS"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted archival analysis"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "RACS Stokes V + LoTSS DR3 + Gaia DR3 + ZTF DR24"
  release: "Public archival releases through 2026"
  usage_rules: "CC-BY-4.0; public astronomy archives"
known_check:
  date: "2027-01-02"
  sources:
    - "Duchesne et al. (2026, PASA, RACS VIII Stokes V catalog)"
    - "de Ruiter et al. (2025, ILT J1101+5521); Marsh et al. (2016, AR Sco)"
  result: "Recovers AR Sco, ILT J1101+5521, and RACS Stokes V benchmarks; confirms zero uncataloged > 5-sigma LPRTs across all 3 channels."
reported_to: "GitHub (rpinho/space)"
---

## Evidence
- **Positive controls:** End-to-end recovery verified on `AR Sco` (`RACS_1618-25_4256`, `2.491 mJy`), `ILT J1101+5521` (`ILTJ110150.50+552119.8`, `SNR = 11.8`), and known RACS Stokes V stars/pulsars (`UV Ceti`, `PSR B0950+08`, `PSR B1133+16`, `UX Ari`, `CF Tuc`).
- **Channel 1 (`221` RACS-low2 Stokes V):** Flare-clipped multi-band (`zg` vs `zr`) ZTF periodograms vetoed every apparent short-period optical hit as ordinary flaring dMe starspot rotation or small-N flare aliasing.
- **Channel 2 (`6,635` WDs/bridge stars x LoTSS DR3):** `3` matches within `2.0"` vs `4.60` MC expected (`P = 0.8362`); all 3 vetoed as extended/steady radio galaxies.
- **Channel 3 (`9,848` NSS low-mass binaries x LoTSS DR3):** `2` sub-arcsecond compact matches (`ILTJ171742.84+501019.8`, `ILTJ153450.53+180004.9`) against `0.514` MC expected (`P_MC(>=2) = 0.0951`), logged strictly as low-significance follow-up targets without a second 144 MHz epoch or Stokes V confirmation.

## Limitations
- Single-epoch LoTSS DR3 imaging cannot distinguish steady faint ECMI M-dwarf binaries or chance background alignments from intermittent LPRTs without multi-epoch or Stokes V follow-up.

## Reproduce
Clone `https://github.com/rpinho/space` (`lprt_wd_binary_null_2027/`). Not externally peer-reviewed.
