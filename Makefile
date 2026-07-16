# =====================================================================
# Root Makefile --- reproducibility entry points.
#
# TWO PATHS, deliberately separated:
#   * FAST / CACHED (no new compute, no Geant4): regenerate every figure, run
#     the unit tests, and re-audit the headline numbers, all from the committed
#     data/analysis outputs. Runs in minutes on any laptop.
#   * FULL SIMULATION (needs Geant4 11.3.2 + the built mcs_sim binary + many
#     core-hours): the Monte-Carlo campaign that produces the raw .root output.
#     Raw .root is gitignored/regenerable; the committed reduced outputs are
#     sufficient for the fast path above.
#
# Environment (both paths):  conda env create -f environment.yml && conda activate g4highland
# =====================================================================
PYTHON ?= python

.PHONY: all figures pdf test audit smoke clean campaign help

## --- FAST / CACHED PATH (no Geant4, no new simulation) ---------------

all: figures pdf          ## fast reproduction: every figure from committed data + the manuscript PDF

figures:                  ## regenerate all publication figures from committed data (deterministic geometry; NO Geant4)
	$(MAKE) -C paper figures

pdf:                      ## build the JINST manuscript (paper/main.pdf)
	$(MAKE) -C paper pdf

test:                     ## run the analytic unit tests (theory identities; no data needed)
	pytest -q analysis/lib/test_theory.py

audit:                    ## independently re-verify every headline number against committed data (claims ledger)
	$(PYTHON) tools/check_ledger.py

smoke:                    ## one-shot reproduction smoke test (ledger + collapse re-fit + tables + AB-MAX sanity)
	bash run_smoke.sh

## --- FULL SIMULATION PATH (Geant4 11.3.2 + compute box; ~310 core-hours) ---

campaign:                 ## FULL Monte-Carlo campaign (needs the built sim/build/mcs_sim + g4highland; produces raw .root)
	@echo "FULL SIMULATION PATH --- needs Geant4 11.3.2 and the built mcs_sim binary."
	@echo "  1. build the engine:   make -C sim            (CMake + Geant4)"
	@echo "  2. run the campaign:   bash sim/run_campaign.sh   (Highland/floor validation)"
	@echo "                         python sim/campaign.py     (resumable topology x fill x energy grid)"
	@echo "  3. high-stat reruns:   bash sim/escalate_500.sh ; bash sim/escalate_voronoi_3e7.sh"
	@echo "  Raw .root lands in data/runs/ (gitignored). Then re-run the analysis/ scripts to"
	@echo "  regenerate data/analysis/*.json, and 'make figures' + 'make audit' as above."
	@echo "  Total ~310 core-hours; use a compute-optimized instance, not a laptop."

clean:                    ## remove build artifacts (delegates to paper/)
	$(MAKE) -C paper clean

help:                     ## list targets
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}'
