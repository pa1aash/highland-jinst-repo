# ROADMAP — MCS in porous / additively-manufactured low-mass structures

**Paper:** *Multiple Coulomb scattering in porous and additively-manufactured low-mass
structures: a Geant4 study and a closed-form criterion for the validity of the
homogeneous (Highland) approximation.*

**Framing (locked, S0):** a **design-rule paper** for an instrumentation venue, **no beam
required**. We deliver a *validated, quantitative boundary* in (infill fraction *f*, cell
size, topology, beam momentum) separating the regime where a porous / 3D-printed low-mass
structure behaves as homogeneous Highland material from the regime where its internal
geometry makes the MCS kink-angle distribution measurably non-Gaussian. The boundary is
*predicted* in closed form by an effective-cell count **N_eff** from the geometry's chord
autocorrelation and *tested* against full Geant4 transport. The empirical content is
**where the closed form breaks** (lateral diffusion smears the line-integral picture as
cells shrink).

This file is the **distilled, checkbox-tracked** plan. The full reasoning lives in
`ROADMAP_SOURCE.md` (kept in-tree; do not delete). When the two disagree, `ROADMAP_SOURCE.md`
is the authority on *intent*; this file is the authority on *task state*.

Sessions do not share memory. Leave state in this file + `STATE.md`. Check boxes as work
completes; cite the session that did it.

---

## The four falsifiable sub-claims

Each is independently falsifiable; the paper survives the loss of any one (see
`ROADMAP_SOURCE.md` §1, §12).

- [ ] **SC1 — Width invariance.** RMS kink angle of a lattice/foam target matches the
  Highland prediction for its *mean* areal density, independent of topology, to within a
  few percent. *We quantify the residual.* (Owner: S3 Highland validation (Geant4 σ_meas vs
  Highland on the solid slab) + S6 re-analysis (E2). Residual number → STATE
  "Highland-validation residual" row, filled S3.)
- [ ] **SC2 — Scale-mixture shape law + N_eff.** The geometry-induced excess fourth
  cumulant follows the Gaussian scale-mixture form; its magnitude is governed by
  **N_eff = L / (2 ℓ_int)** (ℓ_int = directional integral correlation length of the
  material indicator field along the beam). Reduces to N_eff→1 for an extruded cell
  (recovers (3+κ_M)/f − 3); predicts gyroid/TPMS suppression from its two-point function;
  reduces to the Markov benchmark for exponential chords. Theory predicts Δκ₄ ∝ N_eff^(−1).
  (Owner: S2 derivation, S4 geometry stats (E1), S6 collapse plot (E2).)
- [x] **SC3 — The break.** *(S5-rebuilt E0 + S5-verify/audit/reframe.)* Located + Geant4-confirmed:
  cell_break(p) ≈ 5–7·y_rms(p) ∝ 1/(βcp) (rect 559/260/111/62 µm, gyroid 376/183/76/44 µm
  @100/200/500/1000 MeV; 10%). **DIRECTION (corrected, audit 53b3106): homogeneous valid for cells
  FINER than cell_break, FAILS for COARSER; Δκ₄ grows with cell.** Above the break Δκ₄_G4≈Δκ₄_LI
  0.97–0.99 (line-integral = the failing-regime predictor, = SC2). Foam/print structure fails for
  p > p\*(d) (momentum-gated). HEADLINE. (S6 extends coverage.)
- [ ] **SC4 — Affordability (honest).** From the analytic mixture likelihood, the track
  count needed to *measure* the geometry-induced shape at fixed areal density, vs the
  ~10⁸-track width-imaging scale. Expected verdict: coarse-cell radiography plausible,
  voxelized tomography not. (Owner: S7 E3.)

---

## Experiments E0–E5

E0 is the kill-switch **and** the result-generator, run **first** (E0-first ordering,
adopted S1). It needs the Geant4 app (S3) and geometry generator (S4), so the earliest it
can run is **S5** — and it runs there, **before the full campaign (S6)**, so it prices out
the double-null risk cheaply and **sets the HEADLINE** that the campaign is then run to read
(`ROADMAP_SOURCE.md` §4/§12 E0-first intent honored).

- [x] **E0 — find the break (do first).** *(S5-rebuilt: transport-aware map + Geant4 confirmation; HEADLINE=criterion.)* *Inputs:* Geant4 app (S3), one matched pair tuned
  to equal *f* and equal ℓ_int (rectilinear vs gyroid) from the geometry generator (S4).
  *Action:* sweep cell size / momentum in full Geant4 until prediction and transport
  diverge. *Outputs:* `data/runs/E0_*`, break location or bound. *Decides the spine and sets
  the HEADLINE before the campaign.* **Owner: S5.**
- [x] **E1 — geometry statistics.** *Done S4:* ray-traced p(t), C(u), ℓ_int, N_eff for
  5 topologies × 4 infills × 6 cell sizes → `data/geom_stats/summary.csv` (120 rows) +
  `fig_neff_collapse.pdf`. Estimator validated vs theory (telegraph, 1.70%). Finding:
  periodic N_eff cell-independent, stochastic ∝1/cell; diamond extreme D3 suppression.
- [ ] **E2 — re-analysis.** *Inputs:* full 5×4×3 campaign runs (S6). *Action:*
  cumulant-deconvolved Δκ₄ with bootstrap CIs across the campaign; mixture-MLE *f* vs
  mass-measured *f* closure. *Outputs:* `data/analysis/E2_*`. **Owner: S6.**
- [ ] **E3 — affordability.** *Inputs:* analytic mixture likelihood (S2). *Action:* track
  count to detect geometry-induced shape at fixed areal density; compare to ~10⁸-track
  width-imaging scale. *Outputs:* `data/analysis/E3_*`. **Owner: S7.**
- [ ] **E4 — print-realism.** *Inputs:* sliced g-code for 1–2 geometries. *Action:*
  voxelize real print (layer ridges, seams, measured line widths); Δκ₄ shift vs ideal STL.
  *Outputs:* `data/runs/E4_*`. **Owner: S8.**
- [ ] **E5 — MSC systematic (only nontrivial compute).** *Inputs:* one geometry / energy /
  infill point. *Action:* one-setting single-scattering reference + step-limit / production-
  cut scan. **Do NOT grid it.** *Outputs:* `data/runs/E5_*`. **Owner: S9.**

---

## BUILD MANIFEST (from-scratch — there is no pre-existing code)

- [x] **Geant4 application** (`sim/`): single-particle gun through a target slab into a
  downstream scorer; configurable momentum; per-event projected kink angles written out.
  *(S3; Geant4 11.3.2, MT, ROOT output; GATE 3 PASS.)*
  - [x] `DetectorConstruction` — vacuum world, PLA target slab (G4Box; thickness/material/
    maxStep macro params; X₀ from `GetRadlen()`). *(S3)* **STL-lattice + voxel + reflective
    swap-in DONE S5.5** (`/mcs/det/geom slab|stl|voxel`, CADMesh + `G4PVParameterised`;
    geometry-consistent with the ray-tracer; proton campaign builds VOXELS — abutted
    rectilinear unit-cell tiling is navigation-fragile; see `data/analysis/geom_consistency.md`).
  - [x] `PhysicsList` — **FTFP_BERT + EmStandard_opt4 (⇒ WentzelVI + single scattering for
    protons) + StepLimiterPhysics**, cut 0.05 mm, maxStep 0.1 mm (macro params). *(S3)*
  - [x] `PrimaryGenerator` — proton pencil gun, kinetic energy from macro (200/500/1000 MeV);
    optional Gaussian divergence. *(S3)*
  - [x] Scoring — per-primary projected kink angle from entry/exit momentum directions;
    ROOT ntuple + JSON metadata sidecar (X₀, t/X₀, cut, maxStep, N). *(S3)*
  - [x] `CMakeLists.txt` + run macros (`vis.mac`, batch `run.mac`) + `run_campaign.sh`. *(S3)*
- [x] **Geometry generator** (`geom/`): five topologies → **ASCII** STL (CADMesh
  built-in reader is ASCII-only — see `CADMESH_CHECK.md`) + parametric placement.
  *(done S4: `geom/{topologies,generate}.py`; 20 parts f<1%, watertight, GUARD1–4.)*
  - [ ] Topologies: **(1) solid control, (2) extruded rectilinear lattice, (3) cubic/strut
    lattice, (4) gyroid (TPMS), (5) a second TPMS or stochastic foam** — final five fixed
    in S4; *equal-areal-density solid slab* (~4 mm solid PLA) is a required baseline.
  - [ ] Infill variants (target ~4 fractions incl. 40%) and cell-size sweep hooks for E0.
  - [ ] **(a) E0 matched pair — S4 must EMIT it (cached for S5):** the rectilinear↔gyroid
    pair (default) tuned to **equal f AND equal ℓ_int**, generated across the **E0 cell-size
    sweep range** so S5 can run the break sweep without regenerating geometry. Verify equal
    f (mass) and equal ℓ_int (ray-tracer) before caching.
  - [ ] **(b) Matched-(f, cell-size) condition:** the gyroid/2nd-TPMS generators must target
    the **same effective f as the strut lattice at matched cell size**, so the **D3 TPMS
    suppression** prediction is a *clean topology test* (ℓ_int/N_eff difference at equal f),
    **not an f-confound**. Record achieved f per geometry for closure.
- [x] **Ray-tracer** (`geom/raytrace.py`): beam-direction rays → p(t), C(u), ℓ_int,
  Var(t), N_eff_exact (primary) + N_eff_asymp. *(done S4; estimator validated vs
  telegraph theory to 1.70%; nxy=72,dz=cell/32 converged.)*
- [ ] **Campaign driver**: 5 topologies × 4 infills × 3 energies + baselines (solid,
  equal-mass solid slab, empty frame/air, one single-scattering point). Emits
  `data/runs/<tag>/`.
- [ ] **Analysis library** (`analysis/lib/`): shared cumulant estimators (κ₄ with
  convolution/deconvolution algebra — subtract telescope ⊕ air at the κ₄ level),
  bootstrap CIs, quantile shape statistic, two-component Gaussian-mixture MLE (weight → f),
  Anderson–Darling GoF, Highland/Lynch–Dahl width references.

---

## FIGURE MANIFEST (`figs/src/`)

- [ ] **F1 — Core distribution.** Kink-angle distribution (Gaussian core + tail); mixture
  model vs single Gaussian overlay. (SC1/SC2)
- [ ] **F2 — Width invariance.** σ_meas / σ_Highland across topologies with systematics
  band. (SC1)
- [ ] **F3 — Scale-mixture shape law.** Deconvolved Δκ₄ vs scale-mixture prediction (slope,
  χ²). (SC2)
- [ ] **F4 — N_eff collapse (money figure).** Δκ₄·something vs N_eff, all five topologies
  on one curve; fitted exponent (theory −1). (SC2)
- [ ] **F5 — The break figure.** Prediction vs full Geant4 vs cell size / momentum; the
  homogeneous-approximation validity boundary. (SC3)
- [ ] **F6 — Affordability.** Track count to measure shape at fixed areal density vs the
  ~10⁸-track width-imaging anchor. (SC4)
- [ ] **F7 — Print-realism.** Δκ₄: ideal STL vs voxelized g-code. (E4)
- [ ] **F8 — Physics-list comparison.** WentzelVI / single-scattering / (Urbán) tail spread
  = simulation systematic. (E5)

(`ROADMAP_SOURCE.md`: "your existing Figs. 4–7 survive almost intact; add the N_eff
collapse plot and the physics-list comparison." Here F1–F3 are the core distribution/width
figures; F4 + F8 are the explicitly-added ones; F5–F7 are the break/affordability/print
results.)

---

## Estimation & baselines (locked decisions)

- **Headline statistic:** deconvolved fourth **cumulant** + two-component mixture **MLE**
  — NOT raw sample kurtosis. Report a triad: (a) bootstrap-CI'd κ₄, (b) robust quantile
  shape statistic, (c) mixture MLE (weight estimates *f* → closure test). (`SOURCE` §3, §13)
- **Baselines:** Highland single-Gaussian + Lynch–Dahl 98%-central (width); Frühwirth–Liendl
  interaction-induced mixture fitted to the *solid* control (proves the effect is geometric,
  not intrinsic); pure single-scattering Geant4 (one point, transport ground truth);
  equal-areal-density solid slab (degeneracy-breaking); DESY/MBI width-channel track-cost
  numbers as external anchors for E3.
- **ML:** out of the core. One-sentence future-work outlook only (`SOURCE` §10).

---

## Venue / template decision (locked, S0)

- **Primary:** **JINST** (best no-beam odds; tolerant of methods/simulation/feasibility).
- **Secondary:** NIM A (foreground the instrumentation criterion). Fallback: EPJ Plus.
  Milestone: BTTB / IEEE NSS-MIC record regardless. **Post to arXiv (physics.ins-det)
  before any journal submission.**
- **Manuscript template:** `elsarticle` (`\documentclass[preprint,12pt]{elsarticle}`) —
  NIM A native and JINST-portable. Repo named **highland-jinst-repo** (the GitHub origin).
- **License:** MIT for code; CC-BY-4.0 for data.

---

## HEADLINE BRANCH — *PRE-REGISTERED S5 (both framings fixed before the break determination)*

> **Pre-registration (S5, committed BEFORE recording any decision).** Both framings below are
> written out in full — exact abstract sentence, §5 emphasis, figure ordering — so the chosen
> spine cannot be retrofitted to the result. The two are mutually exclusive; E0 (the break vs
> the print limit) selects one. Branch C is the orthogonal Geant4-benchmark kill-pivot.
>
> ### Framing 1 — "the criterion" (break reaches printable scale at some momentum)
> - **Abstract sentence (verbatim):** *"We show that the homogeneous-density (Highland)
>   approximation for additively-manufactured low-mass structures has a quantified validity
>   boundary cell_break(p): below an internal cell size set by the lateral-scattering scale,
>   full Geant4 transport departs measurably from the line-integral prediction, and we give
>   that boundary in closed form."*
> - **§5 emphasis:** lead with the residual-vs-cell-size curves; the break location
>   cell_break(p) and its functional form vs the lateral-scattering scale y_rms(p) is the
>   result; the design-rule margin is secondary.
> - **Figure ordering:** F5 (the break) promoted to the lead results figure; F4 (N_eff
>   collapse) supports it as the above-break null; F2/F3 (width/shape) are validation.
>
> ### Framing 2 — "the design rule" (break is sub-printable at every momentum)
> - **Abstract sentence (verbatim):** *"We show that the homogeneous-density (Highland)
>   approximation is valid for every additively-manufacturable low-mass structure down to the
>   print limit: across 100–1000 MeV the geometry-induced excess kurtosis follows the N_eff
>   scale-mixture shape law with no feasible breakdown, the line-integral picture failing only
>   at cell sizes [N]× below the smallest printable feature."*
> - **§5 emphasis:** lead with the N_eff shape-law collapse (the law holds everywhere
>   feasible); present the break as a sub-printable bound (safe-averaging margin: print-limit
>   cell vs break cell at each momentum); the criterion is the *floor*, not the headline.
> - **Figure ordering:** F4 (N_eff collapse, money figure) is the lead; F5 (the break) shown
>   as a bound with the printability threshold marked, demonstrating the break sits below it.
>
> ### Branch C — "Geant4 benchmark" (kill-pivot, orthogonal)
> - If single-scattering vs WentzelVI disagree on Δκ₄ by ≫10% (E5/S9), pivot emphasis to
>   transport validation. Not selectable from E0; tracked in the kill-criteria watch.
>
> **DECISION (S5): provisionally DESIGN-RULE (Framing 2), on the ANALYTIC prediction — NOT yet
> empirically locked.** The lateral-scattering break scale y_rms(p)=(L/√3)·θ₀(p) is
> sub-printable at every momentum incl. 100 MeV (40 µm at 100 MeV = 0.08× the 0.5 mm FDM
> limit; 4.8 µm at 1000 MeV), so the nearest possible break is ≥12× below the FDM print limit.
> **DECISION LOCKED (S5-reframe, 2026-06-21): BOUNDARY-PRIMARY, FOAM-FAILURE ABOVE p\*(d),
> MOMENTUM-GATED** (corrected direction per audit `DIRECTION_AUDIT.md` / commit 53b3106; full history
> in `DECISION_LOG.md` Entry 2). The validity boundary cell_break(p) is **Geant4-CONFIRMED** (Phase-1
> brackets it at 100 MeV: break ratio matches transport ≤1.3%, onset at rect ≈559 / gyroid ≈376 µm,
> step-stable). cell_break(p): **rect 559/260/111/62 µm, gyroid 376/183/76/44 µm at 100/200/500/1000
> MeV**; ≈5–7·y_rms ∝ 1/(βcp). **DIRECTION (corrected): homogeneous is valid for cells FINER than
> cell_break (wandering averages the structure) and FAILS for cells COARSER (proton resolves chords →
> N_eff kurtosis); Δκ₄ GROWS with cell.** Operational consequence (primary): foam/print-scale
> structure (~100–500 µm) is on the FAILING side for p **above** p\*(d) — 500 µm from ~111 MeV, 250 µm
> from ~209 MeV, 100 µm from ~567 MeV (rect, 10%). **Momentum-gated, not universal** (finest foams at
> ~100–200 MeV stay averaged); robust to the 5–20% threshold (onset shifts, stays feasible). SC2 is
> the predictor for the failing regime (Δκ₄_G4≈Δκ₄_LI 0.97–0.99 above the break). **FDM-printability
> stays DROPPED** (threshold-fragile; §7 caveat only) — anti-fishing guard NOT reopened. This
> *supersedes* the S5-verify design-rule-as-sole-lead (based on the now-corrected mis-specified
> condition iii) and the S5-rebuilt criterion lock; the break LOCATION + geometry/N_eff/SC2 are
> unchanged, only the directional interpretation is corrected. (`DECISION_LOG.md`,
> `data/analysis/{DIRECTION_AUDIT.md,confirm_100mev.json,transport_vs_g4.md,break_sensitivity.md,foam_overlap.md}`,
> `figs/fig_break_boundary.pdf`.)

---

## Session plan (13 sessions, S0–S12; adapt as needed)

| S | Focus | Key outputs |
|---|---|---|
| **S0** | Roadmap + scaffold + license | ROADMAP.md, STATE.md, tree, LICENSE, compiling paper stub *(done)* |
| **S1** | Literature: verified references.bib + gap check | `paper/references.bib` (33 refs), `LIT_NOTES.md` *(done)* |
| S2 | Theory hardening: cumulant deconvolution + N_eff derivation; Highland validation | `paper/sections/theory.tex` (Results 1/2/3), `THEORY_CHECK.md` (per-eqn PASS), `analysis/lib/theory.py`+tests *(done; GATE 2 PASS)*. Highland-validation residual deferred to S3 (needs Geant4 σ_meas). |
| S3 | Geant4 core (the app) | `sim/` builds + runs; **GATE 3 PASS** — Highland width −3.1/−3.7% (16 mm), κ₄ floor linear (R²≈0.99, ~−18% D4 carry); `VALIDATION.md`, `METHODS_NOTES.md` *(done)* |
| S4 | Geometry generators (5 topologies, **ASCII STL**) + ray-tracer → **E1** | *(done; GATE 4 PASS)* `geom/{topologies,generate,raytrace,e1,e0_pair}.py`, `data/geom_stats/{summary,e0_pair}.csv`, `fig_neff_collapse.pdf`. (a) E0 pair: f+cell matched, **ℓ_int NOT matchable (rect↔gyroid periodic+disjoint) → GUARD4 FLAG**, matched-(f,cell) pair shipped; (b) matched-f across topologies <0.15% (clean D3 test). **Finding: periodic N_eff cell-independent; voronoi (stochastic) ∝1/cell.** |
| S5 | **E0** find the break (matched-pair sweep) + **set HEADLINE BRANCH** | break location/bound; spine decided; headline locked |
| S6 | Full campaign 5×4×3 + baselines + **E2** re-analysis (reads S5 headline) | `data/runs/` populated; Δκ₄ + CIs; collapse. **Emphasis (corrected spine): Voronoi-foam is the headline-relevant geometry** (carbon-foam analog = the coarse, failing-regime structure spanning N_eff continuously); weight the foam-overlap / N_eff-collapse sampling toward it; periodic lattices anchor the cell-independence contrast. Build lattices as VOXELS (S5.5). |
| S7 | **E3** affordability | track-count result |
| S8 | **E4** print-realism | Δκ₄ shift figure data |
| S9 | **E5** MSC systematic (1 point + scans) | physics-list spread |
| S10 | Figures F1–F8 | `figs/` final |
| S11 | Paper draft §1–§8 | `paper/sections/*` filled |
| S12 | Finalize, polish, arXiv prep, submit | submission-ready PDF |

---

## Gate log

- [x] **GATE 0 (S0):** ROADMAP.md + STATE.md exist; BUILD MANIFEST + four sub-claims as
  checkboxes present; tree scaffolded with stubs; `cd paper && make pdf` compiles a
  near-empty 2-page elsarticle PDF; LICENSE (MIT code) + LICENSE-data (CC-BY-4.0) present;
  commit pushed to origin. **VERIFIED & PASSED (S0).** Note for S1+: `elsarticle` + `siunitx`
  were installed into the user TeX tree (`~/Library/texmf`); `make pdf` needs no env override.
- [x] **GATE 2 (S2):** `THEORY_CHECK.md` PASS for every equation (0 `\needswork` blockers,
  0 invented steps); `theory.tex` compiles in `make pdf` with all symbols defined;
  `analysis/lib/theory.py` passes limit-tests (extruded N_eff=1 → 3(1−f)/f; telegraph Var(t)
  + both limits; γ₂-vs-N_eff slope = −1) via `test_theory.py` (21/21). **VERIFIED & PASSED (S2).**
- [x] **GATE 4 (S4):** watertight ASCII STL/topology×infill (f<1%), all 5 load via CADMesh
  (G4 vol==trimesh, 0 nav err); `summary.csv` w/ N_eff_exact+asymp (120 rows); telegraph
  estimator-validation reproduces theory.py Var(t)+ℓ_int to **1.70%** (STOP cleared);
  `e0_pair.csv` matched-(f,cell), **ℓ_int unmatchable→GUARD4 FLAGGED** (not silently shipped);
  facet counts reported (voronoi >200k → voxelize in S6); `fig_neff_collapse.pdf` renders;
  ℓ_int converged. **VERIFIED & PASSED (S4).**
- [x] **GATE 3 (S3):** `mcs_sim` builds (locked physics confirmed) + emits per-track kink
  angles; `VALIDATION.md` width matches Highland within −3.1…−3.7% at the 16 mm headline for
  every energy (step-converged ⇒ physical offset, STOP cleared); solid-slab κ₄ = intrinsic
  floor (no geometric tail) linear in t to R²≈0.99; empty-frame + solid-control baselines
  exist. **VERIFIED & PASSED (S3).** Carry-forward: ~−18% κ_M″ (D4) curvature → carry
  ½κ_M″·Var(t) in the S6 subtraction (preserves N_eff⁻¹).
