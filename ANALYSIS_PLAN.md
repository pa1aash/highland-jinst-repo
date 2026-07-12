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

> M2 (tilt), M3 (3rd energy + wide N_eff), M4 (carbon), M5 (stochastic re-scope);
> N1 (micro-CT), N2 (wandering correction), N3 (Bayesian N_eff), N4 (beam systematics)
> — frozen before each runs.

### M3 — third energy (1000 MeV) + wide-N_eff cells (frozen 2026-07-10, before running)

Goal (Definition-of-Done items): extend the Δκ4 = 3a²Var(t) ∝ N_eff⁻¹ collapse from
**2 energies → 3** (add the never-run 1000 MeV) and from **~1 decade of N_eff → ≥2
decades** (wide cells at fixed f, which move N_eff via Var(t)). Configs frozen in
`configs/M3.yaml`; driver `sim/run_m3.py` (resumable, native tags for block A).

- **Block A — third energy, 1000 MeV, standard 2.5 mm cell.** Lattice
  rect/gyroid/schwarzp × f∈{0.20,0.30,0.40,0.50}; PLA solids t∈{2,3,4,5,8,16} (the
  frozen floor set); empty frame. **1e7 primaries/config** (W(1000)=8.95 mrad → small
  κ4; the calibration table sizes the high-N_eff points at ~1e7 for ≤30% deconvolved-Δκ4
  CI). Written into `data/runs/` with the **native campaign tags** so
  `e2_analysis.py --energies 1000` computes a_eff(1000) from the 1000 solids, the
  κ_M(t)=b·t+c·t² floor, Δκ4, N_eff, and the per-energy collapse fit **with no code
  change**. Voronoi/diamond excluded (per plan: M3 = periodic families; diamond is the
  N_eff→∞ consistency corner, voronoi the stochastic workhorse already anchored at
  200/500).
- **Block B — cell scale-invariance check, f=0.30.** rect/gyroid/schwarzp ×
  cell∈{0.5,1.0,5.0} mm at 200 and 1000 MeV. **Correction (D6):** the original premise (larger
  cell → smaller N_eff, spanning ≥2 decades) is **wrong for periodic lattices**. A periodic
  self-similar lattice at fixed f has `t(r)=L·g(r)` with `g` scale-invariant, so
  `Var(t)=L²Var(g)` and `N_eff=f(1-f)/Var(g)` are **cell-independent** (confirmed: rect 2.08,
  gyroid 4.34, schwarzp 2.25 at all three cells). This block therefore tests **scale
  invariance**: the collapse point (N_eff, C) must be stationary under a 10× cell change,
  confirming N_eff (not the cell) is the control parameter. The N_eff **range** stays
  topology-driven (~1 decade); a genuine ≥2-decade extension would need Voronoi wide cells
  (N_eff ∝ 1/cell), noted as future work. **c_break guard:** all cells are ≥ c_break
  (c_break(200)~291 µm, c_break(1000)~72 µm; 0.5 mm = 500 µm), so all points are
  straight-chord-valid; `m3_collapse.py` recomputes y_rms and drops any config failing
  cell ≥ 5·y_rms.
- **Analysis.** Block A → `e2_analysis.py --energies 1000 --out-tag m3_1000` (canonical
  path, frozen fit). Block B → `analysis/m3_collapse.py`: for each wide-cell run, N_eff
  from the **as-built field ray-traced at that cell** (`raytrace.stats_from_chi`, same
  estimator as e2's geom_asbuilt), Δκ4 via the **frozen all-order floor subtraction**
  (200 MeV: committed a_eff(200)=3.8743e-6 + the M2 PLA-solid floor; 1000 MeV: the
  Block-A 1000 solids/floor), C = Δκ4/(3 a_eff² f(1−f)L²); OLS+WLS exponent with
  Birge-inflated MC-bootstrap CI over the wide-N_eff span (frozen, §0). **Pooled
  statement** = per-energy exponents at 200 / 500 (committed) / 1000 (new) each bracket
  −1 → energy-universal across three energies; the wide-cell fit gives the ≥2-decade
  single-energy exponent (aspirational CI half-width ≤0.04).
- **MSC systematic band.** Report the WentzelVI (option4, primary) vs Urban (option3)
  prefactor band on the 1000 MeV points (the option3 re-run is a systematic bracket, not
  a re-derivation), consistent with the ~0.99 vs ~0.80 a_eff/a split already documented.
- **Acceptance:** 1000 MeV collapse exponent brackets −1; wide-cell exponent brackets −1
  over ≥2 decades; a_eff(1000) transfers (k_eff~1). Break-in-collapse → **C1**
  (orientation/energy-resolved law, sign-off on abstract). Deliverables: `results/M3/`,
  updated F3 (master collapse with the 3rd energy + wide-N_eff points), Table T2.

### M1 — downstream reconstruction impact (frozen 2026-07-10, before running)

- **Geometry (`configs/M1.yaml`):** six scoring planes at z = {−300,−200,−100,+100,+200,+300}
  mm, target centred at z=0. Two plane variants: (a) **massless** (record truth crossings;
  isolates target physics), (b) **50 µm silicon** (realism cross-check; the target-out
  subtraction must remove the telescope κ4). Beam origin z = −350 mm.
- **Targets** (matched mean areal density ⟨t⟩=fL): (i) rectilinear voxel, cell 2.5 mm, f=0.30,
  L=10 mm PLA; (ii) gyroid same; (iii) homogeneous PLA slab t=3 mm; (iv) carbon-foam case
  (deferred to M4). Plus **target-out** (empty frame). Beams: **200 and 1000 MeV** protons,
  pencil baseline + one divergence variant (σ_xy=1 mm, σ_θ=1 mrad). Stats **≥5×10⁶ protons/config**
  (pilot-verify ≤10% bootstrap error on Δκ4, ≤3% on tail fractions).
- **Hit model:** Gaussian σ_hit = 5 µm in x,y, added **at analysis time** (truth hits kept).
- **Reconstruction (`analysis/tracking/`, numpy/scipy; frozen):**
  1. *Triplet-kink:* upstream straight-line least-squares through planes {0,1,2} (z<0),
     downstream through {3,4,5} (z>0); projected kink = downstream slope − upstream slope.
  2. *Broken-line / Kalman-equivalent fit* over all 6 planes with a single scattering node at
     z=0, whose MS **process-noise variance is taken from the homogeneous Highland model** at
     the target, θ0(t=fL) — the deliberate model error. Standard quality cuts: χ² p-value
     > 0.01; **iterative 3σ hit-outlier rejection** — compute standardized residual
     r_i=|resid_i|/σ_eff at each plane; if max r_i > 3, drop that hit and refit; repeat until
     no r_i>3 or fewer than 4 hits remain (frozen).
- **Observables** (structured vs matched-slab, bootstrap ≥2000, both energies):
  σ(kink); tail fractions P(|θ|>kσ), k=3,4,5, structured/slab ratio + **exact scale-mixture
  prediction from the measured p(t)** overlaid (prediction-vs-Geant4 is itself a validation);
  track-loss rate at the cuts, fraction with ≥1 rejected hit, fitted slope/intercept bias;
  χ² p-value KS-distance from uniform + per-plane pull RMS/kurtosis/tail; impact-parameter
  proxy (downstream-only extrapolation to z=−400 mm) >3σ tail, structured vs slab.
- **Acceptance:** all observables with errors at both energies for ≥ targets (i)+(iii)+target-out;
  **written up regardless of magnitude.** Small effect → contingency C2 (shift weight to the
  protective theorem + boundaries + N3 metrology; soften the impact sentence to the measured
  value; never inflate). Deliverables: `results/M1/`, Table T3, Figure F6.
