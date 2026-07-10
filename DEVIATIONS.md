# DEVIATIONS — deliberate changes & reproduction-time discrepancies

Per Ground Rule 2/3 of the work order: any change to a frozen procedure, and any
previously-reported number that does not reproduce within its stated uncertainty,
is recorded here (with rationale) rather than silently "fixed". Newest first.

---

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
