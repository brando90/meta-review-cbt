# CKPT_exp10 — Public-Dataset RCT & IPD Sensitivity Checks

- **Created:** `12-29-2026 19:22 CST`
- **Last updated:** `12-29-2026 19:35 CST`
- **Goal:** Execute pre-registered formal TOST equivalence, propensity-score overlap weighting, and bottom-quartile nonlinearity checks on `Donegan et al. (2025)` + `Wettstein et al. (2026)` IPD (Arm 10A) and study-unique REML+HKSJ trial-level RCT sensitivity analyses across 6 ODC-By-1.0 Metapsy databases (Arm 10B).
- **What ran:** `scripts/run_public_sensitivity_checks.py` and `tests/test_public_sensitivity_checks.py` (`5/5` PASS) against SHA-256-verified OSF (`2`) and Zenodo/GitHub Metapsy (`6`) datasets.
- **Results:** Arm 10A establishes equivalence at `abs(partial r) < 0.20` (`4/4`, `p_TOST_Holm <= 1.04e-4`) and `< 0.10` outcome-SD slope in `T2` (`min_equiv90 = 0.086` SD), while bounding between-arm interactions at `0.171–0.215` SD; overlap weighting (`max abs(SMD) <= 7.0e-7`), bottom-quartile (`<= P25`) tail tests, and PIPS Two-Step QC (`705/781` combined, `747/781` stay-rate) are `100%` null. Arm 10B confirms waitlist inflation in Anxiety (`+0.360 [+0.141, +0.580], p_Holm = 0.0044`, `k=135`) and Depression (`+0.353 [+0.171, +0.534], p_Holm = 0.00064`, `k=259`), Low-RoB attenuation (`-0.212 [-0.360, -0.064], p_Holm = 0.0104`, `k=394`), Low-RoB CBT vs. Behavioral Activation parity (`+0.077 [-0.216, +0.370], p_Holm = 0.604`, `k=120`), and a `40.0% [36.9%, 43.2%]` (`k=271` unique studies / `275` pairs across `7` disorders in the `8`-disorder database; `4,819/12,271` vs. `1,614/9,846`) CBT response ceiling (`~60.0%` non-response).
- **Stuck / blocked:** `nothing`
- **Next steps:**
  1. `[p 10/10]` Integrate verified findings and `fig4_public_sensitivity_tost_and_metapsy.pdf` into Sections 7, 11, and 12 of `latex/`.
- **Brando to-do:** `none`

## Log
- `12-29-2026 19:22 CST` -- Created and locked `PREREG.md` at `2f77c53` before running Arm 10A / Arm 10B scripts.
- `12-29-2026 19:35 CST` -- Completed Arm 10A & Arm 10B (`5/5` unit tests PASS; `fig4_public_sensitivity_tost_and_metapsy.pdf` rendered).
