# HANDOFF — resume-here state (2026-07-10)

> **Historical snapshot.** This file records the 2026-07-10 work state and is not a
> current build guide. See the root `README.md`, `figs/README.md`, and
> `docs/USER_INPUT_NEEDED.md` for the completed manuscript state.

Compaction-safe snapshot of the master-work-order execution. Authoritative live docs:
`STATUS.md` (phase log), `ANALYSIS_PLAN.md` (frozen procedures), `DEVIATIONS.md`,
`docs/REPRODUCTION.md`, `docs/LIT_DELTA.md`, `paper/claims_ledger.csv`. Plan file:
`~/.claude/plans/master-work-order-splendid-mochi.md`.

## Where we are
Executing the master work order autonomously (cadence = "autonomous to hard STOPs":
Phase-0-end signed off; remaining hard STOPs = M3 >200 CPU-h, and pre-submission).
**Immediate task: build the paper PDF + figures with TinyTeX** (just located), then continue
M2 Geant4 confirmation → M4 → M5 → N-tasks → assembly → QA.

## Environment (critical)
- Geant4 app: `source /opt/miniconda3/etc/profile.d/conda.sh && conda activate g4highland`;
  build `cmake --build sim/build -j8` (EXPAT hint already in cache). Binary `sim/build/mcs_sim`.
- **TeX: RESOLVED.** `export PATH="$HOME/Library/TinyTeX/bin/universal-darwin:$PATH"` then
  `make -C paper pdf`. Did `tlmgr update --self` + `tlmgr install elsarticle` (others already
  present). **Paper builds: 33 pp, 0 undefined refs, 0 overfull.** Figures render via
  pgf/pdflatex with TinyTeX on PATH (F6 `figs/fig_impact.pdf` rendered + included). Existing
  fig scripts need their input JSONs (some regenerable, e.g. `e2_results_combined.json`).
- Analysis env = g4highland (numpy/scipy/uproot/matplotlib; +pytest). emcee/numpyro NOT yet
  installed (needed for N3).
- M4 Pro, 8 perf cores; ~0.30 core-h per 1e6 protons (telescope voxel).
- **git: I never run it** — hand commands to the user. Phase-0/1/4/M1 commit command in STATUS.md.

## COMPLETE
- **Phase 0** (signed off): reproduction 5 PASS/1 qual/1 deferred (`docs/REPRODUCTION.md`);
  seeding+git_commit in run metas; provenance layer stood up.
- **Phase 1** (framing): DECISION_LOG Entry 3 (honest-positive; medical dropped; channel
  re-opened as costed corollary). Reframed title/abstract/intro; new `sections/impact.tex`
  (`sec:impact`) + `sections/channel.tex` (`sec:channel`, dilution law + tier table
  `tab:tiers`); cumulant-additivity para in `04_simulation.tex`.
- **Phase 4** (lit): 6 refs verified + added to `references.bib` (yu2024mst, yu2025momentum,
  strong2024, agostinelli2003, torquato2002, barndorffnielsen1982) + wired; `docs/LIT_DELTA.md`
  novelty rescan → **gap holds, no precedent, no STOP**. 2509.12800 kurtosis distinction verified.
- **N1**: `docs/CT_REQUEST.md` filed (no open dataset found).
- **M1** (complete + integrated): telescope sim (gated, campaign byte-unchanged) + tracking
  analysis (`analysis/tracking/`) + 18-config campaign (`data/runs_m1/`, run via
  `sim/run_m1.py`) + `results/M1/` (T3, F6 data, M1_results.json). Numbers in `impact.tex` +
  abstract + ledger. **Result:** width held (σ-ratio 0.996–1.001); tail>3σ 1.68/1.33× (rect/gyr
  @200), 1.60/1.29× @1000; track-loss 2.35/2.10× @200; IP-tail 3.54/2.02× @200; Si target-out
  subtraction removes telescope κ4. Moderate/honest (C2 posture).
- **M2/M4 sim** (built + validated): `C_amorph` ρ=1.7 (X0=251 mm); `/mcs/det/tilt` +
  `G4RotationMatrix` + SteppingAction scoring-plane fix (planes at ±(0.5·depth/cosθ+2mm) for
  θ>0; tilt=0 byte-unchanged). Validated on slab (tpla=depth/cosθ; σ-ratio 1.083@30°).
- **M2 N_eff(θ)**: `analysis/m2_tilt.py` → `results/M2/neff_theta.json`. f invariant; normal
  incidence worst-case; rect 2.08→4.41, gyroid 4.34→231→66 (anisotropy story). No C1.

## NOT done yet (in priority order)
1. **TeX build** (immediate) — `make -C paper pdf`; install missing packages; render figures
   (existing 8 + F6). Fix any undefined refs (F4/F8 placeholders exist as commented includes).
2. **M2** Geant4 tilt campaign → Δκ4(θ) on the collapse line + F4 rocking-curve figure.
   (Sim ready; needs a tilt-scan campaign + an e2-style analysis that reads tilted runs and
   uses N_eff(θ) from neff_theta.json. The all-order floor handles tilted tpla automatically.)
3. **M4** carbon campaign (C_amorph gyroid+voronoi f={0.05,0.30} + carbon solid controls);
   confirm κ2 vs solid-C + collapse with rescaled a; F3/T2 material-transfer paragraph.
4. **M3** 1000 MeV full campaign + cells {0.5,1,5}mm → **HARD STOP (c) >200 CPU-h** (never-run
   1000 MeV). Refit pooled exponent; update F3/T2.
5. **M5** stochastic re-scope (analysis: promote Var(t_act)/Var(t_str) primary; voronoi
   QUALITATIVE band; tier foam claims).
6. **N3** Bayesian N_eff (+emcee/numpyro dep) → F8; **N2** wandering correction; **N4** beam
   systematics.
7. **Phase 5** assembly: fill partial sections (03/06/08 have [USER INPUT NEEDED] holes:
   sharpest use case, printer metrology, target facility, outlook sentence); primacy sentence
   GATED on `vu2021angular`; Tables T1–T4; cover letters (JINST + NIM A fallback).
8. **Phase 6** QA R1–R7 mapped; ledger green; package → HARD STOP (d).

## Key decisions / gotchas (so they aren't re-litigated)
- Framing = honest-positive but tier-bounded; C2 governs the M1 impact strength.
- Reproduction: raw std/kurtosis of MCS are single-scatter-tail-dominated — ALWAYS use
  core_sigma / windowed / acceptance-window estimators (bit us on width_ratio, pull_kurt=277).
- M1 analysis perf: bootstrap on capped subsample + rescaled SE; outlier rejection vectorised
  by keep-pattern (validated identical to per-track loop).
- Tilt exposed a scoring bug (fixed): tilted target z-span = depth/cosθ > ±halfDepth.
- `G4RotationMatrix` is a CLHEP typedef, not a class — `#include`, don't forward-declare.
- Use `--out-tag` on `e2_analysis.py` to avoid clobbering committed `e2_results*`.
- Restore committed `data/runs/*.meta.json` via `git show HEAD:… > …` if a repro run overwrote them.
