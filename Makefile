.PHONY: paper cpr brief screen test check-paper clean

# Draft 4.7 feedback manuscript (latex/)
paper:
	cd latex && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

cpr:
	cd latex && latexmk -pdf -interaction=nonstopmode -halt-on-error cpr.tex

brief:
	cd latex && latexmk -pdf -interaction=nonstopmode -halt-on-error brief.tex

# Evidence-screen companion (evidence-screen/)
screen:
	$(MAKE) -C evidence-screen paper

test:
	$(MAKE) -C evidence-screen test
	python3 experiments/01_1st_principles_evolutionary_argument_against_cbt/scripts/test_verification_receipts.py
	python3 experiments/01_1st_principles_evolutionary_argument_against_cbt/scripts/check_revision.py
	python3 -m unittest experiments/06_quantitative_attenuation_and_failure_audit_start_27Dec2026/tests/test_benchmarks.py
	python3 -m unittest experiments/07_open_ipd_ef_adhd_moderation_test_start_28Dec2026/tests/test_ipd_moderation.py
	python3 -m unittest experiments/08_prisma_prior_protocol_and_amstar2_robis_audit_start_28Dec2026/tests/test_amstar2_robis.py
	python3 -m unittest experiments/09_oa_amstar2_robis_r1_r10_and_cca_overlap_start_29Dec2026/tests/test_exp09_amstar2_robis_cca.py
	python3 -m unittest experiments/10_public_rct_and_ipd_sensitivity_checks_start_29Dec2026/tests/test_public_sensitivity_checks.py
	python3 -m unittest experiments/11_cpr_50page_pruning_and_split_blueprint_start_29Dec2026/tests/test_blueprint.py
	python3 -m unittest experiments/12_review_coverage_and_cpr_build_start_30Dec2026/test_review.py
	python3 experiments/13_exclusion_list_trace_start_30Dec2026/check_receipts.py
	python3 experiments/14_supplement_credit_start_30Dec2026/check_files.py
	python3 experiments/15_duplicate_source_appraisal_start_31Dec2026/test_appraise.py
	python3 experiments/16_adhd_source_discrepancy_start_31Dec2026/check_source.py
	python3 experiments/17_human_appraisal_validator_start_31Dec2026/test_validate_appraisals.py
	python3 scripts/verify_numbers.py --self-test

check-paper: paper cpr brief
	python3 experiments/12_review_coverage_and_cpr_build_start_30Dec2026/check_build.py
	python3 experiments/15_duplicate_source_appraisal_start_31Dec2026/check_papers.py

clean:
	cd latex && latexmk -C main.tex cpr.tex brief.tex
	$(MAKE) -C evidence-screen clean
