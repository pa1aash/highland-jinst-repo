# S7_SUMMARY — systematics close-out (clean re-report)

Every number below is pulled from the committed result files (cited inline), not memory.
Commit-integrity verified: all 23 alt-MSC outputs in `data/runs_e5/opt3/` are complete clean
re-runs (em=option3; the two SIGABRT'd wave2 jobs never wrote valid roots and were re-run in
wave3 — gyroid_f20 5.99M entries, foam 9.96M, voronoi-3e7 29.8M each; all parse, all finite).

## E5(a) — collapse exponent (MSC: option3/Urban vs locked option4/WentzelVI)
[`data/analysis/e5_msc_systematic.md`, `e5a_rawk4_check.md`]

- **Periodic-only exponent is −1.00 under the alternative MSC at BOTH energies — MSC-robust,
  load-bearing:** 200 MeV **−1.030** [−1.422, −0.624]; 500 MeV periodic-only **−1.002** (inside
  the locked CI). Locked-physics periodic slopes: 200 −0.951, 500 −1.001.
- **All-inclusive 500 MeV slope = −1.182** [−1.416, −0.946], *outside* the locked combined CI
  [−1.095, −0.908]. It is steepened SOLELY by the two stochastic-voronoi points (per-config
  Δκ4 shift −59% / −69%, vs −40…−49% for the periodic family). **Disposition: voronoi DEMOTED
  to qualitative-only** — the raw-κ4 diagnostic shows voronoi geometry is only ~6% of its raw
  κ4 (floor-dominated) and rests on a ±0.006 struct−floor ratio gap at floor-model-accuracy
  level, so its quantitative k_eff is not MSC-stable (1.0 → ~0.5). Recorded honestly as
  **"voronoi proven unreliable, NOT floor-artifact-proven"** (the raw test is confounded by
  voronoi's floor-dominance; user-ruled option-1).
- Prefactor band **k = 0.98 → 0.80** (uniform across N_eff); absolute Δκ4 band **−40 to −70%**
  (a_eff −16%; the expected a² rescaling).

## E5(b) — homogeneous-foam boundary [`data/analysis/e5_msc_systematic.md`]

- **rect 0.2 mm foam-scale γ2, Geant4-measured: 1.97 (WentzelVI) → 0.90 (Urban)** — both ≫ the
  homogeneous γ2 = 0 (geometry is 17% of the raw κ4 here — a reliable fraction, not the voronoi
  fragility).
- **Qualitative result (robust):** the broad homogeneous-shape failure SURVIVES the MSC change,
  Geant4-anchored under both physics lists, independent of the transport tool.
- **Precise magnitude (MSC-limited):** the foam γ2 magnitude carries a **~2× MSC band (0.9–2.0)**.
  The transport tool predicts γ2@0.2 mm is a-independent (2.13 both), but Geant4 shows it IS
  MSC-sensitive (scale-mixture closure k_eff ≈ 0.8 at the 2.5 mm printable cell → ≈ 0.4 at the
  0.2 mm foam cell), so the precise cell_homog (~µm) cannot be cleanly MSC-bounded — stated as a
  limitation, sub-foam under both physics so the conclusion is qualitatively unchanged.

## E3 — affordability [`data/analysis/e3_affordability.md`]

- **Shape-vs-width proton-cost factor ~10³–10⁴×** for the printable configs (rect/gyroid),
  rising to ~10⁶× for the hardest high-N_eff voronoi — decomposed = moment-order penalty
  (~30–70×) × small-signal/deconvolution penalty (~40–2700×).
- **Beam-time to resolve the geometry Δκ4 to 10%** at the verified flux: rect f40 2.95×10⁶
  protons = **2.9 s**; gyroid f40 9.33×10⁶ = **9.3 s** (both **<10 s**); high-N_eff voronoi
  ~minutes. Calibration-anchored (1/√N scaling of the measured CI); the 470M-track figure is
  BANNED, unused.
- **Flux source:** LLUMC/UCSC phase-II proton-CT scanner, **>1 MHz** individually-measured
  protons at ~200 MeV, full scan ≤6 min [Johnson et al., *Phys. Procedia* **90** (2017) 209,
  doi:10.1016/j.phpro.2017.09.060], verified from the published abstract.

## E4 — print-realism [`data/analysis/e4_print_realism.md`, `e4_validate.json`]

- **Dominant artifact = dimensional tolerance (strut/wall over/under-extrusion): Δκ4 band
  ±~10–18%** (ray-trace up to −18.3%/+14.5%; Geant4-confirmed on rect f40 at −4.5%/+9.2%,
  ~14% over/under spread). Sub-dominant: surface roughness / layer lines ~−8 to −9%,
  microporosity ~−4 to −5%, infill non-uniformity ~±2–4%.
- **Collapse-point robustness: N_eff shifts ≤ 10%** across all artifacts (f and Var(t) co-move,
  so points slide ALONG the N_eff⁻¹ line); the parameter-free exponent is not threatened, and f
  is independently measurable.

## Headline [`data/analysis/systematics_budget.md`]

**No systematic overturns the headline.** The SC2 N_eff⁻¹ exponent is MSC-robust (periodic −1.00,
two energies, two physics lists) and the qualitative homogeneous foam-failure is Geant4-anchored
under both physics lists; the systematics land in the *amplitudes / prefactors* — exactly where
the slope/prefactor split predicts — while the shape channel stays affordable (seconds-to-minutes
of proton-CT-class beam) at ~10³–10⁴× the width channel's proton cost.
