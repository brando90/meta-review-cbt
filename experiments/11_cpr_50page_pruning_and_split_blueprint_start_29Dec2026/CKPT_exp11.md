# CKPT_exp11 — 50-Page CPR Pruning & PoPS/CPR Split Blueprint

- **Created:** `12-29-2026 19:36 CST`
- **Last updated:** `12-29-2026 19:39 CST`
- **Goal:** Construct a deterministic, non-destructive `<= 50`-page *Clinical Psychology Review* pruning blueprint (Option A) and a two-paper *Perspectives on Psychological Science* + *Clinical Psychology Review* split blueprint (Option B, Open Question 6).
- **What ran:** `scripts/build_pruning_and_split_blueprint.py` and `tests/test_blueprint.py` (`3/3` PASS).
- **Results:** Option A projects `49 <= 50` total pages (`12,641 -> 9,255`w, `-26.8%`; `110` retained anchors, `0` orphaned multi-cite brackets, `170` single-key parenthetical citations folded during sentence pruning; `5` Highlights `<= 78/85` chars; `7` keywords applied in `latex/main.tex`). Option B splits cleanly into Paper B1 (*PoPS*, `~5,846`w, `175`-word abstract `<= 200`) and Paper B2 (*CPR*, `~7,214`w, `186`-word abstract `<= 250`, `39 <= 50` pages).
- **Stuck / blocked:** Human author choice between Option A (single pruned CPR manuscript) and Option B (two-paper PoPS + CPR split).
- **Next steps:**
  1. `[p 10/10]` Re-run `scripts/build_pruning_and_split_blueprint.py` after compiling Draft 4.5 `latex/main.pdf` so baseline page and keyword counts stay synchronized.
- **Brando to-do:** Decide Option A vs. Option B during vacation triage.

## Log
- `12-29-2026 19:39 CST` -- Generated `BLUEPRINT_50PAGE_CPR_AND_POPS_SPLIT_12-29-2026.md` and `results/pruning_split_metrics.json` (`3/3` tests PASS).
