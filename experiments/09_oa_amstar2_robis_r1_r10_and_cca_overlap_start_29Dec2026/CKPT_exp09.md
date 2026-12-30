# CKPT_exp09 — Expanded R1–R10 OA AMSTAR-2/ROBIS (Phase 3) & CCA Overlap Audit

- **Created:** `12-29-2026 19:36 CST`
- **Last updated:** `12-29-2026 19:39 CST`
- **Goal:** Expand AMSTAR-2 and ROBIS (including preliminary Phase 3) full-text appraisal beyond Wave 1's `10/24` across all ten failure domains (`R1–R10`), and compute exact Pieper et al. (2014) Corrected Covered Area (CCA) primary-study overlap matrices.
- **What ran:** Retrieved and verified `25` additional open-access / PMC systematic review full texts (`35/48 = 72.9%` total), ran `scripts/audit_expanded_amstar2_robis_cca.py`, and passed `tests/test_exp09_amstar2_robis_cca.py` (`3/3` PASS).
- **Results:** `10/10` (`100%`) of `R1–R10` covered by full-text reviews (`35/48`); `20/35` registered protocol (`I2`), `8/35` (`4/35` strict) study-level excluded list (`I7`); AMSTAR-2 `7/35` High/Mod (`4/35` strict), `13/35` Low (`15/35` strict), `15/35` Critically Low (`16/35` strict); ROBIS Phase 3 `17/35` Low, `13/35` Unclear, `5/35` High; CCA `19.33%` (Very High, `34.98%` 2-way efficacy-vs-response) in Depression CBT syntheses and `12.00%` (High) in Anxiety/Transdiagnostic CBT syntheses.
- **Stuck / blocked:** `12` paywalled full texts + `1` PDF-only PMC deposit (`Vittengl2007Relapse` `PMC2630051`) require human institutional library retrieval before dual-rater completion.
- **Next steps:**
  1. `[p 10/10]` Update `latex/sections/02-method.tex` and rebuild `latex/main.pdf`.
- **Brando to-do:** `none`

## Log
- `12-29-2026 19:39 CST` -- Completed `35/48` (`10/10` reasons `R1–R10`) full-text AMSTAR-2/ROBIS Phase 3 + CCA overlap audit (`3/3` tests PASS).
