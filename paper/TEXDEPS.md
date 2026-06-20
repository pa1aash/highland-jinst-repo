# `paper/` LaTeX dependencies

Front-loaded in S1 so the full-manuscript compile (S9/S11) never blocks on a
missing package. **Every package below was verified to compile together** — not
just to resolve individually — via a probe document exercising each feature plus
the full `elsarticle-num` → bibtex citation loop. `main.tex` loads this exact set
in this exact order.

## Status: ALL INSTALLED & VERIFIED ✅ (S1)

| Package | Purpose | Resolves at | Notes |
|---|---|---|---|
| `elsarticle` (cls) | NIM A / JINST document class | `~/Library/texmf` (user) | installed S0 via `tlmgr --usermode`. Ships `elsarticle-num.bst`. |
| `siunitx` | units, `\num`, `\SI` | `~/Library/texmf` (user) | installed S0 via `tlmgr --usermode`. |
| `lmodern` | scalable Type-1 fonts | TeX Live base | **Required before `microtype`** — see gotcha below. |
| `amsmath`, `amssymb` | math, symbols (`\mathbb`, `\lesssim`) | TeX Live base | |
| `graphicx` | figure inclusion | TeX Live base | |
| `booktabs` | `\toprule`/`\midrule`/`\bottomrule` tables | TeX Live base | |
| `xcolor` | colors | TeX Live base | |
| `microtype` | micro-typography (font expansion) | TeX Live base | **needs a scalable font** — load after `lmodern`. |
| `subcaption` | sub-figures (`subfigure` env) | TeX Live base (in `caption`) | use this, not `subfig`. `subfig` also installed if preferred. |
| `lineno` | referee line numbers (`\linenumbers`) | TeX Live base | |
| `url` | `\url` | TeX Live base | |
| `hyperref` | cross-refs / links | TeX Live base | **load last.** |
| `elsarticle-num.bst` | numbered bib style | `~/Library/texmf` (user) | comes with `elsarticle`. Verified end-to-end with bibtex. |

`caption`, `natbib`, `url` are pulled transitively / used by the above and are
present. `subfig` is installed as an alternative to `subcaption`.

## Gotcha (the reason this file exists)

`microtype` + the **default Computer Modern bitmap fonts** triggers a *fatal*
pdfTeX error:

```
! pdfTeX error (font expansion): auto expansion is only possible with scalable fonts
==> Fatal error occurred, no output PDF file produced!
```

Fix: load `\usepackage{lmodern}` (scalable Type-1) **before** `microtype`.
`main.tex` already does this. Do not reorder.

## Reproducing the install on a fresh machine

TeX Live here is `2026basic`, which lacks `elsarticle` + `siunitx`. Install into
the user tree (no sudo):

```bash
export TEXMFHOME=$HOME/Library/texmf   # the default on this machine
tlmgr init-usertree                    # if not already initialised
tlmgr --usermode install elsarticle siunitx
```

Everything else is in the TeX Live base. After install, `cd paper && make pdf`
needs **no** environment override (default `TEXMFHOME` is `~/Library/texmf`).

## Verifying

```bash
cd paper && make pdf        # must exit 0 and produce main.pdf
# or check each package resolves:
for p in elsarticle.cls siunitx.sty lmodern.sty amsmath.sty amssymb.sty \
         graphicx.sty booktabs.sty xcolor.sty microtype.sty subcaption.sty \
         lineno.sty url.sty hyperref.sty elsarticle-num.bst; do
  printf '%-18s %s\n' "$p" "$(kpsewhich $p || echo MISSING)"
done
```
