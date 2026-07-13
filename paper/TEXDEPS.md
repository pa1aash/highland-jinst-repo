# `paper/` build dependencies

The primary manuscript is the JINST build (`main.tex`); `main_nima.tex` is the
NIM A fallback.  The repository vendors the official `jinstpub.sty`, `JHEP.bst`,
and all publication PDFs.  Rebuilding the manuscript therefore needs no network
access once the packages below are installed.

## Commands

```bash
cd paper
make pdf                         # JINST manuscript
make nima                        # NIM A fallback
make figures                     # regenerate every publication figure
```

`PYTHON`, `PDFLATEX`, and `LATEXMK` may be overridden on the make command line,
for example `make figures PYTHON=/path/to/python`. On macOS the Makefile also
detects the standard TinyTeX installation under
`~/Library/TinyTeX/bin/universal-darwin`; elsewhere it falls back to the tools
on `PATH`.

## TeX requirements

| Component | Used for |
|---|---|
| `latexmk`, `pdftex`, `bibtex` | manuscript build and bibliography reruns |
| `newtx` | the JINST/NewTX text and mathematics used in manuscript and figures |
| `siunitx` | physical units in manuscript and geometry labels |
| `amsmath`, `booktabs`, `microtype`, `longtable` | manuscript equations, multi-page tables, and typography |
| `graphicx`, `xcolor`, `hyperref`, `natbib` | figures, colour, links, and citations (`jinstpub` loads several transitively) |
| `standalone`, `pgf`, `pgfplots` | native TikZ mechanism figure |
| `elsarticle` | NIM A fallback only |

For a minimal TeX Live/TinyTeX installation, the non-base packages can be added
with:

```bash
tlmgr install latexmk newtx siunitx booktabs microtype \
  standalone pgf pgfplots elsarticle
```

The geometry figure uses Matplotlib's direct PDF backend with TeX labels.  A
standard TeX installation supplies the `latex`/`dvips` support used by that
backend.  `pdftoppm` (Poppler) is optional: when present it creates review PNGs
and simultaneously checks the renderer commonly used by journal and arXiv
preview systems.

## Python requirements for figures

Use the tracked Conda environment:

```bash
conda env create -f ../environment.yml   # first use
conda activate g4highland
```

The non-graph geometry figure specifically requires NumPy, Matplotlib, and
scikit-image (`skimage.measure.marching_cubes`).  `make figures` regenerates the
five ignored campaign voxel blocks deterministically if they are absent.  The
remaining graph scripts additionally use SciPy and the tracked reduced analysis
products; the full package set is recorded in `environment.yml`.

## Verification

```bash
for p in newtxtext.sty newtxmath.sty siunitx.sty standalone.cls \
         tikz.sty pgfplots.sty elsarticle.cls; do
  printf '%-18s %s\n' "$p" "$(kpsewhich "$p" || echo MISSING)"
done

cd paper
make pdf
```

A release build should also inspect `main.log` for undefined references and
render `main.pdf` once with Poppler and once with Ghostscript.  This catches PDF
transparency or soft-mask problems that are invisible in a single viewer.
