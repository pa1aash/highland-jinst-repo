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
  few percent. *We quantify the residual.* (Owner: S2 theory + S6 re-analysis (E2). Residual
  number → STATE "Highland-validation residual" row, filled S2.)
- [ ] **SC2 — Scale-mixture shape law + N_eff.** The geometry-induced excess fourth
  cumulant follows the Gaussian scale-mixture form; its magnitude is governed by
  **N_eff = L / (2 ℓ_int)** (ℓ_int = directional integral correlation length of the
  material indicator field along the beam). Reduces to N_eff→1 for an extruded cell
  (recovers (3+κ_M)/f − 3); predicts gyroid/TPMS suppression from its two-point function;
  reduces to the Markov benchmark for exponential chords. Theory predicts Δκ₄ ∝ N_eff^(−1).
  (Owner: S2 derivation, S4 geometry stats (E1), S6 collapse plot (E2).)
- [ ] **SC3 — The break.** Full Geant4 transport obeys the line-integral prediction over a
  mapped region and **departs below a cell size set by the lateral-scattering scale**; we
  locate that boundary in (cell size, momentum) and give the validity criterion as a
  usable formula. (Owner: S5 campaign, S6 E0.)
- [ ] **SC4 — Affordability (honest).** From the analytic mixture likelihood, the track
  count needed to *measure* the geometry-induced shape at fixed areal density, vs the
  ~10⁸-track width-imaging scale. Expected verdict: coarse-cell radiography plausible,
  voxelized tomography not. (Owner: S7 E3.)

---

## Experiments E0–E5

E0 is the kill-switch **and** the result-generator. In the empty-repo build it cannot run
until the Geant4 app (S3) and geometry generator (S4) exist, so it lands at **S6**, run
**first within S6, before E2**, so the spine decision still gates interpretation.

> **⚠ SEQUENCING FLAG (S1 reconciliation).** `ROADMAP_SOURCE.md` §4/§12 wants E0 *before* the
> full campaign (it prices out the double-null risk cheaply). The actual empty-repo order
> places the campaign (S5) *before* E0 (S6), so some of that "cheap kill-switch" value is
> lost. Mitigation: E0 reuses the S5 campaign's cell-size / momentum points (the campaign
> must already sweep them) and adds only targeted matched-pair runs, and is analysed first in
> S6. **If a leaner option is wanted, run E0 at S5 ahead of the full campaign and shift the
> campaign+E2 into S6** — costs one extra session unless merged. Carried, not yet decided.

- [ ] **E0 — find the break.** *Inputs:* Geant4 app (S3), one matched pair tuned
  to equal *f* and equal ℓ_int (rectilinear vs gyroid) from the geometry generator (S4),
  S5 campaign cell-size/momentum points. *Action:* sweep cell size / momentum in full Geant4
  until prediction and transport diverge. *Outputs:* `data/runs/E0_*`, break location or
  bound. *Decides the spine (run before E2).* **Owner: S6.**
- [ ] **E1 — geometry statistics.** *Inputs:* 9 (5×topology, infill variants) geometries.
  *Action:* ray-trace p(t), two-point function S₂, ℓ_int for all. *Outputs:*
  `data/geom_stats/*`, the **N_eff collapse plot** input. **Owner: S4.**
- [ ] **E2 — re-analysis.** *Inputs:* full 5×4×3 campaign runs (S5). *Action:*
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

- [ ] **Geant4 application** (`sim/`): single-particle gun through a target slab into a
  downstream scorer; configurable momentum; per-event projected kink angles written out.
  - [ ] `DetectorConstruction` — world, target volume (loads topology geometry), upstream/
    downstream scoring planes, optional telescope/air to mimic measurement chain.
  - [ ] `PhysicsList` — **FTFP_BERT + EmStandard_opt4 + WentzelVI + single scattering**,
    tightened production cuts, small max step (the tail-trustworthy starting point;
    `ROADMAP_SOURCE.md` §2.4).
  - [ ] `PrimaryGenerator` — particle gun, momentum from macro (3 energies).
  - [ ] Scoring — projected kink angle (in/out direction), traversed line-integral t per
    event where available; ROOT or flat-file output.
  - [ ] `CMakeLists.txt` + run macros (`vis.mac`, batch `run.mac`).
- [ ] **Geometry generator** (`geom/`): five topologies → STL/GDML + parametric placement.
  - [ ] Topologies: **(1) solid control, (2) extruded rectilinear lattice, (3) cubic/strut
    lattice, (4) gyroid (TPMS), (5) a second TPMS or stochastic foam** — final five fixed
    in S4; *equal-areal-density solid slab* (~4 mm solid PLA) is a required baseline.
  - [ ] Infill variants (target ~4 fractions incl. 40%) and cell-size sweep hooks for E0.
- [ ] **Ray-tracer** (`geom/`): cast beam-direction rays through each geometry →
  p(t) histogram, two-point function S₂(z), directional integral correlation length ℓ_int,
  N_eff = L/(2 ℓ_int). CPU-days, not cluster-scale.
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

## HEADLINE BRANCH — *UNSET (fill in Session 6, after E0+E2)*

> Placeholder. E0 (S6) finds or bounds the break; E2 (S6) confirms with the full campaign.
> Then write the chosen spine here and set HEADLINE in `STATE.md`.
>
> - **Branch A — "the criterion" (break exists):** SC3 is the headline; the paper centers on
>   the homogeneous-approximation validity boundary in (cell size, momentum).
> - **Branch B — "the design rule" (no feasible break):** structure at these scales is
>   safely averageable; the headline is the *proof + bound* the foam/printed-support
>   community lacks.
> - **Branch C — "Geant4 benchmark" (kill-criterion tripped):** if single-scattering vs
>   WentzelVI disagree on Δκ₄ by ≫10%, pivot emphasis to transport validation.
>
> **DECISION (S6):** _______________________________________________

---

## Session plan (13 sessions, S0–S12; adapt as needed)

| S | Focus | Key outputs |
|---|---|---|
| **S0** | Roadmap + scaffold + license | ROADMAP.md, STATE.md, tree, LICENSE, compiling paper stub *(done)* |
| **S1** | Literature: verified references.bib + gap check | `paper/references.bib` (33 refs), `LIT_NOTES.md` *(done)* |
| S2 | Theory hardening: cumulant deconvolution + N_eff derivation; Highland validation | analytic mixture likelihood; **Highland-validation residual** → STATE |
| S3 | Geant4 core (the app) | `sim/` builds; runs a single track through a slab |
| S4 | Geometry generators (5 topologies) + ray-tracer → **E1** | `geom/`, `data/geom_stats/`, N_eff inputs |
| S5 | Full campaign 5×4×3 + baselines | `data/runs/` populated |
| S6 | **E0** find the break + **E2** re-analysis + **set HEADLINE BRANCH** | break location/bound; Δκ₄ + CIs; collapse; headline locked |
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
