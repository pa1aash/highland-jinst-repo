# MCS in porous / additively-manufactured low-mass structures

A **Geant4 study + closed-form criterion** for when a porous or 3D-printed
low-mass detector structure can be treated as ordinary homogeneous Highland
material — and when its internal geometry makes the multiple-Coulomb-scattering
(MCS) kink-angle distribution measurably non-Gaussian.

This repo is **dual-natured**: it is both a *simulation/analysis codebase* and
the *manuscript* it produces. The whole study is built from scratch across a
13-session series; there is no pre-existing code or data. See `ROADMAP.md` for
the checkbox-tracked plan, `ROADMAP_SOURCE.md` for the full reasoning, and
`STATE.md` for live session state and the numbers as they land.

Provenance note: after Phase 0 some transient figure-input JSONs were
reconstructed from the committed results tables; the mapping is recorded in
`DEVIATIONS.md` (D7), and the 200+500 MeV headline campaign was subsequently
re-run fresh with deterministic seeds (`sim/run_p7_repro.py`) so every figure
input regenerates from tracked artifacts.

## The claim (four falsifiable sub-claims)

1. **Width invariance** — RMS kink angle matches Highland for the mean areal
   density, independent of topology (we quantify the residual).
2. **Scale-mixture shape law + N_eff** — the geometry-induced excess fourth
   cumulant follows a Gaussian scale mixture, governed by
   `N_eff = L / (2·ℓ_int)` (the chord-autocorrelation correlation length).
3. **The break** — full Geant4 transport departs from the line-integral
   prediction below a cell size set by lateral scattering; we locate that
   boundary and give the validity criterion as a formula.
4. **Affordability (honest)** — the track count to *measure* the shape at fixed
   areal density vs the ~10⁸-track width-imaging scale.

Target venue: **JINST** (primary), with NIM A as a maintained fallback. The
primary manuscript uses the vendored official `jinstpub` style; the fallback
uses `elsarticle`. arXiv (physics.ins-det) is planned before journal submission.

## Layout

| Dir | What |
|---|---|
| `sim/` | Geant4 application (gun → target slab → scoring planes; kink angles out). |
| `geom/` | Five topology generators (STL/GDML) + the ray-tracer for `p(t)`, `S2`, `ℓ_int`, `N_eff`. |
| `data/` | `runs/` (Geant4 output), `geom_stats/` (ray-tracer output), `analysis/` (cumulants, MLE, affordability). |
| `analysis/` | `lib/` — shared cumulant-deconvolution / mixture-MLE / GoF utilities. |
| `figs/` | Eleven active publication figures, their vector/TikZ or Python sources, and review previews. |
| `paper/` | Primary JINST wrapper `main.tex`, shared sections, references, official style, fallback wrapper, and build files. |

## From-scratch build order

The series builds bottom-up, then writes:

1. **S1** — Geant4 app (`sim/`): single track through a slab.
2. **S2** — geometry generators + ray-tracer (`geom/`) → **E1** geometry stats.
3. **S3** — theory: cumulant deconvolution + `N_eff` derivation; Highland
   validation residual.
4. **S4** — **E0** find the break (matched-pair cell-size/momentum sweep). This
   decides the paper's spine.
5. **S5** — full 5×4×3 campaign + baselines → `data/runs/`.
6. **S6** — **E2** re-analysis (Δκ₄ + CIs, collapse); set the **HEADLINE BRANCH**.
7. **S7** — **E3** affordability.
8. **S8** — **E4** print-realism.
9. **S9** — **E5** MSC-model systematic (one point + scans).
10. **S10** — publication figures and visual review.
11. **S11** — paper draft §1–§8.
12. **S12** — finalize, polish, arXiv prep, submit.

## Build the paper

```bash
cd paper
make figures              # regenerate the eleven active publication figures
make pdf                  # → paper/main.pdf (latexmk + jinstpub)
make nima                 # optional NIM A fallback
```

Requires the TeX and Python package stacks documented in `paper/TEXDEPS.md` and
`environment.yml`. The repository vendors the JINST style, bibliography style,
tracked analysis products, and publication PDFs; no network access is needed for
a release rebuild once those dependencies are installed.

## Licensing

- **Code** — MIT (`LICENSE`).
- **Data** — CC-BY-4.0 (`LICENSE-data`); applies to `data/` and released datasets.
