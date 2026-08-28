# Publication figures

`figs/` contains the twelve figures included by the JINST manuscript.  Every
publication PDF is generated from a tracked source in `figs/src/`; the graph
scripts share `figstyle.py`, while the mechanism is native TikZ/PGFPlots.  Run

```bash
cd paper
make figures PYTHON=/path/to/the/g4highland/python
make pdf
```

The Python environment is recorded in [`environment.yml`](../environment.yml).
The figure build also writes 300 dpi review images to `figs/preview/`.

## Active figure set

| Order | File | Role and evidence | Primary source |
|---:|---|---|---|
| 1 | `fig_mechanism.pdf` | Straight-chord Gaussian scale-mixture mechanism; explanatory vector schematic | `src/fig_mechanism.tex` |
| 2 | `fig_geometry.pdf` | Five matched as-built topology cutaways; vector surfaces from the raw voxel fields | `src/fig_geometry.py`, `data/geom_stats/voxel/` |
| 3 | `fig_pt.pdf` | Literal straight-chord line-integral probabilities at a common designed mean | `data/analysis/pt_hist.json` |
| 4 | `fig_validation.pdf` | Solid-control Highland trend and Geant4/transport closure | `data/analysis/transport_vs_g4.json` plus committed solid-control values |
| 5 | `fig_width_invariance.pdf` | Result 1: realised-path width closure, topology-blind | `data/analysis/e2_results_combined.json`, `e2_results_m3_1000.json` |
| 6 | `fig_scale_mixture.pdf` | Result 2: observed Δκ₄ against the parameter-free scale-mixture prediction (`y=x`, not a fit) | same seeded E2 products |
| 7 | `fig_neff_collapse_3energy.pdf` | Three-energy parameter-free effective-cell-count collapse and residual closure | same seeded E2 products |
| 8 | `fig_boundary.pdf` | Practical cell-size evidence and explicitly extrapolated shape-recovery region | `homog_boundary.json`, `e0_break.json`, `e5_msc_systematic.json` |
| 9 | `fig_rocking.pdf` | Orientation prediction and Geant4 closure through the simulated tilt range | `results/M2/collapse_theta.json` |
| 10 | `fig_impact.pdf` | Kink-angle and track-fit consequences of using homogeneous process noise | `results/M1/f6_hist.json` |
| 11 | `fig_affordability.pdf` | Fourth-moment statistical cost and parameter-recovery precision | `e3_affordability.json`, `results/N3/posterior.json` |
| 12 | `fig_systematics.pdf` | MSC-model robustness of the collapse exponent (single panel; the magnitude budget is Table 4) | `e4_print_realism.json`, `e4_validate.json`, `e5_msc_systematic.json` |

The previous pipeline flowchart and Python mechanism prototype are archival sources
only.  They are intentionally absent from the manuscript and from `make figures`.

## Visual conventions

- the axes frame follows the HEP convention used by the LHC collaborations
  (mplhep's ATLAS/CMS sheets): a closed four-spine box, ticks inward on all four
  sides, minor ticks on;
- colour is the Petroff colour-vision-deficiency-safe sequence
  ([arXiv:2107.02270](https://arxiv.org/abs/2107.02270)), one fixed hue per topology;
- the body font is newtx/Times to match the JINST text, deliberately *not*
  mplhep's ROOT-inherited sans;
- topology is redundant in colour, marker shape, and line pattern;
- energy is encoded by marker fill;
- physics-list changes use edge/line style, never hue;
- all visible text is at least 8.5 pt at final JINST display size, and each figure
  is built at its display width so that point sizes are literal;
- the canvas carries axis labels, one legend, and a bare panel letter, and nothing
  else: no sentences, callout arrows, leader lines, or values the caption states;
- evidence, transport prediction, and extrapolation use distinct visual treatments;
- PDFs have opaque white backgrounds and are checked for raster soft masks.

Authoritative captions live in `paper/sections/*.tex`.  The design history is in
[`docs/FIGURE_CHANGELOG.md`](../docs/FIGURE_CHANGELOG.md).  The superseded `CAPTIONS.md`
was removed in the Phase-1 hygiene pass.
