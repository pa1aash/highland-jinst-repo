# REPO_MAP — build, entry points, data flow

Map of `highland-jinst-repo` for the paper-completion work order. This is the
"how to run it" companion to `README.md` (what it is) and `STATE.md` (where the
science stands). Written in Phase 0 (2026-07-10).

## Environment

- **Geant4 11.3.2**, conda env **`g4highland`** (`/opt/miniconda3/envs/g4highland`).
  Activate: `source /opt/miniconda3/etc/profile.d/conda.sh && conda activate g4highland`.
- Analysis/geometry Python stack: numpy, scipy, matplotlib, uproot, trimesh,
  scikit-image, pytest (all in `g4highland`). ROOT files are read via **uproot**
  (no PyROOT/C++ needed). See `environment.yml`.
- Build platform of record: macOS arm64 (Apple Silicon), 12 logical / 8 performance cores.

## Build the Geant4 app (`sim/`)

```bash
conda activate g4highland
cmake -S sim -B sim/build \
  -DEXPAT_INCLUDE_DIR="$CONDA_PREFIX/include" \
  -DEXPAT_LIBRARY="$CONDA_PREFIX/lib/libexpat.dylib"     # see note
cmake --build sim/build -j8
# -> sim/build/mcs_sim
```

**EXPAT note:** the env's `cmake` (4.x) mis-detects the EXPAT version from a stale
header elsewhere on the system (reports 2.2.5) even though the env ships expat
2.7.4. The explicit `-DEXPAT_*` hints point cmake at the env's headers/lib and
resolve it. No environment change is needed.

`mcs_sim` usage: `mcs_sim <macro> [nThreads]` (batch) or `mcs_sim` (interactive UI+vis).
Physics is **locked**: FTFP_BERT + `G4EmStandardPhysics_option4` (WentzelVI MSC +
single Coulomb scattering) + step limiter, cut 0.05 mm, in-target max step 0.1 mm.
Env-var overrides for the E5 systematic only: `MCS_EM_PHYSICS=option3`,
`MCS_MSC_THETALIMIT_DEG`, `MCS_MSC_MUHAD_RANGEFAC`.

## Geometry (`geom/`)

Five topologies (`topologies.py`): rectilinear strut, gyroid / Schwarz-P / diamond
(TPMS), voronoi foam. Generators emit watertight ASCII STL (`generate.py`) and binary
voxel indicator fields (`make_campaign_voxels.py` → `data/geom_stats/voxel/<...>.raw`
+ `.raw.meta`). Ray tracers: `raytrace.py` (chord autocovariance → `l_int`, `N_eff`),
`transport_raytrace.py` (MCS-wandering-path SDE; `A_OF_P` scattering-power table;
`solid_limit_covariance()` unit test). `e1.py` → `data/geom_stats/summary.csv`
(per-config f, Var(t), `N_eff_exact/asymp`).

## Simulation campaigns

- **Driver:** `sim/campaign.py` (resumable). Config matrix is hardcoded Python constants
  (`TOPOS`, `INFILLS`, `ENERGIES`, `CELL=2.5`, `DEPTH=10`). Builds the voxel field on
  demand, generates a macro, runs `mcs_sim`, writes `data/runs/<tag>.root` + a
  `.root.meta.json` sidecar. Resumable: skips a config whose `.root` already has ≥ the
  requested `n_events`.
  - **Reproducibility (added Phase 0):** each run emits `/random/setSeeds <seed> 0`
    (deterministic per-config seed via `seed_for(tag)`); the meta sidecar now records
    `seed` and `git_commit` (from `MCS_GIT_COMMIT`, set by the driver). Older runs are
    unseeded and carry neither field.
  - Usage: `python sim/campaign.py --nevt 1e6 --energies 500 [--only topo:infill:E]
    [--lattice-only|--baselines-only] [--threads 10] [--list]`.
- **Shell wrappers:** `run_campaign.sh` (S3 Highland slab validation),
  `campaign_200.sh`, `escalate_500.sh`, `escalate_voronoi_3e7.sh` (tiered per-topology
  stats). **Specialized runners:** `run_e5_msc.py` (alt-MSC systematic → `data/runs_e5/`),
  `run_foam_spotcheck.py` (0.2 mm foam γ2), `run_e4_validate.py` (print-artifact spot-check).
- **Per-config event tiers** used for the committed results: rect/schwarzp 3e6, gyroid 6e6,
  voronoi 3e7, diamond 1e6, solids/empty 1e7. Timing: solid ≈ 75 µs/event; res-32 voxel
  ≈ 190 s/1e6 (6 threads); res-48 rect ≈ 3.4×. One full single-energy campaign ≈ 90–270
  core-h (`data/analysis/CAMPAIGN_SIZING.md`).

## Analysis (`analysis/`)

- **Shared lib** (`analysis/lib/`): `kink_stats.py` (uproot load; `core_sigma`,
  `central_rms`; acceptance cumulants `cumulants_in_window`; `bootstrap_kappa4`;
  `highland_theta0`), `theory.py` (analytic `a`, `kappa2`, `Var(t)`, `N_eff`, `gamma2`,
  `Delta_kappa4`, `fit_exponent`; tested by `test_theory.py`, 21/21).
- **E2 spine** `e2_analysis.py`: per-config κ2/κ4/γ2, width ratio (Result 1), all-order
  floor deconvolution `Δκ4 = κ4(struct) − ⟨κ_M(tpla)⟩`, D4 amplitude renorm, N_eff from
  as-built geometry, and the collapse fit `collapse_fit()` (OLS primary + WLS + Birge-
  inflated MC CI). Locked window `W(E) = {100:79.85, 200:37.84, 500:16.22, 1000:8.95} mrad`.
  Writes `data/analysis/e2_results[<tag>].{json,md}` + `data/runs/CAMPAIGN_QC.md`.
  **Use `--out-tag` to avoid overwriting committed `e2_results*.md`.**
- **Other experiments:** `homog_boundary.py` (γ2 boundary map, c_homog/c_break;
  self-contained transport), `break_map.py` (`e0_break.json`, cell_break map; transport),
  `confirm_100mev.py` / `transport_vs_g4.py` (Geant4 c_break confirmation; need `data/runs`
  ROOT), `e2_methods_lock.py` (floor-subtraction audit), `e3_affordability.py`,
  `e4_print_realism.py`, `e5_msc_systematic.py`, `e5a_rawk4_check.py`.

## Data (`data/`)

- `runs/` — Geant4 output. **Only `.root.meta.json` sidecars are committed; `.root`
  event files are gitignored and regenerable** via `campaign.py`. So event-level
  reproduction re-runs Geant4.
- `geom_stats/` — `summary.csv` + top-level `.npz` chord caches (committed);
  `voxel/*.raw` fields gitignored (regenerable).
- `analysis/` — committed derived outputs (`.md`/`.json`/`.csv`) that record every
  headline number without needing a re-run.

## Manuscript (`paper/`)

`elsarticle`; `main.tex` + `sections/*.tex` (theory complete; results/discussion/
simulation near-complete; intro/targets/affordability/conclusions partial). Build:
`cd paper && make pdf`. Deps in `paper/TEXDEPS.md`. Figures: `figs/src/*.py` (one per
figure) + `figs/src/figstyle.py`.

## Provenance / tracking (repo root + `docs/`)

Narrative: `STATE.md` (session log + numbers), `DECISION_LOG.md` (framing history),
`ROADMAP.md` / `ROADMAP_SOURCE.md` (plan + intent), `THEORY_CHECK.md`, `VALIDATION.md`,
`METHODS_NOTES.md`, `LIT_NOTES.md`, `S7_SUMMARY.md`. Work-order structured layer (added
in Phase 0 onward): `docs/REPO_MAP.md`, `docs/REPRODUCTION.md`, `ANALYSIS_PLAN.md`,
`DEVIATIONS.md`, `STATUS.md`, `RUNLOG.csv`, `paper/claims_ledger.csv`,
`tools/check_ledger.py`, `configs/`, `results/`.

## Reproduction quickstart

```bash
conda activate g4highland
python -m pytest analysis/lib/test_theory.py -q          # 21/21
python geom/transport_raytrace.py                        # transport self-check
python sim/campaign.py --nevt 1e6 --energies 500 --only rectilinear:0.30:500
python analysis/e2_analysis.py --energies 500 --out-tag myrepro --nevt-min 500000
```
See `docs/REPRODUCTION.md` for the Phase-0 committed-vs-reproduced results.
