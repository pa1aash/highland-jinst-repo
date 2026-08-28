# DEVIATIONS — deliberate changes & reproduction-time discrepancies

Per Ground Rule 2/3 of the work order: any change to a frozen procedure, and any
previously-reported number that does not reproduce within its stated uncertainty,
is recorded here (with rationale) rather than silently "fixed". Newest first.

---

## D11 (2026-08-15) — gate remediation: three provenance/attribution defects found and corrected

Found while resolving the pre-submission gate audit. Recorded here rather than silently
fixed, per Ground Rule 2/3. All three were verified by direct recomputation from the
committed data.

**(a) Diamond provenance was pre-AB-MAX (CORRECTED).** `pod_abmax.py` rebuilds the four
diamond fields at `DIAMOND_RES = 80` and reruns them at `NEVT = 30,000,000`, overwriting the
same `diamond_f*_c2.5_camp_vox` stems. The committed provenance was never updated: eight
`data/runs/camp_diamond_f*_E{200,500}.root.meta.json` sidecars still recorded
`n_events = 1,000,000`, and the four `.raw.meta` files still recorded the res-32 grid
`96 96 128 0.078125`. Confirmed by rebuilding the analytic diamond field at both
resolutions: res 80 reproduces the published `f_built` exactly at all four fills
(0.199437 / 0.300000 / 0.399438 / 0.500000) and res 32 reproduces none of them. The eight
sidecars and four `.raw.meta` files have been corrected to what was actually used. The
res-80 `.raw` fields themselves are gitignored and were never pulled back from the compute
box, but the rebuild is analytic and deterministic, so they regenerate exactly; the
`DIAMOND_RES = 80` caveat is now documented in `USAGE.md` and `pod_abmax.py` is listed in
the Makefile `campaign` target.

**(b) Four diamond `thin` flags are stale (NOT changed — flagged).** Applying the QC rule in
`analysis/e2_analysis.py:256-257` to the rows' own stored `dk4`/`dk4_lo`/`dk4_hi` values,
exactly 4 of the 40 rows in `e2_results_combined.json` disagree with their stored `thin`
flag: `camp_diamond_f{20,30}_E{200,500}` are flagged thin but pass all three gates
(CI/|dk4| = 0.226, 0.292, 0.186, 0.270; all < 0.30, all at 3e7 events). The other 36 rows
are self-consistent. The AB-MAX rerun updated `dk4` and its interval but the flags were
carried over from the pre-rerun tier. **The flags have deliberately not been recomputed**:
restoring those four rows moves the periodic-family collapse exponent from −0.933 to −1.002
(recomputed this pass; R² 0.984 → 0.994), which is a physics decision requiring co-author
sign-off, not a bookkeeping fix. See `docs/REFEREE_BRIEFS.md` R2. Figure 5's caption has
been corrected to disclose that a structural diamond exclusion is applied in addition to
the three stated gates.

**(c) Wandering-model median was misattributed (CORRECTED).** §5.7 reported the analytic
wandering model as reproducing the transport-computed suppression "to a median ~10% for the
smooth gyroid ... but exceeds 15% for the sharp rectilinear lattice". The stored
`median_rel_err_ratio = 0.0989` in `results/N2/wandering.json` is correct and reproducible,
but it is the median over the 20-row `ratio_mc < 0.97` subset **pooled over both
topologies** (`analysis/n2_wandering.py:127-129`), not the gyroid figure. Recomputed on that
same subset: pooled 9.89%, **gyroid 12.48%, rectilinear 7.49%** — i.e. the gyroid is the
worse of the two, inverting the text's ordering. Worst case is 61.38% (rectilinear,
c = 0.15 mm, 100 MeV). The text has been restated to the recomputed values. No data file was
changed; the stored scalar was right and the prose was wrong.

---

## D10 (2026-07-11) — RESOLVED (blind multi-agent adjudication): collapse exponent adopted as −0.92, reframed as the straight-chord-N_eff summary error on an exactly-closing law; committed −0.98/"brackets −1" retired

**What happened.** The P7 seeded re-run (54/54, deterministic seeds) reproduced every
reconciliation target (GREEN): widths max dev 4.0% (< 8%), a_eff to 0.01%/0.11%, pooled
slope −0.916 inside the committed CI [−1.052, −0.914] — at its very edge. But the
qualitative headline changes: fresh OLS exponents are 200: −0.921 [−0.968, −0.873];
500: −0.911 [−0.970, −0.853]; pooled: −0.916 [−0.953, −0.880] (R² = 0.99, tighter than
before). None bracket −1. Periodic-only: 200 = −0.974 ± 0.069 (brackets −1); 500 =
−0.891 ± 0.063 (does not).

**Why the committed numbers differed.** The committed 500 MeV analysis used a kappa_M
floor fit truncated at t = 5 mm because solid_E500_t{8,16} did not exist then; P7 created
them, so build_floor now uses the full range at 500 (the D8 correction propagating).
Attribution test on the IDENTICAL fresh data: short floor → slope −0.948 [−1.273, −0.637],
R² = 0.705, chi²/dof = 118; full floor → −0.911 [−0.970, −0.853], R² = 0.988,
chi²/dof = 3.3 (e2_results_500_shortfloor.json). The full-range floor is unambiguously the
correct analysis; the committed 500 value of −1.001 partly rested on the truncated floor
(and a different, unseeded statistical realization).

**Side effects of the fresh analysis.** Thin-flag exclusions grow 1 → 4 (Voronoi f = 0.20
AND 0.30 at both energies; n_pts 31 → 28). Voronoi f = 0.50 closure moves 1.47/1.33 →
1.22/1.26. Width invariance IMPROVES (max dev 4.0%).

**Status: NO manuscript numbers have been changed.** The affected claims are the abstract
(−0.98 ± 0.07; "brackets −1"), tab:collapse, sections 5.3/8.1, and conclusions. Options
prepared for the author: (A) adopt fresh numbers with honest reframing (~8% shallow of the
parameter-free −1; brackets −1 at 200 MeV periodic-only; candidate mechanisms: the carried
Highland-log a(t) dependence, window acceptance, floor curvature); (B) first run one
focused mechanism check (push the transport ray-tracer through the identical analysis
chain at 500 MeV: if it reproduces ~−0.91, the shallowness is shared physics the paper can
state as understood); (C) both. Resolution to be recorded here.

**Scope note (2026-07-11, post-P7 close-out).** The remaining P7-era replication, the
0.2 mm foam-scale spotcheck, PASSED (γ2 1.923 ± 0.071 vs committed 1.965 ± 0.068; ratio
0.836 ± 0.031 vs 0.854; deterministic geometry regeneration; docs/REPRODUCTION.md). The
pt_hist sweep completed at 52/52 with zero changed values. D10 therefore concerns the
collapse exponent ONLY; all other fresh-campaign observables reconcile with the committed
record.

**RESOLUTION (2026-07-11, blind multi-agent adjudication).** Four independent reviewers were
spawned, each blinded to the manuscript, the prior conclusions, this log, and one another
(each could read only its own narrow input). Three returned; the fourth (adversarial code
audit) died on a session limit but its mechanisms were directly tested by the others.

- **Agent A (blind refit, read only a stripped CSV).** Reproduced the pipeline fit exactly
  (pooled OLS −0.916 [−0.954, −0.878]); flagged the pipeline's MC CI as too narrow
  (χ²/dof ≈ 2.5 against bootstrap errors) and gave the honest geometry-cluster-bootstrap CI
  [−0.989, −0.863], still excluding −1 pooled, but 500 MeV alone [−1.007, −0.848] contains
  it. Decisive diagnostic: decomposed each row's closure residual r = ln(C·N_eff) = A + B,
  A = law closure vs *measured* Var(t_pla), B = straight-chord bookkeeping Var vs
  f(1−f)L²/N_eff. Found A closes to 1–3 % per row; the deviation from −1 is a monotone
  per-topology ladder in B (rect 0.955 → schwarzp 0.998 → gyroid 1.022 → voronoi 1.109),
  correlated with N_eff (Pearson 0.67), dominated by Voronoi f50 realized variance ~20 %
  above its chord estimate (z = +5–6 at both energies). With free per-topology offsets the
  periodic within-topology exponent is −0.98 ± 0.09. Verdict: −0.92 measures the imperfection
  of the straight-chord N_eff summary across topologies, not a failure of Δκ4 = 3a²Var(t).
- **Agent B (blind floor adjudication, read only the raw solid-control ROOT files).** Short
  floor (fit t≤5) χ²/dof = 0.61 on its own points but **101.6** extrapolated to t = 8,16;
  full floor (fit all six) χ²/dof = 0.74 everywhere. Window sits at 5–16σ (core-truncation
  k4 = 0; the entire floor k4 is single-scattering tail). Full floor is unambiguously
  correct — confirming the committed 500 MeV −1.001 partly rested on a truncated-floor
  artifact — but the floor choice moves Δκ4 by only 3–5 % for f = 0.40 configs, so it is
  necessary yet sub-dominant to the exponent shift.
- **Agent C (transport mechanism test, read only the ray-tracer).** Pushed the full chain
  (fixed window, floor calibration, deconvolution) through a tail-free Gaussian-kick transport
  model at 500 MeV over the 12 periodic configs: slope **−0.991 [−0.999, −0.980]**, windowed
  = unwindowed (the window cut 0 of 64 M angles; wandering Var(t_act)/Var(t_straight) ≈ 0.99).
  Conclusion: window truncation, path wandering, and floor-calibration averaging are inert at
  these energies; any real deviation from −1 must come from single-Coulomb tails or detector
  effects the Gaussian model lacks.
- **Self-checks (orchestrator).** (i) The all-order floor correction (⟨κ_M(t_pla)⟩ vs
  κ_M(⟨t⟩)) is ~22 % and uniform across configs and is already applied by the pipeline, ruling
  out residual per-config floor mis-modeling. (ii) Law closure on measured path variance:
  k_eff = Δκ4/(3a²Var(t_pla)) = **1.00 ± 0.01** (mean over the 28 fitted configs, both
  energies; periodic 0.999, Voronoi-fitted 1.009); the collapse variable C·N_eff on the
  straight-chord N_eff scatters far wider ([0.90, 1.26]) — the ~1 % scatter of the law vs the
  ~10 % scatter of the summary statistic is the whole story in two numbers. The
  window-clipped thin Voronoi rows close low (0.84) on measured variance too, independently
  justifying the thin cut. (iii) 1000 MeV refit on the identical full floor: −1.016
  [−1.119, −0.914], unchanged and bracketing −1 — and it is the *only* energy with no
  stochastic foam, corroborating that the foam bookkeeping drives the pooled shallowness.

**Decision: adopt the fresh −0.92 with the closure reframe (the Option-A/B/C synthesis).**
The law Δκ4 = 3a²Var(t) is confirmed to 1 % on the measured variance; the free-fit collapse
exponent is −0.92 [−0.95, −0.88] (OLS and WLS now agree; the old OLS-vs-WLS tension
dissolves) because the a-priori straight-chord N_eff is an imperfect microstructure summary
(exact within periodic lattices, under-counts realized variance in the stochastic foam). The
manuscript retires "exponent −0.98 ± 0.07, brackets −1 at every energy" and reports: the
parameter-free −1 confirmed in closure (mean C·N_eff = 1.01, forced-−1 intercept 0.00 ±
0.01), a free exponent −0.92, periodic-family exponents consistent with −1 (−0.97 / −0.89 /
−1.02 at 200 / 500 / 1000 MeV), and the residual shallowness attributed to the stochastic
foam's straight-chord idealisation. Number swaps below; artifacts:
data/analysis/e2_results_{200,combined}.json (fresh), e2_results.json (500, fresh),
e2_results_m3_1000.json (full floor); blind reports in the session scratchpad
(blind_{A,B,C}_report.md / *_summary.json).

Retired committed → adopted values (collapse only):
| location | committed | adopted |
|---|---|---|
| abstract exponent | −0.98 ± 0.07, brackets −1 | −0.92 [−0.95, −0.88]; law closes to k_eff = 1.00 ± 0.01 |
| pooled OLS (200+500) | −0.983 [−1.052, −0.914] | −0.916 [−0.953, −0.880], n = 28 |
| 200 MeV | −0.951 [−1.040, −0.866], n = 15 | −0.921 [−0.968, −0.873], n = 14 |
| 500 MeV | −1.001 [−1.095, −0.908], n = 16 | −0.911 [−0.970, −0.853], n = 14 |
| 1000 MeV | −1.016 [−1.119, −0.914], n = 12 | unchanged (full floor already) |
| WLS pooled | −0.920 (shallower secondary) | −0.924 [−0.959, −0.886] (agrees with OLS) |
| Voronoi C·N_eff (fitted) | 0.76 … 1.47 / 1.33 | 0.96 … 1.22 / 1.26 |
| Voronoi k_eff on measured Var | 1.08 ± 0.06 | 1.01 ± 0.01 (fitted); 0.93 ± 0.04 incl. thin |

---

## D9 (2026-07-11) — N3 metrology bootstrap rework: law-scaled points replaced by genuine per-size resamples

**Symptom (found by the refinement-round figure critic):** the posterior figure's three
points per series were ONE bootstrap of a 200k-event subsample, rescaled analytically by
sqrt(m/N) — the plotted "data" could not deviate from the 1/sqrt(N) guide drawn beside
them, and the prose ("draw N protons ... form the bootstrap posterior") did not match the
code. Two secondary defects in the same script: the anchor file (data/runs_m2/
m2_rectilinear_tilt0.root) was regenerable and absent, and the local floor fit was
clipped at t <= 5 mm (the D8 bug pattern) with a stale 2nd-order D4 renormalisation.

**Fix (analysis/n3_bayes.py rewritten):** genuine bootstrap resamples at every plotted
size (N = 1e5 / 1e6 / 3e6 protons, 2N projected angles per resample, n_boot = 400);
N = 1e7 is an explicit sqrt-N extrapolation flagged in results/N3/posterior.json and
drawn as an open marker. Anchor = the fresh seeded P7 run camp_rectilinear_f30_E200;
floor and scattering power from the headline machinery (e2_analysis.build_floor /
a_eff_of_E, all-order, full t-range; no D4 factor).

**Outcome (old -> new):** N_eff width 12% -> 14.1% at 1e5; (1.2% at 1e7, law-scaled) ->
2.6% MEASURED at 3e6 and 1.4% extrapolated at 1e7; f 1.0% -> 0.80% at 1e5. The measured
widths follow 1/sqrt(N) (14.1 / 4.5 / 2.6), now as a demonstrated property. Point
estimates: f = 0.296 (design 0.30), N_eff = 2.12 (ray-traced as-built 2.08). Feasibility
conclusion unchanged; the figure merged into fig_affordability as panel (b) (set-audit
recommendation); fig_posterior retired. Text, caption, and ledger row n3_metrology
updated.

---

## D8 (M2/M4, 2026-07-11) — floor under-coverage bias in the M2/M4 prefactors, found by the blind math-referee pass and corrected

**Symptom.** A blind mathematical review of the manuscript flagged that C·N_eff ≡ k_eff (by
the paper's own definitions) was quoted as ≈0.96–0.99 in the campaign/deconvolution sections
but ≈1.33–1.46 (M2 tilt) and ≈1.3–1.6 (M4 carbon) — a 35–50% internal contradiction.

**Root cause (confirmed on data).** `analysis/m2_collapse.py` fitted its Molière floor
κ_M(t)=b·t+b₂·t² on the M2-local solids t∈{2,3,4,5} mm and **clipped κ_M at t=5 mm**, while
13.5% of protons through the rectilinear f=0.30 target traverse t>5 mm (up to L=10). The
clipped floor under-subtracts, biasing Δκ4 (and hence C·N_eff) high by ~30%. The M4 carbon
analysis had the same pattern (solids t≤4, clip at 4).

**Verification.** Recomputing the M2 θ=0 rectilinear point with a full-range floor fitted on
the fresh campaign solids t∈{2,3,4,5,8,16} (P7 re-run, seeded) moves C·N_eff from 1.333 to
**0.940**, in line with the campaign k_eff. The e2 campaign analysis itself was never
affected (its floor always covered t≤16).

**Fix.** `analysis/m2_collapse.py` now builds its floor from the campaign 200 MeV solids
(t≤16); two extra carbon solids (t=8, 16 mm; `sim/run_m4_solids_ext.py`) extend the M4
floor the same way; both analyses re-run and `results/M2/collapse_theta.json` +
`results/M4/carbon.json` regenerated.

**Outcome (corrected numbers).** M2: C·N_eff = 0.941/0.957/0.954/0.950/0.991/0.990 at
α=0/1/2/3/5/10° (rectilinear, bootstrap 95% ±0.05–0.10) and 1.060/1.139/0.880 at α=0/5/10°
(gyroid; the 10° interval is [0.14,1.65]) — now consistent with the campaign k_eff≈0.99,
and the tilt-constancy claim is *strengthened* (mean 0.98, sd 0.07). M4: carbon
a_eff=4.8188e-6; width invariance unchanged (mean 1.005, range [0.94,1.08]); periodic
gyroid closure 0.97/1.11 (f=0.05/0.30), consistent with PLA; stochastic-Voronoi closure
0.31/0.66, floor-dominated small signal, consistent with the paper's existing
Voronoi-qualitative framing. Manuscript, ledger, and the orientation figure updated.

---

## D7 (P7 provenance, 2026-07-11) — figure-input reconstruction disclosed; fresh headline re-run launched; M2 bootstrap CIs added

**Reconstruction (what happened).** After Phase 0 the transient per-campaign analysis JSONs
were cleaned; during the figure redesign the following figure inputs were reconstructed from
committed sources rather than recomputed from raw events:

| reconstructed file | committed source of every number |
|---|---|
| `data/analysis/e2_results_combined.json` | `data/analysis/e2_results_combined.md` + `e2_results_200.md` + `e2_results.md` tables |
| `data/analysis/foam_spotcheck.json` | `data/analysis/homog_boundary.md` Phase-1 + `transport_vs_g4.md` (gamma2 1.965, gamma2_straight 2.301) |
| `data/analysis/homog_boundary.json` | regenerated by re-running `analysis/homog_boundary.py` (self-contained transport, no ROOT input) |
| `data/analysis/e2_results_m3_1000.json` | fresh (computed from the M3 1000 MeV runs; never reconstructed) |

No number was invented; each traces to a committed table. The reconstruction is nonetheless a
provenance gap for the 200/500 MeV campaign inputs.

**Resolution (recommended path executed).** The full 200+500 MeV headline campaign is being
re-run fresh with deterministic seeds at the original tiered statistics
(`sim/run_p7_repro.py`: rect/schwarzp 3e6, gyroid 6e6, diamond 1e6, voronoi 3e7 per config;
solids t={2,3,4,5,8,16} mm at 1e7; empty 3e6; both energies). Measured throughput
(RUNLOG.csv) puts the cost at ~35–65 core-h, well below the >200 CPU-h checkpoint, so no
sign-off gate fires. On completion `analysis/e2_analysis.py` regenerates
`e2_results_combined.json` (and the per-energy artifacts) from the fresh runs, the ledger
rows gain the new artifact paths and seeds, and every reproduced number is checked against
the committed value: **any number outside its committed CI stops the pipeline and is
recorded here** (the pre-Phase-0 campaign runs were unseeded, so reproduction is
statistically-equivalent, not bit-identical).

**M2 bootstrap CIs (analysis-only extension).** `analysis/m2_collapse.py` now also records
per-tilt bootstrap 95% CIs on the deconvolved Delta_kappa4 (2000 resamples, seed 1234, floor
held fixed — the e2 convention), regenerating `results/M2/collapse_theta.json`. The CIs are
new columns required for the error bars in the orientation figure.

**fig_impact input made trackable.** The 159 MB raw event array (`results/M1/f6_data.npz`,
gitignored) is reduced by `tools/make_impact_hist.py` to the small tracked
`results/M1/f6_hist.json` (fixed 0.1-sigma binned counts, fitted sigmas, integer-k tail
fractions); the figure reads only the tracked file.

---

## D6 (M3, 2026-07-10) — wide-cell "N_eff lever arm" premise corrected: periodic N_eff is cell-independent

**What was pre-registered.** M3 block B added cells {0.5,1.0,5.0} mm for rect/gyroid/schwarzp
to "widen the master collapse to ≥2 decades in N_eff" (a Definition-of-Done item), on the
assumption that a larger cell gives a larger Var(t) and hence a smaller N_eff.

**What is actually true.** For a **periodic, self-similar** lattice at fixed infill f, the
straight-chord line-integral is `t(r)=L·g(r)` where `g(r)` is the per-cell solid fraction at
transverse position r, which is **scale-invariant**. Hence `Var(t)=L²·Var(g)` and
`N_eff=f(1-f)/Var(g)` are **independent of the cell size**. The pilot confirms this exactly:
rect gives N_eff=2.08, gyroid 4.34, schwarzp 2.25 at **all three cell sizes** (0.5/1/5 mm).
This is consistent with the campaign's own finding (the collapse figure annotation "periodic:
cell-independent N_eff"); only the **stochastic Voronoi** has N_eff ∝ 1/cell.

**Correction (honest, no inflation).** M3 block B does **not** widen the N_eff range. It is
re-scoped as a **scale-invariance check**: the periodic collapse point (N_eff, C) is stationary
under a 10× change in cell size, confirming that N_eff, not the cell, is the control parameter
of the law. The master-collapse N_eff range remains **topology-driven, ~1 decade** (rect ~2 to
Voronoi ~17 resolved; diamond ~45 as an excluded consistency corner). The "≥2 decades" DoD
item is **not met** and is not claimed. M3's real gain is unchanged: **the third energy
(block A, 1000 MeV)** makes the collapse energy-universal across 200/500/1000 MeV, plus the
WentzelVI-vs-Urban prefactor band. A genuine ≥2-decade extension would require Voronoi wide
cells (stochastic, N_eff ∝ 1/cell); noted as possible future work, not run here.

**Scope / integrity.** No number is inflated. `configs/M3.yaml`, `ANALYSIS_PLAN.md` §M3, and
`STATUS.md` are corrected to this framing; `analysis/m3_collapse.py` reports the
cell-independence directly. Block A (third energy) is unaffected and proceeds.

## D5 (N3, 2026-07-10) — Bayesian N_eff recovery uses a moment-based (sufficient-statistic) posterior, not a parametric-mixing MCMC

**Change.** The N3 pre-registration called for an emcee/numpyro MCMC over a parametric
scale-mixture likelihood. In implementation a parametric mixing density (truncated-normal,
then gamma) **biases** the (f, N_eff) recovery, because the true lattice chord distribution is
neither (MLE railed to f≈0.18–0.25, N_eff≈1.5 vs design 0.30, 2.08). But $\kappa_2=a\langle
t\rangle$ and $\kappa_4=3a^2\mathrm{Var}(t)$ are **exact sufficient statistics** for the scale
mixture, so (f, N_eff) are recovered **model-free** from the two cumulants, and the posterior
is the bootstrap distribution of the cumulants (width $\propto 1/\sqrt N$). This is both
unbiased and directly gives the feasibility.

**Why (statistics, not ML).** Still statistics — a bootstrap posterior over exact sufficient
statistics, no learned surrogate (Ground Rule 6 intact). It is a *more* honest choice than
forcing a mis-specified parametric likelihood. Result: f recovered to ~1%, N_eff to
12%→1.2% precision at N=1e5→1e7; recovered N_eff is the *angular-effective* value (the geometry
N_eff up to the calibrated prefactor C·N_eff≈1.3). emcee remains installed; the parametric
path is retained in git history.

## D3 (Phase 0, 2026-07-10) — Reproducibility provenance added to the run record

**Change.** `sim/src/RunAction.cc` now writes two new fields into every run's
`.root.meta.json`: `seed` (the actual master RNG seed, `G4Random::getTheSeed()`) and
`git_commit` (from the `MCS_GIT_COMMIT` env var). `sim/campaign.py` now (a) emits
`/random/setSeeds <seed> 0` with a deterministic per-config seed (`seed_for(tag)`), and
(b) exports `MCS_GIT_COMMIT = git rev-parse HEAD`.

**Why.** Ground Rule 1 requires every number to trace to file + git commit + seed. The
existing driver was **unseeded** (Geant4 default MT seeding) and metas carried neither
seed nor code version, so prior runs are statistically-equivalent but not bit-reproducible
and are not tied to a commit.

**Scope / integrity.** Additive only — physics, geometry, and analysis are byte-unchanged;
verified the locked physics list (`em_physics: option4`) and `X0_mm: 315.423` are
unaffected. Pre-Phase-0 committed numbers were produced by unseeded runs, so they
reproduce **within statistical CI, not exactly** — expected and non-blocking.

## D2 (Phase 0, 2026-07-10) — Transport solid-limit unit-test tolerance was mis-cited as "<0.16%"

**Discrepancy.** The work order and `STATE.md` prose cite the transport ray-tracer's
solid-limit covariance unit test as passing at **"<0.16%"**. The committed test record
`data/analysis/transport_raytrace_unittest.md` actually documents **tolerance 2%**, with
residuals of −0.08% to −0.16% across energies. The "0.16%" is the *magnitude of the
largest residual* (Var(y)), not the tolerance.

**Reproduction.** Re-running `solid_limit_covariance()` gives worst |dev| ≈ 0.4% at
n=2×10⁶, steps=400 — dominated by (i) MC sampling noise on Var(θ) (√(2/n), vanishes with
n) and (ii) a known O(1/N_steps) Euler-discretization bias on Var(y)/Cov (≈3/(2·400)=0.375%,
vanishes with more steps). Both are numerical, not physics; the analytic identities
Var(θ)=aL, Var(y)=aL³/3, Cov=aL²/2 are reproduced well within the documented **2%**.

**Disposition.** No code change. The reproduction **PASSES at the documented tolerance**.
The acceptance criterion in the plan was tightened by a transcription error; corrected here.

## D1 (Phase 0, 2026-07-10) — cmake EXPAT version mis-detection (build only)

**Issue.** `find_package(Geant4)` failed configure: the env's cmake read a stale
system `expat.h` (2.2.5) for version detection while Geant4 requires ≥2.7.1, even though
`g4highland` ships expat 2.7.4. **Fix:** pass `-DEXPAT_INCLUDE_DIR="$CONDA_PREFIX/include"
-DEXPAT_LIBRARY="$CONDA_PREFIX/lib/libexpat.dylib"`. Build-configuration only; no
environment mutation, no physics impact. Documented in `docs/REPO_MAP.md`.

## N0 (Phase 0, operational note) — stray baseline pre-run

An early `campaign.py --baselines-only --only ""` invocation ran the 500 MeV baselines at
5000 events (empty string is falsy, so the `--only` filter was skipped). Self-corrected:
the reduced-stat reproduction's `--baselines-only --nevt 1e6` step re-runs them to 1e6
(the resumable driver re-runs any config below the requested `n_events`). No committed
artifact affected.
