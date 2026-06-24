# METHODS_NOTES.md — simulation provenance (S3)

Build + physics provenance for the Geant4 MCS transport engine (`sim/`). This is
the referee-facing record of *exactly* what produced `data/runs/`.

## Toolchain

| Item | Value |
|---|---|
| Geant4 | **11.3.2** (conda-forge `geant4 11.3.2 py312h92db8bb_5`, env `g4highland`) |
| EM data | EMLOW 8.6.1, PARTICLEXS 4.1, NDL 4.7.1 (+ full G4 dataset set) |
| ROOT | 6.38.04 (output ntuples + uproot 5.7.2 readback) |
| Compiler | clang 18.1.8 (`arm64-apple-darwin20.0.0-clang++`, conda-forge) |
| C++ std / build | C++17, `-O3 -DNDEBUG` (Release) |
| CMake | 4.3.0 |
| Platform | macOS arm64 (Darwin 25.3.0), 8 cores |
| Run manager | MT (`G4RunManagerFactory` Default), 6 worker threads, ROOT ntuple merging |

## Physics list (LOCKED — `sim/src/PhysicsList.cc`)

`PhysicsList : public FTFP_BERT` with two modifications:

1. `ReplacePhysics(new G4EmStandardPhysics_option4)` — swaps FTFP_BERT's default
   EM (option0) for **option 4**, the high-accuracy EM constructor. For
   protons/hadrons option 4 configures the **WentzelVI multiple-scattering model
   + `G4eCoulombScatteringModel` single Coulomb scattering** split — the
   tail-trustworthy MSC configuration this study is locked to
   (ROADMAP_SOURCE §2.4). This is the standard, referee-defensible way to obtain
   "FTFP_BERT + EmStandard_opt4 + WentzelVI + single scattering": the WentzelVI +
   single-scattering split is *intrinsic* to option 4 for these particles, not a
   hand-patched override.
2. `RegisterPhysics(new G4StepLimiterPhysics)` — makes the in-target
   `G4UserLimits` max step actually limit the step (without it, `maxStep` is
   silently ignored — a classic MCS-corrupting trap).

Hadronic physics: unchanged FTFP_BERT.

### Locked numeric parameters (macro-tunable, defaults = headline check)

| Parameter | Value | Where |
|---|---|---|
| Production range cut | **0.05 mm** | `/run/setCut` (default also set in `PhysicsList::SetDefaultCutValue`) |
| Max step in target | **0.1 mm** | `/mcs/det/maxStep`, enforced via `G4UserLimits` + StepLimiterPhysics |
| Beam | proton, pencil, +z | `/gun/particle`, `/gun/energy`; pencil (zero divergence) |
| Energies | 200, 500, 1000 MeV kinetic | campaign |

## Target & geometry

- World: `G4_Galactic` (vacuum) — the only scattering is in the target, so the
  measured kink angle is pure target MCS (clean Highland comparison). The
  **empty-frame baseline** is the same setup with the target set to
  `G4_Galactic` (`/mcs/det/material G4_Galactic`): in vacuum the
  instrumental/empty-frame contribution is identically zero, so κ₄_empty = 0 and
  the κ₄-subtraction baseline is trivially clean.
- Target: homogeneous **PLA**, defined in Geant4 as C₃H₄O₂, ρ = 1.24 g/cm³.
  **X₀ is read from `G4Material::GetRadlen()`** (= 315.42 mm = 31.54 cm; the
  literature ~32 cm is a sanity check only) and that value is propagated to the
  Highland formula via the per-run metadata sidecar — no literature X₀ is used.
- Slab thicknesses: 3, 8, 16 mm (t/X₀ ≈ 0.0095, 0.025, 0.051). 16 mm is the
  headline Highland check; all three feed the κ_M(t) linearity fit. 4 mm is the
  equal-areal-density solid control for the 40 % lattice.

## Scoring & output

- SteppingAction records the **primary's** momentum direction at target entry and
  at target exit (boundary crossings, parentID == 0). EventAction forms the two
  projected kink angles θ_x = atan2(d_x,d_z) − atan2(e_x,e_z) and θ_y (analogous),
  filled into a ROOT ntuple `kinks{thetax,thetay}` (rad).
- RunAction (master) writes a JSON metadata sidecar `<file>.root.meta.json`:
  material, thickness, density, **X₀ (from GetRadlen)**, t/X₀, maxStep, cut,
  n_events. The analysis layer joins it with the per-run beam energy.

## Reproduce

```sh
conda activate g4highland
cd sim && cmake -S . -B build -DCMAKE_BUILD_TYPE=Release && cmake --build build -j6
bash sim/run_campaign.sh                 # data/runs/{solid_E*_t*,empty_E*}.root
python analysis/validate_highland.py     # -> VALIDATION.md
```

---

# S4 — geometry generation, ray-tracer, E1, E0 (provenance)

## Topologies (`geom/topologies.py`)
Five topologies as periodic/voxel material fields, L=10 mm, beam +z:
**rectilinear** = cubic strut lattice (struts along x,y,z cell edges; 3-D, has
z-structure — the printable rectilinear lattice; the 2-D extruded grid is the
analytic N_eff=1 limit, theory B9); **gyroid / schwarz-P / diamond** TPMS
(solid = {implicit > level}); **voronoi** = stochastic closed-cell foam
(Voronoi-face walls, the near-Markov case). Infill f∈{0.20,0.30,0.40,0.50},
campaign cell 2.5 mm.

## STL generation (`geom/generate.py`) + guards
- f is the **periodic unit-cell** fraction (a lattice property; tuned/reported on
  the periodic cell, not the clipped single-cell mesh). All 20 campaign parts hit
  target f to **<1%** (max +0.36%); **GUARD 3** matched-f spread across topologies
  **<0.15%** per infill (clean topology test).
- **GUARD 1 (ASCII):** own ASCII-STL writer; every file re-opened and asserted
  `solid` header / no NUL / has `facet`. Marching-cubes facets are oriented
  **outward** (positive signed volume) — skimage winds inward, which gave G4
  negative-volume inside-out solids and stuck tracks until flipped.
- **GUARD 2 (facets):** campaign parts are a **single transverse unit cell × full
  L** (1×1×4 cells) — a 4×4×4 block is ~1.1M facets; single-cell is 62–105k.
  S6 uses these with **reflective transverse boundaries** + beam sampling across
  the cell (task-sanctioned; identical p(t)). **Voronoi exception:** the
  closed-cell foam is facet-prohibitive (3×3 block = 0.73–0.84M facets; loads in
  G4 but ~324 s/part) → **DECISION: voronoi uses a voxelized G4 representation in
  S6** (its ray stats already come from the voxel field, not the STL). The four
  analytic topologies (62–105k facets) load in <1 s and ship as tessellated solids.
- **CADMesh round-trip:** all 5 topologies load; G4 `GetCubicVolume` matches
  trimesh exactly (e.g. gyroid 25.12, voronoi 225.17 mm³); 100 primaries, 0 nav
  errors after the winding fix.

## Ray-tracer (`geom/raytrace.py`) + convergence
- Per transverse ray: t=∫χ dz; cumulants of p(t); unbiased along-z autocovariance
  C(u) (÷(Nz−k), not ÷Nz — the biased form imposes a Bartlett window that biased
  l_int low by ~l_int/L); l_int=(1/C0)∫C du; Var(t); N_eff_exact, N_eff_asymp.
- **Ray-density convergence (gyroid f0.4):** chosen **nxy=72 (5184 rays/cell),
  dz=cell/32** → Var(t)/N_eff stable to **<2%**, l_int to **<3%** (dz-limited)
  across nxy∈{48..128}, dz∈{cell/16..cell/64}.

## E1 + cross-checks (`geom/e1.py` → `data/geom_stats/summary.csv`, 120 rows)
- **GATE 4 estimator validation (`geom/validate_estimator.py`):** a synthetic
  telegraph field of known λ_c run through the estimator reproduces theory.py B10
  Var(t) and l_int=λ_c to **worst residual 1.70%** (tol 5%) → PASS. STOP cleared.
- theory.py cross-checks: **B7** shape-law identity γ2=3Var/⟨t⟩²=3(1−f)/(fN_eff)
  to **4e-16**; **B9** extruded (z-constant) → **N_eff=1.000**; **B8** asymptotic.
- **Key finding — periodic vs stochastic N_eff(cell):** for *deterministic
  periodic* lattices l_int and N_eff are **cell-independent** (identical cells stay
  correlated over L) and topology-fixed (gyroid N_eff≈3.86, rect≈2.08,
  schwarzp≈2.18); the L/(2·l_int) "independent-cell" scaling is a **stochastic**
  property — voronoi N_eff∝1/cell (26.7→7.5 over cell 0.5→3.3). Diamond is the
  extreme D3-suppression case (oscillating C → N_eff 40→∞ as Var(t)→0). **Use
  N_eff_exact (robust) for the campaign; N_eff_asymp only where many-cell holds.**
- **D2 (foam Markov-ness):** voronoi closed-cell solid-chord distribution vs
  exponential: KS=0.31, p≈0 (n≈3.1×10⁴) → **not strongly Markov** (closed-cell
  walls ≠ Poisson chords). Logged observation, not a gate. (The clean Markov
  validation uses the true telegraph field above.)

## E0 matched pair (`geom/e0_pair.py` → `data/geom_stats/e0_pair.csv`)
- **GUARD 4 FLAG:** rect↔gyroid **cannot** be matched in l_int — periodic l_int is
  cell-independent and topology-fixed, and the ranges are **disjoint** (rect≈4.32,
  gyroid≈2.32 mm; z-columns vs interpenetrating) for *all* (f,cell). Shipped the
  feasible pair: **matched f (0.40) and cell size**, topology varied (l_int/N_eff
  differ = the clean topology contrast). csv reports both topologies' f, l_int,
  N_eff per cell with `l_int_match_ok=False`. *If an equal-N_eff contrast is
  wanted, S5 should pair a stochastic foam (tunable N_eff) vs a periodic lattice.*
- Sweep cells 0.01–3 mm; single **cubic** unit-cell STLs cached to
  `geom/stl/e0_pair/` (S5 tiles by reflection in all 3 axes — a full-L sub-mm part
  is GB-scale). Momenta {100,200,500,1000} MeV. **Expected break (S5):** lateral
  scattering ~20–70 µm → straight-chord prediction breaks at cell ~**0.02–0.1 mm
  (sub-printable)**; lower momentum pushes it to larger cells; no break at
  printable scale (>~0.3 mm) even at 100 MeV ⇒ the design-rule result.

---

# S6 — Δκ₄ deconvolution: the all-order floor subtraction (provenance)

## The estimand and why a low-order floor expansion is biased (a priori)

The geometry-induced signal is Δκ₄ = κ₄(struct) − ⟨κ_M⟩, where, by the law of total
cumulants for the projected-angle scale mixture (THEORY_CHECK B3),

  κ₄(struct) = ⟨κ_M(t)⟩ + 3a²Var(t),   ⟨·⟩ = average over the per-proton path length t.

The intrinsic floor κ_M(t) (the solid-slab κ₄ at traversed material t) is **nonlinear**
in t — it is linear to leading order but carries a measured ≈ −18% second-order
curvature (κ_M″ < 0; VALIDATION.md §2, the "D4" term) plus higher-order terms. The
correct floor to subtract is therefore the **average of κ_M over the actual path-length
distribution**, ⟨κ_M(t)⟩, not the floor at the mean thickness κ_M(⟨t⟩).

Expanding ⟨κ_M(t)⟩ about ⟨t⟩ = f·L:

  ⟨κ_M(t)⟩ = κ_M(f L) + ½κ_M″·Var(t) + ⅙κ_M‴·μ₃(t) + …

The **2nd-order (solid@f·L + D4)** subtraction keeps only the first two terms — it
matches the solid control at the *nominal* mean thickness and applies the Var(t)-
proportional D4 amplitude factor. It drops μ₃(t) = skew·Var(t)^{3/2} and higher. This
is exact only for a **symmetric, narrow** path-length distribution.

That is an a-priori problem for any **small signal on a large, curved floor with a
skewed path length**: the dropped term enters the *deconvolved* signal as

  bias(k_eff) ∝ κ_M‴·μ₃(t) / (3a²Var(t)) ∝ κ_M‴ · skew(t) / Var(t)^{1/2} … / signal,

so the **fractional** bias scales with the path skewness and **inversely with the
signal size** (the signal ∝ Var(t)). Configurations that are simultaneously small-
signal (high N_eff) and skewed are biased **high** by the truncation. This is a
statement about estimator construction, independent of which geometry happens to be
small-signal-and-skewed.

## The locked deconvolution (all-order)

Subtract the floor averaged over the **measured** per-primary path length t_pla (the
`tpla` ntuple column, scored per proton): Δκ₄ = κ₄(struct, W) − ⟨κ_M(t_pla)⟩, with
κ_M(t) interpolated from the matched solid controls at t = {2,3,4,5,8,16} mm and
κ_M(0)=0 (empty frame). This is exact in the path-length distribution to all orders
(within the floor interpolation) and carries **no free parameter**: the floor is the
measured solid κ₄, the average is over the measured t_pla. It supersedes the 2nd-order
(solid@f·L + D4) expansion uniformly at every energy.

## Audit that licenses it (S6 Stage-2A; `analysis/e2_methods_lock.py`)

The fix was validated to be **physically keyed, not tuned**, on the existing 500 MeV
data (no new sims): recomputing the scale-mixture closure k_eff = Δκ₄/(3a_eff²Var(t_pla))
under BOTH subtractions, the all-order subtraction (i) moves **every** materially-biased
config **toward** the theory value k_eff = 1 (all four rectilinear infills and the
high-N_eff voronoi included), (ii) **does not over-subtract** (no config's all-order
k_eff exceeds 1 beyond 2σ), and (iii) the correction Δ = k_eff(2nd) − k_eff(all-order)
correlates with the predicted key variable **skew(t_pla)/Var(t_pla)** at ρ = 0.78, vs
ρ = 0.17 for skewness alone (`figs/fig_floor_correction.pdf`). The rectilinear strut
lattice receives the largest *periodic* correction because it has the broadest, most-
skewed t_pla (bimodal hit/miss chords, skew ≈ 1.95) — exactly as the bias formula
predicts; the smooth TPMS receive near-zero correction. The before/after both-
subtractions table, under the locked physical-form floor κ_M=b·t+c·t² (k_eff: voronoi
2.05 → 0.96; rect 0.89 → 0.92; schwarzp 0.98 → 0.98; gyroid 0.96 → 0.94), is the citable
methods result: **extracting a small excess kurtosis from a dominant Gaussian floor with
a skewed path-length distribution requires all-order floor subtraction; a low-order
expansion biases low-signal stochastic geometries high.**

The floor κ_M(t) itself is the **constrained physical form** b·t + c·t² (leading MCS
accumulation + measured D4 curvature), fit to the t={2,3,4,5,8,16} mm controls to <1%
(S6 Stage-2 Phase-0b), replacing the earlier free piecewise-linear interpolation — which
left a floor-MODEL systematic on the small-signal voronoi (k_eff shifting beyond its
bootstrap CI between the two floor models at 500 MeV). The physical form removes that
ambiguity and is the locked deconvolution floor for all energies.

## Reproduce (S4)
```sh
conda activate g4highland
python geom/validate_estimator.py        # GATE 4 estimator check
python geom/generate.py                  # geom/stl/*.stl + manifest.csv
python geom/e1.py                        # data/geom_stats/summary.csv + npz
python geom/e0_pair.py                   # data/geom_stats/e0_pair.csv + e0 STLs
python figs/src/fig_neff_collapse.py     # figs/fig_neff_collapse.pdf
```
(STL meshes are gitignored — regenerable.)
