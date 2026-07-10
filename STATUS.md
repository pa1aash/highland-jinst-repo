# STATUS — work-order execution log

Phase-level status for the paper-completion work order (what ran, passed/failed, deltas
vs plan). Science numbers live in `STATE.md`; provenance in `DEVIATIONS.md` /
`docs/REPRODUCTION.md`. Newest first.

---

## Phase 0 — repo audit + reduced-stat reproduction + provenance scaffolding
**Status: COMPLETE — HARD STOP (a), awaiting sign-off.** (2026-07-10, on committed HEAD `2c18a89`.)

### Ran / passed
- **Build:** `mcs_sim` rebuilt in `g4highland` (Geant4 11.3.2). One-time EXPAT cmake hint
  needed (D1). Smoke run clean; `test_theory.py` **21/21**; transport solid-limit unit test
  within its documented **2%** (worst ≤0.4%; the "<0.16%" in the plan was a mis-cited
  residual — D2).
- **Reproduction (6 headline numbers + unit test):** see `docs/REPRODUCTION.md`.
  - PASS (exact/full-fidelity): X0 = 315.423 mm; cell_break map (0.0% all 8 pts);
    transport unit test.
  - PASS (within tolerance): γ2@2.5mm (rect 2.18/2.16, gyroid 1.19/1.16; ≤9%); width
    invariance κ2_struct/κ2_solid@fL (mean 0.9947, max dev **7.8%** vs committed 7.9%).
  - PASS (consistency, reduced stats): collapse OLS exponent **−0.958 [−1.459, −0.462]**,
    brackets −1 (committed −0.983).
  - QUALITATIVE: voronoi floor k_eff = 1.37 (physical floor; reduced-stat + fresh
    realization) — moves well below the ~2 free-interp value toward 1; tight 0.96 needs full
    stats + committed realization.
  - DEFERRED: c_break Geant4 onset @100 MeV (needs the 100 MeV lattice bracket; the
    *analytic* map reproduced exactly; committed `confirm_100mev.json` internally consistent).
  - **No Ground-Rule-3 failure.** One momentary freeze (width metric) resolved as a
    metric-identity clarification (`docs/REPRODUCTION.md`), not a physics discrepancy.
- **Provenance layer stood up:** `docs/REPO_MAP.md`, `docs/REPRODUCTION.md`,
  `ANALYSIS_PLAN.md`, `DEVIATIONS.md`, this `STATUS.md`, `RUNLOG.csv` (18 reduced-stat runs),
  `paper/claims_ledger.csv` (+ `tools/check_ledger.py`, **green**), `configs/` + `results/`
  conventions, `environment.yml`.
- **Reproducibility added (D3):** deterministic per-config seed via `/random/setSeeds`
  (`sim/campaign.py::seed_for`) + `seed`/`git_commit` fields in the meta writer
  (`sim/src/RunAction.cc`); verified end-to-end. Physics byte-unchanged (em option4, X0).

### Compute
Reduced-stat 500 MeV subset: 18 runs, ~9 min wall / **~1.5 core-h** on 10 threads (M4 Pro
far faster than the repo's 6-thread sizing). Well under the 200 CPU-h checkpoint.

### Repo hygiene
Reduced-stat runs transiently overwrote the committed full-stat `.root.meta.json` sidecars;
**restored** from HEAD via read-only `git show` and transient `.root` files removed, so the
tracked tree returns to committed state **except the two intentional seeding edits**
(`sim/campaign.py`, `sim/src/RunAction.cc`) + the new untracked provenance files.

### NOT done yet (next)
- Full-stat re-derivation of the tight collapse CI + the **never-run 1000 MeV** campaign
  (day-scale; M3 also covers this) — first post-sign-off compute increment.
- c_break Geant4 @100 MeV confirmation run.
- Phases 1–6 (framing lock, M1–M5, N1–N4, manuscript, QA) per the approved plan.

### Git handoff (I do not run git)
Two source edits + new provenance files are staged in the working tree. Suggested commit
(run from repo root) — **review first**:
```
git add sim/campaign.py sim/src/RunAction.cc \
        docs/REPO_MAP.md docs/REPRODUCTION.md ANALYSIS_PLAN.md DEVIATIONS.md STATUS.md \
        RUNLOG.csv environment.yml paper/claims_ledger.csv tools/check_ledger.py \
        configs/ results/
git commit -m "Phase 0: repro (5 PASS/1 qual/1 deferred) + seeding provenance + tracking scaffolding"
```
(`data/runs/*.meta.json` are restored to HEAD — do not commit them. `results/phase0_repro/`
holds the reduced-stat reproduction outputs; commit if you want them tracked.)
