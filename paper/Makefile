# Manuscript builds. `make pdf` (default) builds the primary JINST version
# (main.tex, jinstpub + JHEP.bst). `make nima` builds the elsarticle fallback
# (main_nima.tex). latexmk handles the pdflatex/bibtex re-run loop.

MAIN = main
NIMA = main_nima
PYTHON ?= python3
TEXBIN ?= $(HOME)/Library/TinyTeX/bin/universal-darwin
ifneq ($(wildcard $(TEXBIN)/latexmk),)
export PATH := $(TEXBIN):$(PATH)
endif
PDFLATEX ?= $(if $(wildcard $(TEXBIN)/pdflatex),$(TEXBIN)/pdflatex,pdflatex)
LATEXMK ?= $(if $(wildcard $(TEXBIN)/latexmk),$(TEXBIN)/latexmk,latexmk)
LATEXMKFLAGS = -pdf -interaction=nonstopmode -halt-on-error
FIGURES = ../figs/fig_mechanism.pdf ../figs/fig_geometry.pdf \
	../figs/fig_pt.pdf ../figs/fig_validation.pdf \
	../figs/fig_width_invariance.pdf ../figs/fig_scale_mixture.pdf \
	../figs/fig_neff_collapse_3energy.pdf \
	../figs/fig_boundary.pdf ../figs/fig_rocking.pdf \
	../figs/fig_impact.pdf ../figs/fig_affordability.pdf \
	../figs/fig_systematics.pdf

.PHONY: pdf nima figures clean cleanall watch

pdf: $(MAIN).pdf

$(MAIN).pdf: $(MAIN).tex sections/*.tex references.bib jinstpub.sty JHEP.bst $(FIGURES)
	$(LATEXMK) $(LATEXMKFLAGS) $(MAIN).tex

nima: $(NIMA).tex sections/*.tex references.bib $(FIGURES)
	$(LATEXMK) $(LATEXMKFLAGS) $(NIMA).tex

# Regenerate every publication figure.  Data plots use the shared Python style,
# geometry is an opaque vector isosurface rendering of the campaign voxels, and
# the scale-mixture mechanism is native TikZ/PGFPlots.  The old pipeline and
# Python mechanism sources are archival and are deliberately not built.
figures:
	cd ../figs/src && for t in rectilinear schwarzp gyroid diamond voronoi; do \
	  raw=../../data/geom_stats/voxel/$${t}_f40_c2.5_camp_vox.raw; \
	  if test ! -f $$raw; then \
	    echo "== regenerate $$t f=0.40 campaign voxels"; \
	    $(PYTHON) ../../geom/make_campaign_voxels.py $$t 0.40 || exit 1; \
	  fi; \
	done
	cd ../figs/src && for f in fig_geometry.py \
	  fig_pt.py fig_validation.py \
	  fig_width_invariance.py fig_scale_mixture.py \
	  fig_neff_collapse_3energy.py fig_boundary.py \
	  fig_rocking.py fig_impact.py fig_affordability.py \
	  fig_systematics.py; do echo "== $$f"; $(PYTHON) $$f || exit 1; done
	cd ../figs/src && echo "== fig_mechanism.tex" && \
	  $(PDFLATEX) -interaction=nonstopmode -halt-on-error \
	    -output-directory=../ fig_mechanism.tex >/dev/null && \
	  rm -f ../fig_mechanism.aux ../fig_mechanism.log
	cd ../figs/src && if command -v pdftoppm >/dev/null 2>&1; then \
	  mkdir -p ../preview; \
	  pdftoppm -png -r 300 -singlefile ../fig_mechanism.pdf \
	    ../preview/fig_mechanism; \
	fi

watch:
	$(LATEXMK) $(LATEXMKFLAGS) -pvc $(MAIN).tex

clean:
	$(LATEXMK) -c $(MAIN).tex
	-$(LATEXMK) -c $(NIMA).tex

cleanall:
	$(LATEXMK) -C $(MAIN).tex
	-$(LATEXMK) -C $(NIMA).tex
