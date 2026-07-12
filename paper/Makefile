# Manuscript builds. `make pdf` (default) builds the primary JINST version
# (main.tex, jinstpub + JHEP.bst). `make nima` builds the elsarticle fallback
# (main_nima.tex). latexmk handles the pdflatex/bibtex re-run loop.

MAIN = main
NIMA = main_nima
LATEXMK = latexmk
LATEXMKFLAGS = -pdf -interaction=nonstopmode -halt-on-error

.PHONY: pdf nima figures clean cleanall watch

pdf: $(MAIN).pdf

$(MAIN).pdf: $(MAIN).tex sections/*.tex references.bib jinstpub.sty JHEP.bst
	$(LATEXMK) $(LATEXMKFLAGS) $(MAIN).tex

nima: $(NIMA).tex sections/*.tex references.bib
	$(LATEXMK) $(LATEXMKFLAGS) $(NIMA).tex

# Regenerate every publication figure from its script (pgf/pdflatex backend).
figures:
	cd ../figs/src && for f in fig_geometry.py fig_pipeline.py fig_mechanism.py \
	  fig_pt.py fig_validation.py \
	  fig_width_invariance.py fig_neff_collapse_3energy.py fig_boundary.py \
	  fig_rocking.py fig_impact.py fig_affordability.py \
	  fig_systematics.py; do echo "== $$f"; python3 $$f || exit 1; done

watch:
	$(LATEXMK) $(LATEXMKFLAGS) -pvc $(MAIN).tex

clean:
	$(LATEXMK) -c $(MAIN).tex
	-$(LATEXMK) -c $(NIMA).tex

cleanall:
	$(LATEXMK) -C $(MAIN).tex
	-$(LATEXMK) -C $(NIMA).tex
