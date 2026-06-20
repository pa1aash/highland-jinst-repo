# Makefile for the manuscript. `make pdf` builds main.pdf via latexmk.
# Template: elsarticle. latexmk handles the pdflatex/bibtex re-run loop and
# skips bibtex while references.bib has no \cite targets.

MAIN = main
LATEXMK = latexmk
LATEXMKFLAGS = -pdf -interaction=nonstopmode -halt-on-error

.PHONY: pdf clean cleanall watch

pdf: $(MAIN).pdf

$(MAIN).pdf: $(MAIN).tex sections/*.tex references.bib
	$(LATEXMK) $(LATEXMKFLAGS) $(MAIN).tex

watch:
	$(LATEXMK) $(LATEXMKFLAGS) -pvc $(MAIN).tex

clean:
	$(LATEXMK) -c $(MAIN).tex

cleanall:
	$(LATEXMK) -C $(MAIN).tex
