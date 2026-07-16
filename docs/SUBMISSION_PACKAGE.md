# Submission package (assembled P3, 2026-07-16)

Everything an editor/author needs to submit to **JINST** (primary) or **NIM A** (fallback).
Both wrappers share `paper/sections/`. Nothing here is submitted automatically — the author sends it.

## Contents (all tracked in `docs/`)
| file | purpose | venue |
|--|--|--|
| `COVER_LETTER_JINST.md` | editor cover letter — honest, simulation-only framing, **no primacy claim**, 4 suggested referees drawn from cited literature | JINST |
| `HIGHLIGHTS_NIMA.txt` | 5 Elsevier Highlights, each ≤85 chars (validated) | NIM A |
| `REFEREE_CHECKLIST.md` | R1–R7 anticipated-objection map to manuscript locations | both |
| `ZENODO.md` | code/data deposit metadata (DOI minted separately by author) | both |

## arXiv source tarball (regenerable, gitignored)
`submission/arxiv_submission.tar.gz` is **not committed** (`.gitignore SUBMISSION/`) because it is
fully regenerable. Rebuild with:

```
bash tools/build_arxiv.sh
```

The script rewrites `\graphicspath` `../figs/` → `figs/`, ships the frozen `main.bbl` (so arXiv does
not re-run bibtex) and only the 11 referenced figures, then test-compiles the tree standalone.
Verified: **27 files, compiles standalone to 40 pp, 0 undefined refs.**

## Builds (from `paper/`)
- `make pdf` → JINST `main.pdf`, **40 pp**, 0 undefined refs/citations.
- `make nima` → NIM A `main_nima.pdf`, **54 pp**, 0 undefined refs/citations.
- Only cosmetic warnings remain (T1/qhv sans-heading font auto-substitution).

## Graphical abstract (NIM A) — recommendation, NOT fabricated
Elsevier asks for one summarizing image. **Use the existing `figs/fig_neff_collapse_3energy.pdf`**
(the parameter-free N_eff⁻¹ collapse — the paper's central Result 2; one panel that carries the
"shape is not protected, and here is the law" message). Alternative: `figs/fig_mechanism.pdf` (the
Gaussian-scale-mixture mechanism). Export to the Elsevier minimum (531×1328 px, or a square crop) at
submission time. **Do not create a new graphic** — these vetted figures already carry the result.

## Referee suggestions (cover letter) — all real, all cited
Drawn only from the manuscript's own bibliography, so each is a verifiably real, published researcher
in the exact subfield. The author must still confirm no conflict of interest and current contacts:
Stolzenberg / Frey / Schwenker (radiation-length imaging), Kiedrowski (binary-media transport),
Jansen / Schütze (scattering tomography), Koch / Moser (ATLAS ITk material via MCS).

## ⚠ AUTHOR ACTION REQUIRED BEFORE SUBMISSION (flagged, not filled — do not guess)
1. **D. Punjabi** — e-mail and ORCID absent (`paper/main.tex:48`). Needed for the author block and
   corresponding-author metadata.
2. **R. Mendiratta** — no ORCID (author block; `ZENODO.md`). Optional for the byline, requested for
   the Zenodo deposit.
3. **Acknowledgments** — drafted but commented out (`paper/main.tex:100–109`): fill computing
   facility, funding, colleagues, then uncomment `\acknowledgments`.
4. **Zenodo DOI / repository URL / arXiv id** — mint at deposit, then replace the `[DOI --- fill in]`
   / `[REPOSITORY URL / DOI --- fill in]` placeholders in `paper/sections/08_conclusions.tex` and
   `ZENODO.md`, and set `\arxivnumber{}` in `paper/main.tex:79` after arXiv posts.

## Figure-count note (P3 Stage 5)
11 figures / 40 pp is at the upper edge of JINST norms but within its (no-hard-cap) limits. If a
referee flags length, move `fig_systematics` + `fig_affordability` (both supporting, not
primary-result) to supplementary → 9 main figures. See `docs/FIGURE_CHANGELOG.md`.
