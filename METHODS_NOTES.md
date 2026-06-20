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
