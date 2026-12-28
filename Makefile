.PHONY: paper screen test clean

# Draft 4.4 feedback manuscript (latex/)
paper:
	cd latex && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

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

clean:
	cd latex && latexmk -C main.tex
	$(MAKE) -C evidence-screen clean
