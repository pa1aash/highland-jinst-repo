# ANALYSIS_PLAN — frozen procedures (pre-registration)

Ground Rule 2: the fit procedure, cuts, and acceptance for every **headline** result
are frozen here **before** the corresponding campaign runs. Changes go through
`DEVIATIONS.md` with rationale. This file is the authority on *how a number is
computed*; `STATE.md` records the values.

---

## 0. Locked global conventions (inherited from the gated S1–S7 build; do not drift)

- **Physics:** Geant4 11.3.2, FTFP_BERT + `G4EmStandardPhysics_option4` (WentzelVI MSC +
  single Coulomb scattering) + step limiter; production cut 0.05 mm; in-target max step
  0.1 mm. Systematic bracket only: `MCS_EM_PHYSICS=option3` (Urban).
- **Radiation length:** PLA X0 = **315.423 mm** from `G4Material::GetRadlen()` (not a
  literature value); recorded in every meta.
- **Acceptance window (κ4):** fixed **absolute** `W(E) = 5·σ_core(16 mm)` per energy =
  `{100: 79.85, 200: 37.84, 500: 16.22, 1000: 8.95} mrad`. Applied identically to the
  structured target and its areal-matched solid control. **Never recomputed per run**
  (a √t-scaling window breaks the κ4-subtraction tail cancellation).
- **Cumulants:** κ2 = μ2, κ4 = μ4 − 3μ2² within the window (plug-in moments;
  `analysis/lib/kink_stats.py::cumulants_in_window`). Width estimator = `core_sigma`
  (half the central 68.27% interval), tail-robust.
- **Floor deconvolution:** all-order subtraction `Δκ4 = κ4(struct) − ⟨κ_M(tpla)⟩`, with
  the intrinsic floor **constrained physical form** `κ_M(t) = b·t + c·t²` (through origin),
  least-squares to the solid controls t ∈ {2,3,4,5,8,16} mm (fit quality <1% required per
  energy). D4 amplitude renorm per energy `D4 = κ_M″/(6a²) = {100:−0.209, 200:−0.167,
  500:−0.192, 1000:−0.196}`; renormalizes amplitude only, leaves the N_eff⁻¹ exponent intact.
- **N_eff:** from the as-built geometry, `N_eff_exact = f(1−f)L²/Var(t)`, Var(t) ray-traced
  at the campaign cell (voronoi: from the SAME `.raw` field Geant4 ran).
- **Collapse fit:** `C = Δκ4/(3 a_eff² f(1−f) L²)` vs N_eff; theory C = N_eff⁻¹ (slope −1,
  intercept 0, parameter-free). Estimator = **OLS primary + WLS secondary**, both with
  Birge-inflated Monte-Carlo bootstrap CIs; per-energy and pooled. `a_eff` calibrated from
  the solid controls (κ2_solid = a_eff·t). Diamond = N_eff→∞ consistency corner, **excluded
  from the fit**. QC gate: a config is used only if Δκ4>0 and its bootstrap CI fraction < 30%.
- **Bootstrap (headline, going forward):** ≥ **2000** event-resamples, 68% intervals
  (Ground Rule 13). NOTE: the existing library defaults are lower (`bootstrap_kappa4`
  n_boot=400; `e2_analysis._k4_pt_se` n_boot=300); these are bumped to ≥2000 for any
  headline re-derivation. The **Phase-0 reduced-stat reproduction** used the existing
  defaults (it is a consistency check, not a headline re-derivation).

## 1. Phase 0 reproduction (frozen 2026-07-10, before running)

- **Configs:** rect/gyroid/schwarzp × f∈{0.20,0.30,0.40,0.50} @ 500 MeV @ 1e6;
  voronoi f=0.30 @ 500 @ 3e6; solids t∈{2,3,4,5} + empty @ 500 @ 1e6. (Reduced stats:
  ~3–10× below the committed tiers → **widened CIs expected**.)
- **Analysis:** `e2_analysis.py --energies 500 --out-tag repro500` (suffixed outputs; never
  overwrites committed `e2_results*`). Self-contained transport checks: `homog_boundary.py`
  (γ2@2.5mm), `break_map.py` (cell_break).
- **Pass criteria (consistency, not tight reproduction):**
  - Result 1 width ratio κ2_struct/κ2_solid@fL within **±8%** of 1.00 (committed max-dev 7.9%).
  - γ2@2.5mm within **±9%** of committed (rect 2.2, gyroid 1.2) — the documented transport
    tolerance.
  - Collapse: reduced-stat points fall on the C=1/N_eff line; slope **CI consistent with −1**
    (tight −0.983 [−1.052,−0.914] needs full stats + voronoi lever arm → deferred to a
    checkpointed full-stat increment).
  - X0 = 315.423 mm exact; transport unit test within **2%** (documented tolerance, see D2).

## 2–9. Campaign pre-registrations (fill BEFORE each runs)

> M1 (track impact), M2 (tilt), M3 (3rd energy + wide N_eff), M4 (carbon), M5 (stochastic
> re-scope); N1 (micro-CT), N2 (wandering correction), N3 (Bayesian N_eff), N4 (beam
> systematics). Each entry, added before the campaign runs, freezes: config YAML path,
> event counts + pilot CPU-h estimate, the exact observables + fit ranges + cut algorithm,
> and the acceptance criteria. *(None frozen yet — Phase 0 in progress.)*
