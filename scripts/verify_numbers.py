#!/usr/bin/env python3
"""Deterministic repository-wide number, citation, overfull, privacy, and BibTeX verifier.

Cross-checks exact empirical figures dynamically against:
  - experiments/{07,08,09,10,11}/results/*.json and experiments 12, 15 and 16
  - latex/main.tex, latex/sections/*.tex, latex/tables/tab_amstar2_robis.tex, latex/main.log
  - deep-research/references.bib
  - README.md, review/venue.md, review/HONEST_VENUE_READINESS_ASSESSMENT_12-{28,29}-2026.md

Supports --self-test to run negative-mutation checks confirming that mutating
any verified manuscript token raises an immediate failure.
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import re
from pathlib import Path
from typing import Callable

REPO = Path(__file__).resolve().parents[1]


def load_json(rel: str) -> dict:
    return json.loads((REPO / rel).read_text())


def check_tex_and_bib(read_rel: Callable[[str], str], e11: dict, errors: list[str]) -> int:
    checks = 0
    main_tex = read_rel("latex/main.tex")
    checks += 1
    if "Draft 4.7 for feedback. Not submitted." not in main_tex:
        errors.append("[main_footer] Missing Draft 4.7 footer in latex/main.tex")
    kw_m = re.search(r"\\begin\{keyword\}(.*?)\\end\{keyword\}", main_tex, re.S)
    checks += 1
    if not kw_m:
        errors.append("[keywords] Missing keyword block in latex/main.tex")
    else:
        kws = [k.strip() for k in kw_m.group(1).split(r"\sep") if k.strip()]
        if not (1 <= len(kws) <= 7) or len(kws) != e11["current_manuscript"]["keywords_count"]:
            errors.append(f"[keywords] Expected 7 keywords matching Exp 11, got {len(kws)}")

    bib_txt = read_rel("deep-research/references.bib")
    dois = [m.group(1).strip().lower() for m in re.finditer(r"^\s+doi\s*=\s*\{(.*)\},?\s*$", bib_txt, re.M)]
    dup_dois = [d for d, cnt in collections.Counter(dois).items() if d and cnt > 1]
    checks += 1
    if dup_dois:
        errors.append(f"[bib_dup_doi] Duplicate DOIs in references.bib: {dup_dois}")

    log_txt = read_rel("latex/main.log")
    checks += 3
    if "Citation `" in log_txt and "undefined" in log_txt:
        errors.append("[latex_log] Undefined citations in latex/main.log")
    if "Reference `" in log_txt and "undefined" in log_txt:
        errors.append("[latex_log] Undefined references in latex/main.log")
    body_overfulls = [
        ln for ln in log_txt.splitlines()
        if ln.startswith("Overfull ")
    ]
    if body_overfulls:
        errors.append(f"[latex_log] Body Overfull hboxes found: {body_overfulls}")
    return checks


def check_manuscript_sections(
    require_in: Callable[[str, str, str], None], e07: dict, e09: dict, e10: dict
) -> None:
    assert e09["total_tracked_reviews"] == 48 and e09["full_text_total"] == 35
    dep_cca = e09["cca_primary_study_overlap"]["depression_cbt_3source_cluster"]["cca_pct"]
    dep_2w = e09["cca_primary_study_overlap"]["depression_efficacy_vs_response_2way"]["cca_pct"]
    anx_cca = e09["cca_primary_study_overlap"]["anxiety_transdiagnostic_6source_cluster"]["cca_pct"]
    for tok in [
        "48 core and domain-anchor systematic reviews",
        "Thirty-five of the 48 reviews (72.9\\%)",
        "R1: 5, R2: 4, R3: 8, R4: 3, R5: 3, R6: 1, R7: 4, R8: 3, R9: 7, R10: 3",
        "20 of 35 (57.1\\%)",
        "8 of 35 (22.9\\%; 4 of 35 [11.4\\%]",
        "7 of 35 (20.0\\%; 4 of 35 [11.4\\%] strict)",
        "13 of 35 (37.1\\%; 15 of 35 [42.9\\%] strict)",
        "15 of 35 (42.9\\%; 16 of 35 [45.7\\%] strict)",
        "17 of 35 (48.6\\%) rated Low, 13 of 35 (37.1\\%) Unclear, and 5 of 35 (14.3\\%) High",
        f"\\text{{CCA}}={dep_cca:.2f}\\%",
        f"${dep_2w:.2f}\\%$ pairwise",
        f"\\text{{CCA}}={anx_cca:.2f}\\%",
    ]:
        require_in("latex/sections/02-method.tex", tok, "exp09_sec02")

    c10 = e10["arm10b_metapsy_open_rct_sensitivity"]["confirmatory_holm4"]
    s10 = e10["arm10b_metapsy_open_rct_sensitivity"]["strata_reml_hksj"]
    r10 = e10["arm10b_metapsy_open_rct_sensitivity"]["response_rates_8disorders"]
    for disorder in ("anxiety", "depression"):
        est = s10[f"{disorder}_cbt_low_rob_non_waitlist"]
        k, g = est["k"], est["pooled_g"]
        lo, hi = est["ci95_hksj"]
        require_in("latex/sections/07-evidence.tex", f"$k={k}$ low-risk non-waitlist" if disorder == "anxiety"
                   else f"$k={k}$, $g={g:.2f}$", "restricted_trials")
        require_in("latex/sections/07-evidence.tex", f"$g={g:.2f}$ $[{lo:.2f}, {hi:.2f}]$", "restricted_interval")
        require_in("latex/cpr/review.tex", f"$g={g:.2f}$, 95\\% CI $[{lo:.2f},{hi:.2f}]$", "short_interval")
    trials = e10["arm10b_metapsy_open_rct_sensitivity"]
    risk = c10['H10B_3_low_rob_attenuation_anx_dep']
    require_in('latex/brief.tex',
               f"Across {risk['k_unique_studies']} trials, the {risk['n_low_rob']} at low risk",
               'brief_risk_denominator')
    prediction = s10["depression_cbt_low_rob_non_waitlist"]["pi95"]
    for path in ("latex/sections/07-evidence.tex", "latex/cpr/review.tex"):
        require_in(path, f"$[{prediction[0]:.2f},{prediction[1]:.2f}]$", "prediction_interval")
        for disorder in ("anxiety", "depression"):
            pet = trials["small_study_egger_pet"][disorder + "_cbt"]
            lower, upper = pet["pet_ci95"]
            digits = 3 if abs(lower) < .01 else 2
            require_in(path, f"$g={pet['pet_intercept_g_at_se0']:.2f}$ "
                       f"(95\\% CI $[{lower:.{digits}f},{upper:.2f}]$)", "pet_interval")
            mantissa, exponent = f"{pet['egger_p_value']:.1e}".split("e")
            require_in(path, f"$p={mantissa}\\times 10^{{{int(exponent)}}}$", "egger_p")
    for tok in [
        f"$k={c10['H10B_1_anxiety_waitlist_inflation']['k_unique_studies']}$",
        f"$\\Delta g=+{c10['H10B_1_anxiety_waitlist_inflation']['delta_g_waitlist_minus_nonwl']:.2f}$",
        "$p_{\\text{Holm}}=.0044$",
        f"$k={c10['H10B_2_depression_waitlist_inflation']['k_unique_studies']}$",
        f"$\\Delta g=+{c10['H10B_2_depression_waitlist_inflation']['delta_g_waitlist_minus_nonwl']:.2f}$",
        "$p_{\\text{Holm}}=.00064$",
        f"$k={c10['H10B_3_low_rob_attenuation_anx_dep']['k_unique_studies']}$",
        f"$\\Delta g={c10['H10B_3_low_rob_attenuation_anx_dep']['delta_g_low_minus_nonlow']:.2f}$",
        "$p_{\\text{Holm}}=.0104$",
        f"$k={s10['depression_cbt_low_rob_non_waitlist']['k']}$, $g={s10['depression_cbt_low_rob_non_waitlist']['pooled_g']:.2f}$",
        f"$k={c10['H10B_4_low_rob_cbt_vs_bat_parity']['k_unique_disjoint_studies']}$",
        "$p_{\\text{Holm}}=.604$",
    ]:
        require_in("latex/sections/07-evidence.tex", tok, "exp10b_sec07")

    rig = r10["cbt_all_8disorders_ig"]
    rlr = r10["cbt_low_rob_8disorders_ig"]
    for tok in [
        f"$k={rig['k_studies']}$ unique CBT randomized trials (${rig['k_study_disorder_pairs']}$ study-by-disorder comparisons) spanning seven psychiatric disorders",
        f"${rig['raw_events']:,}$".replace(",", "{,}") + f" responders among ${rig['raw_n']:,}$".replace(",", "{,}"),
        f"${rig['pooled_rate']*100:.1f}\\%$ (95\\% HKSJ CI $[{rig['ci95_hksj'][0]*100:.1f}\\%, {rig['ci95_hksj'][1]*100:.1f}\\%]$",
        f"${rlr['pooled_rate']*100:.1f}\\%$ $[{rlr['ci95_hksj'][0]*100:.1f}\\%, {rlr['ci95_hksj'][1]*100:.1f}\\%]$ across $k={rlr['k_studies']}$ low-risk-of-bias trials",
    ]:
        require_in("latex/sections/12-nonresponse.tex", tok, "exp10b_sec12")

    assert e07["n_total_source_records"] == 1401 and e07["n_distinct_primary_regression_records"] == 1252
    a4 = e10["arm10a_observational_ipd_sensitivity"]["A4_quality_and_dose_sensitivity"]
    for tok in [
        "$N=1{,}401$ records; $n=1{,}252$ in primary analyses",
        "$|r|<0.20$",
        "$p_{\\text{TOST, Holm}}=.048$",
        "$0.171$--$0.215$ outcome SDs",
        "$\\le 7.0\\times 10^{-7}$",
        f"${a4['pips_n_passing_twostep_qc']}/{a4['pips_n_total']}$ passing $\\ge 135/149$ valid transitions",
        f"${a4['pips_n_passing_stay_rate_only']}/{a4['pips_n_total']}$ on stay-rate bounds alone",
    ]:
        require_in("latex/sections/11-moderators.tex", tok, "exp07_10a_sec11")


def check_docs_and_privacy(
    read_rel: Callable[[str], str],
    require_in: Callable[[str, str, str], None],
    e09: dict,
    e10: dict,
    e11: dict,
    errors: list[str],
) -> int:
    dep_cca = e09["cca_primary_study_overlap"]["depression_cbt_3source_cluster"]["cca_pct"]
    anx_cca = e09["cca_primary_study_overlap"]["anxiety_transdiagnostic_6source_cluster"]["cca_pct"]
    rig = e10["arm10b_metapsy_open_rct_sensitivity"]["response_rates_8disorders"]["cbt_all_8disorders_ig"]
    for tok in [
        "35/48",
        f"{dep_cca:.2f}%",
        f"{anx_cca:.2f}%",
        f"{rig['pooled_rate']*100:.1f}%",
        f"k = {rig['k_studies']}",
        "09_oa_amstar2_robis_r1_r10_and_cca_overlap_start_29Dec2026",
        "10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026",
        "11_cpr_50page_pruning_and_split_blueprint_start_29Dec2026",
    ]:
        require_in("README.md", tok, "readme_sync")

    require_in(
        "review/venue.md",
        f"`{e11['current_manuscript']['total_prose_words_stripped']:,}` stripped words",
        "venue_words_sync",
    )
    require_in(
        "review/venue.md",
        f"`{e11['option_a_single_paper_cpr_50page_trim']['retained_primary_anchor_keys_count']}` retained",
        "venue_anchors_sync",
    )
    require_in("review/claim_evidence_map.md", "# Claim-by-claim evidence map (Draft 4.7)", "claim_map_header")

    # AGENTS.md Hard Rule 4: ensure unconfirmed prospective collaborator names do not appear in review docs
    # (checked via SHA-256 bigram hashes so literal names never appear in this script either)
    blocked_bigram_sha24 = {"f586890e49b1fe8487b543d1", "d9408806cac2c0d5308b61af"}
    extra_checks = 0
    for rel in (
        "review/HONEST_VENUE_READINESS_ASSESSMENT_12-28-2026.md",
        "review/HONEST_VENUE_READINESS_ASSESSMENT_12-29-2026.md",
        "review/LIGHT_QA_DRAFT45_2026-12-29.md",
        "README.md",
    ):
        words = re.findall(r"[A-Za-z]+", read_rel(rel).lower())
        bigrams = {f"{words[i]} {words[i + 1]}" for i in range(len(words) - 1)}
        extra_checks += 1
        for bg in bigrams:
            if hashlib.sha256(bg.encode()).hexdigest()[:24] in blocked_bigram_sha24:
                errors.append(f"[hard_rule_4_privacy] Unconfirmed collaborator name found in {rel}")
    return extra_checks


def verify_all(override_texts: dict[str, str] | None = None) -> dict[str, int]:
    override_texts = override_texts or {}

    def read_rel(rel: str) -> str:
        return override_texts[rel] if rel in override_texts else (REPO / rel).read_text()

    e07 = load_json("experiments/07_open_ipd_ef_adhd_moderation_test_start_28Dec2026/results/ipd_moderation_summary.json")
    e08 = load_json("experiments/08_prisma_prior_protocol_and_amstar2_robis_audit_start_28Dec2026/results/amstar2_robis_summary.json")
    e09 = load_json("experiments/09_oa_amstar2_robis_r1_r10_and_cca_overlap_start_29Dec2026/results/expanded_amstar2_robis_cca_summary.json")
    e10 = load_json("experiments/10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026/results/public_sensitivity_summary.json")
    e11 = load_json("experiments/11_cpr_50page_pruning_and_split_blueprint_start_29Dec2026/results/pruning_split_metrics.json")

    e12 = load_json("experiments/12_review_coverage_and_cpr_build_start_30Dec2026/coverage.json")
    checks = 0
    errors: list[str] = []

    def require_in(rel: str, needle: str, label: str) -> None:
        nonlocal checks
        checks += 1
        if needle not in read_rel(rel):
            errors.append(f"[{label}] Missing exact token {needle!r} in {rel}")

    checks += check_tex_and_bib(read_rel, e11, errors)
    check_manuscript_sections(require_in, e07, e09, e10)
    reasons = len(e12['by_reason'])
    coverage = e12['coverage']
    overall = e12['overall']
    for token in (
        f"{overall['joint']['lower']}/{overall['primary']} primary syntheses",
        f"{len(coverage['joint']['observed'])}/{reasons} reasons",
        f"{len(coverage['joint_explicit']['observed'])}/{reasons} under explicit credit",
        f"Best case {len(coverage['joint']['possible'])}/{reasons}",
    ):
        require_in("README.md", token, "coverage")
    for path in ("latex/sections/11-moderators.tex", "latex/cpr/review.tex"):
        require_in(path, "44 older adults", "pilot_size")
        require_in(path, "predicted neither", "pilot_outcomes")
    paired = 'experiments/15_duplicate_source_appraisal_start_31Dec2026'
    source = 'experiments/16_adhd_source_discrepancy_start_31Dec2026'
    repeat = load_json(f"{paired}/summary.json")
    n, pairs = repeat['matches'], repeat['comparisons']
    original = len(repeat['overall']['original'])
    survived = len(repeat['overall']['survived'])
    for path in ['README.md', f'{paired}/results.md', 'review/claim_evidence_map.md']:
        require_in(path, f'{n}/{pairs}', 'matched_fields')
    for path in ['latex/sections/paired-appraisal.tex', 'latex/brief.tex',
                 'review/mega_tech_report/results/15_duplicate_source_appraisal.tex']:
        require_in(path, f'{n} of {pairs}', 'paired_typeset')
    require_in('README.md', f'{survived}/{original} original reviews', 'surviving_reviews')
    require_in('README.md', f"covering {len(repeat['coverage']['joint'])}/{reasons} explanations",
               'surviving_reasons')
    require_in('README.md', f"Accepting either reader covers {len(repeat['coverage']['either'])}/10",
               'either_reader')
    require_in(f'{paired}/results.md',
               f"could reach {len(repeat['ceiling'])}/{reasons}", 'coverage_ceiling')
    for path in ['latex/sections/02-method.tex', 'latex/cpr/review.tex']:
        require_in(path, r'\input{sections/paired-appraisal}', 'repeat_included')
    require_in('latex/sections/paired-appraisal.tex',
               f"{repeat['agreement']['overall']['matches']} of {len(repeat['overall']['paired'])} overall",
               'overall_agreement')
    require_in('latex/sections/10-adhd-cbt.tex', r'$0.42$, 95\% CI $[0.01,0.83]$', 'adhd_figure')
    require_in('latex/sections/10-adhd-cbt.tex', r'$0.98$ with an interval of $[0.001,0.83]$', 'adhd_text')
    require_in('latex/cpr/review.tex', r'0.42 (95\% CI 0.01 to 0.83)', 'adhd_short')
    require_in(f'{source}/results.md', '0.98 | 0.001 to 0.83', 'adhd_conflict')
    rows = re.findall(r'^\| (\d+) \| \[([^]]+)\]\(experiments/([^/]+)/\)', read_rel('README.md'), re.M)
    checks += 1
    if (len(rows) != 16 or len({name for _, name, _ in rows}) != 16 or
            any(int(rank) != i or name != folder or not (REPO/'experiments'/name).is_dir()
                for i, (rank, name, folder) in enumerate(rows, 1))):
        errors.append('README ranks, names or paths')
    checks += check_docs_and_privacy(read_rel, require_in, e09, e10, e11, errors)

    if errors:
        raise AssertionError("verify_numbers.py FAILED:\n  " + "\n  ".join(errors))
    return {"checked_assertions": checks, "errors": 0, "exp08_frozen_ft": e08["full_text_total"]}


def run_negative_mutation_self_test() -> int:
    mutations = [
        ("latex/brief.tex", "the 119 at low risk", "the 394 at low risk"),
        ("experiments/15_duplicate_source_appraisal_start_31Dec2026/results.md",
         "could reach 7/10", "could reach 8/10"),
        ("latex/sections/paired-appraisal.tex", "493 of 555", "494 of 555"),
        ("latex/sections/10-adhd-cbt.tex", "$[0.001,0.83]$", "$[0.01,0.83]$"),
        ("README.md", "3/6 original reviews", "4/6 original reviews"),
        ("latex/sections/02-method.tex", "Thirty-five of the 48 reviews (72.9\\%)", "Thirty-six of the 48 reviews (75.0\\%)"),
        ("latex/sections/07-evidence.tex", "$p_{\\text{Holm}}=.0044$", "$p_{\\text{Holm}}=.0440$"),
        ("latex/sections/11-moderators.tex", "$705/781$ passing", "$758/781$ passing"),
        ("latex/sections/12-nonresponse.tex", "$40.0\\%$ (95\\% HKSJ CI $[36.9\\%, 43.2\\%]$", "$59.9\\%$ (95\\% HKSJ CI $[36.9\\%, 43.2\\%]$"),
        ("latex/sections/07-evidence.tex", "$k=3$ low-risk non-waitlist", "$k=4$ low-risk non-waitlist"),
        ("latex/cpr/review.tex", "[-0.46,1.03]", "[-0.08,0.61]"),
        ("latex/cpr/review.tex", "[-0.003,0.35]", "[0.003,0.35]"),
        ("latex/sections/07-evidence.tex", "[-0.61,1.79]", "[0.61,1.79]"),
        ("latex/cpr/review.tex", "predicted neither", "predicted both"),
        ("README.md", "Best case 9/10", "Best case 10/10"),
        ("latex/main.tex", "Draft 4.7", "Draft 4.4"),
    ]
    caught = 0
    for rel, orig, bad in mutations:
        txt = (REPO / rel).read_text()
        assert orig in txt, f"Self-test target missing in {rel}: {orig}"
        try:
            verify_all({rel: txt.replace(orig, bad, 1)})
        except AssertionError:
            caught += 1
        else:
            raise RuntimeError(f"Self-test FAILED to catch mutation in {rel}: {orig} -> {bad}")
    return caught


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true", help="Run negative-mutation trap checks")
    args = ap.parse_args()
    res = verify_all()
    caught = run_negative_mutation_self_test() if args.self_test else 0
    res["negative_mutations_caught"] = caught
    print("verify_numbers.py PASS:", json.dumps(res))


if __name__ == "__main__":
    main()
