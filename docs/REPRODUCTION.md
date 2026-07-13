# REPRODUCTION — Phase 0 (committed vs reproduced)

> **Historical checkpoint, not the current headline record.** This document preserves
> the reduced-statistics Phase-0 audit as run on 2026-07-10. The final seeded campaign
> supersedes its nominal width metric and deferred break status: realised-path width
> closure is within 1.9% across 52 configurations, and the 100 MeV break onsets
> were subsequently Geant4-confirmed to 1.3%. Current claims and sources are indexed in
> `paper/claims_ledger.csv` and the manuscript Results section.

Reproduction of the six headline numbers named in the work order, on a fresh build of
`mcs_sim` (Geant4 11.3.2, `g4highland`). **Reduced statistics** for the Geant4-dependent
numbers (the event `.root` files are gitignored/regenerable; full-stat re-derivation of
the tight CIs is deferred to a checkpointed increment) — so the pass criterion is
*consistency within (widened) uncertainty*, not bit-for-bit reproduction. Self-contained
analytic/transport numbers reproduce at full fidelity. Runs seeded (D3); build note (D1)
and tolerance correction (D2) in `DEVIATIONS.md`.

Reproduced against committed HEAD `2c18a89`. Date 2026-07-10.

| # | Number | Committed | Reproduced | Tol | Verdict |
|---|--------|-----------|------------|-----|---------|
| 6 | PLA X0 (GetRadlen) | 315.423 mm | **315.423 mm** | exact | **PASS** |
| — | Transport solid-limit unit test (Var θ, Var y, Cov) | ≤0.16% resid (tol **2%**, see D2) | worst ≤0.4% (MC + O(1/N_steps) bias) | 2% | **PASS** |
| 3 | γ2 @ 2.5 mm cell (transport) | rect 2.22/2.19, gyroid 1.28/1.16 (200/500) | **rect 2.18/2.16, gyroid 1.19/1.16** | ±9% | **PASS** (worst gyroid@200 −7.3%) |
| 5a | cell_break map (transport, analytic) | rect 559/260/111/62, gyroid 376/183/76/44 µm | **identical (0.0% all 8 pts)** | exact | **PASS** |
| 1 | κ2(struct)/κ2(solid@fL) width invariance | 1.00 (range 0.96–1.08, max dev 7.9%) | **mean 0.9947, range [0.960, 1.078], max dev 7.8%** (13 configs) | ±8% | **PASS** |
| 2 | Δκ4–N_eff collapse OLS exponent | −0.983 [−1.052,−0.914] | **−0.958 [−1.459, −0.462]**, brackets −1, R²=0.74, n=11 | brackets −1 | **PASS** (consistent; wide CI = reduced stats + 1 voronoi point) |
| 4 | Floor subtraction voronoi k_eff | 2.05 (free-interp) → 0.96 (physical floor) | **1.37** (physical floor; reduced-stat @3e6, fresh realization, flagged thin) | qualitative <2, →1 | **QUALITATIVE** (physical floor moves it well below the ~2 free-interp value toward 1; tight 0.96 needs 3e7 + committed realization) |
| 5b | c_break Geant4 onset @100 MeV (Var(t_act)/Var(t_str)=0.90) | ~0.56 (rect)/0.38 (gyroid) mm | _deferred: needs 100 MeV lattice runs; folded into a later increment_ | ≤1.3% | _deferred_ |

## Notes on the results

- **#1, #2, #4** come from `e2_analysis.py --energies 500 --out-tag repro500` on the
  reduced-stat 500 MeV subset (rect/gyroid/schwarzp × f∈{.2,.3,.4,.5} @1e6; voronoi f=.3
  @3e6; solids+empty @1e6). Reproduction outputs: `results/phase0_repro/`.
- **Width-metric clarification (recorded):** the `width_ratio` column in
  `e2_results*.json` is a **core_sigma ratio** (central-68% half-width), which is
  legitimately *depressed* below 1 for leptokurtic structured targets (rect f=0.2, γ2≈18 →
  0.63; f=0.5, γ2≈6 → 0.89) — it is NOT the width-invariance headline. The headline is the
  **κ2 (variance) ratio** κ2_struct/κ2_solid@fL, which reproduces at mean 0.9947 (max dev
  7.8%). This tripped a momentary Ground-Rule-3 freeze; resolved as a metric identity, not a
  physics discrepancy.
- **#2 collapse:** the N_eff lever arm is dominated by voronoi (N_eff 7–27) at ~3e7 full
  stats. At reduced stats with one voronoi point, the slope CI is wide; the test is that
  the points lie on C=1/N_eff and the slope CI **brackets −1**, not tight reproduction of
  −0.983. Verdict PASS on that criterion (−0.958, CI [−1.459, −0.462]).
- **#5b c_break Geant4 confirmation** needs the 100 MeV lattice bracket runs
  (`confirm_100mev.py`); the *analytic* c_break map (#5a) is reproduced exactly. Deferred to
  the c_break-focused increment (its committed value in `data/analysis/confirm_100mev.json`
  is internally consistent with STATE: rect ratio 0.934→0.891→0.824 crosses 0.90 at ≈0.56 mm).

## Under-powered configs vs precision targets (work order §1.5)

Committed campaign tiers to resolve Δκ4 to ≤10–30% CI: rect/schwarzp 3e6, gyroid 6e6,
voronoi **3e7**, diamond 1e6, solids/empty 1e7. The Phase-0 reduced-stat runs (1e6
periodic / 3e6 voronoi) are **3–10× under** these — adequate for width invariance + γ2 +
per-config consistency, under-powered for the tight collapse-exponent CI (expected).
Full-stat re-derivation + the never-run 1000 MeV campaign are the first post-sign-off
compute increment (M3 also extends this).

## P7-era seeded replication: foam-scale spotcheck (2026-07-11)

Foam voxel fields regenerated (`geom/make_foam_voxels.py`; deterministic: rect res8
chord-realised f = 0.3653 and straight-chord gamma2 = 2.3006 match the committed record
exactly) and the 0.2 mm / 200 MeV spotcheck re-run at 1e7 protons per point
(`data/analysis/foam_spotcheck.json`, seeded).

| Quantity (rect res8) | Committed (transport_vs_g4.md) | Replicated | Verdict |
|---|---|---|---|
| gamma2 (Geant4) | 1.965 +/- 0.068 | 1.923 +/- 0.071 | PASS (0.6 sigma) |
| wandering/straight ratio | 0.854 (vs transport 0.868) | 0.836 +/- 0.031 | PASS (0.6 sigma; 1.0 sigma from transport) |

Gyroid res4->res8 remains voxel-unstable (0.627 -> 0.829), consistent with the committed
"geometry-resolution-limited, needs res16+" status; the paper quotes only the rectilinear
point. Manuscript digits stay on the committed record (no change).
