# RUN_COMPLETE — pod run (2026-07-16)

Real Geant4 11.3.2 compute on a RunPod box (32 vCPU), provisioned from scratch and SSH-driven
from the local session. **No credentials were placed on the pod** (they are Keychain-only; the
"scp a credential file" step could not run — see FLAGGED_FOR_REVIEW.md FLAG 1). The pod-side
autonomous Claude agent was therefore replaced by local SSH-orchestration + local manuscript
integration; the scientific outcome is unchanged.

## Compute (all clean)
- Provisioning: miniforge -> conda `geant4=11.3.2` (linux-64) -> `mcs_sim` built, smoke-tested.
- Task 5: 12 solid controls (1e7) + 24 periodic runs. 36/36 rc=0.
- Task 3: 4 bracketing runs (rect spc40/80, gyroid spc24/48). 4/4 rc=0.
- AB-MAX: 8 diamond (3e7) + 32 Voronoi-seeded (3e7). 40/40 rc=0, zero stuck tracks.

## Outcomes by audit ID (all CLOSED with real data)
| ID | Outcome | Manuscript |
|--|--|--|
| **FLOOR-3FORM** | cubic <0.5%, PCHIP spline ≤1.04% (within ±0.01 closure unc.); floor does not carry periodic signal | §8.2 honest paragraph |
| **CONV-PITCH** (transport) | Δκ4 pitch-stable within bootstrap CI (rect ≤5%, gyroid ≤4%) | §4.2 transport confirmation |
| **DIAMOND** (Fable 3.2) | 3e7 rerun (30×): signal RESOLVES off-zero for f≤0.40; C·N_eff on-line at 500 MeV, 10–30% low at 200 MeV; **kept excluded** (not promoted) — retires "couldn't fail because it couldn't run" | §4.2/§5.3/§8.2 prose + appendix rows updated to 3e7 |
| **VORONOI-SEED** (Fable 3.5) | +4 seeds: realization scatter 2.5–6× the sampling CI (±20–45% C·N_eff); **kept demoted**, now quantified | §8.2 single-seed limitation |

## Honest branches — decisions
- **Diamond: NOT promoted.** It ran and resolved, but the highest-N_eff corner does not cleanly
  land on the N_eff⁻¹ line at 200 MeV (C·N_eff 0.70–0.90) — promoting it would distort the clean
  periodic fit. The periodic-only pooled exponent **−0.932 [−0.992,−0.872] remains the headline**
  (Phase-1 "provisional" tag can be considered settled: diamond was tried at full stats and is not
  a fit anchor). Diamond stays a consistency corner, now backed by 3e7 data + a disclosed spc=80
  resolution rebuild.
- **Voronoi: NOT restored.** The measured 2.5–6× realization scatter confirms it cannot carry
  quantitative load; the Phase-1 demotion stands, now with the number.

## Flags for review (see FLAGGED_FOR_REVIEW.md)
1. Credential mechanism mismatch (Keychain vs file) — resolved by user choice (SSH-orchestrate).
2. FLOOR-3FORM PCHIP spline marginally exceeds the 1% gate (+1.04% @200 MeV) — reported honestly
   as "~1%", not "<1%".

## State
- Commits: 77582eb (Task 5 + Task 3) + this commit (AB-MAX integration). make pdf (40pp) + make
  nima (53pp) compile clean, 0 undefined refs.
- Pod artifacts (`.root` gitignored) remain at /workspace/g4-lattice-mcs on the pod; provenance
  (abmax_results.json, seed record, CAMPAIGN_LOG.tsv) pulled selectively.
- Nothing left open from the run spec; the two honest branches both resolved to "keep as-is, now
  with real data," so no table/figure restructure beyond the diamond appendix rows was required.
