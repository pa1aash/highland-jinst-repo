# MASTER_AUDIT.md — consolidated + fresh-pass issue catalog (fix-free)

**Date:** 2026-07-15  **Scope:** JINST manuscript `paper/` (MCS in lattice/foam structures)
**Mode:** read-and-catalog only. No manuscript, `references.bib`, or analysis file was edited this session.
**Discipline:** *fail rather than fabricate.* Where a status could not be settled from the actual
files it is marked **UNVERIFIED** with the file that would resolve it.

This file is the single source of truth for every remaining issue. It consolidates three prior
inputs — Fable's referee report (PDF-only), R0's repo diagnostic, and this session's verified
citation data — and adds a fresh, repo-grounded adversarial pass (Tasks 2–4). Every row is
sourced and tagged.

---

## A. Headline finding: Phase 1 / AB-MAX / Phase 2 have NOT run

Verified against git and file contents, not assumed:

- **No phase-prompt files exist in the repo.** The Phase-1/AB-MAX/Phase-2 prompts were
  conversational, never persisted. (Consequence for Task 5: I can only cross-reference against
  the *restated summaries* of those prompts, not their verbatim text.)
- **No commit mentions Fable, Krah, Titt, Ringbæk, Baumann, Stolzenberg, "phase", or "audit."**
  `git log` (36 commits) ends at `ecbdbae "Figure QA pass…"`; the last substance commits are the
  S5–S9 series. Working tree is clean except untracked `overleaf_jinst/` + `.zip`.
- **Every named Phase-1 fix is still absent in the current files:** Krah still cited for "nuclear
  tails" (`01_introduction.tex:124`); only `koch2024` present of the new refs (Titt/Ringbæk/
  Baumann/Stolzenberg all missing from `references.bib`); DOI placeholder still at
  `08_conclusions.tex:51`; periodic-exponent double-value still live; duplicate sentence still at
  `05_results.tex:422–428`.

**Therefore most Task-1 items are STILL OPEN.** The exceptions are items already handled in the
S5–S9 work *before* Fable reviewed (Voronoi demotion, diamond exclusion, single-seed disclosure,
licenses/env/README/RUNLOG, per-config appendix table, estimator-agreement) — these are disclosed
but not substantively resolved, and Fable's objections stand against the disclosed state.

---

## B. Executive summary (counts)

- **44 distinct issues catalogued** (deduplicated across all sources).
  - **Blocking for JINST acceptance: 10**
  - **Strengthens-but-optional: 9**
  - **Cosmetic: 25**
- **18 are genuinely new** — surfaced only by this session's Tasks 2–4, absent from both Fable
  and R0 (marked **[NEW]** in the table).
- **Existing-phase coverage:** of the 3 restated phases, **2 need amendment before they run**
  (Phase 1 must absorb ~11 new items; Phase 2 must widen the pitch study + fix the methods
  wording). AB-MAX is adequate as-scoped. **3 items have no phase home** and need a new one
  (Vu-2021 full-text read; medical-literature author decision; a provenance/hygiene cleanup pass —
  though most of the latter is Phase-1-absorbable).
- **Verification anchors that came back clean:** `tools/check_ledger.py` → `ledger OK`; all 10
  spot-checked ledger rows match their cited data; 10/11 included figures match their source
  scripts; the periodic-exponent conflict **resolves in favour of the body + ledger**.

---

## B2. Phase-1 close-out status (2026-07-16, commit `117a378`)

Phase 1 ("full compute-free fix set", Tasks A–L) is committed. Living status of every item:

**CLOSED in `117a378`** (fixed + verified; `make pdf`/`make nima` compile clean, 0 undefined
refs): ABS-EXPONENT, ABS-SIMONLY, ABS-1PCT, MSC-ROBUST-OVERSTATE, RESULT1-NUANCE, RECON-SETUP,
CITE-KRAH, CITE-KIM, CITE-FIORETTI, CITE-STOLZENBERG, CITE-PREPRINTS, CITE-FEHER, AT-BOUND,
MATTRANSFER, DUP-SENTENCE, PERIODIC-COMMENT, AEFF-ROUND, DEAD-JSON-REF, PREFACTOR-K, WIDTH-79,
COUNT-52-50, AFFORD-208, STALE-SCRIPTS, STALE-CAPTIONS, LEDGER-COMPLETE, LEDGER-COMMIT,
LANG-G4REPEAT, LANG-CONNECTIVE, NEFF-COMMENS, CHANNEL-THIN, DOC-STALE-PRIORART, SMOKE-TEST.
Also **verified-already-closed**: COST-CONV (bridge present at `channel.tex:129–133`);
**reviewed, no change needed**: LANG-ANTITHESIS (every "X, not Y" is a load-bearing scope limit).

**FALSE POSITIVE — no defect, no fix:** **FIG-MECHANISM**. The audit's figure agent compared the
caption against the archival Python prototype `figs/src/fig_mechanism.py`; the manuscript figure is
built from `figs/src/fig_mechanism.tex` (TikZ), which *does* draw panel (a)'s bars at t=2.2/5.0/9.5
(mean 4.63) — the caption is correct as-is. The prototype was neutralized (renamed output) so it can
never overwrite the real figure. **This drops the catalogue from 44 to 43 real issues** (and the
"genuinely new" count from 18 to 17).

**CLOSED BY DOCUMENTED DECISION (not a gap):** CITE-MEDICAL — the zero-medical-terms constraint was
reviewed and reaffirmed (`DECISION_LOG.md`, `docs/USER_INPUT_NEEDED.md`); Stolzenberg (non-medical)
was added. Future audits should read this as "closed by decision", not "open oversight".

**OPEN — carried forward, with reason:**
- **FLOOR-3FORM** — OPEN-CARRIED-FORWARD. Cannot run compute-free: the third-form refit needs the
  raw solid-control κ4 values and per-proton `tpla` arrays, which live only in `data/runs/*.root`
  (gitignored; absent from any checkout without Geant4 output). Phase 1 wrote a ready-to-run scaffold
  `analysis/e2_floor_thirdform.py` instead of fabricating a number. Enabled/executed in Phase 2 Task 5
  on the compute box.
- **CONV-PITCH** — the pitch-wording half + the Δκ4-vs-pitch convergence study are **Phase 2** (this
  session): geometry-only convergence runs locally; the Geant4 bracketing needs the pod.
- **DIAMOND**, **VORONOI-SEED** — **AB-MAX** (new Geant4 statistics). Gated behind Phase 2's pitch
  resolution (they reuse the same voxel fields).
- **NOVELTY-VU** — CLOSED-BY-DECISION (2026-07-16): full text inaccessible (members-only ANS
  Transactions, access exhausted); closed by asserting no primacy, gated placeholder removed from
  `01_introduction.tex`. Not closed-by-verification. See `DECISION_LOG.md` + `prior_art.md` Flag.
- **DOI (deposit)** — the `[REPOSITORY URL / DOI]` placeholder stays until a real public deposit
  exists (later packaging phase). The computing-acknowledgment draft + smoke test are done.
- **LENGTH** — logged for Phase 5 packaging (`docs/FIGURE_CHANGELOG.md`).

### Pod-run close-out (2026-07-16, RunPod + Geant4 11.3.2 built from scratch; commits 77582eb + this)
Real Geant4 compute (the local checkout has no `.root`) closed four items:
- **FLOOR-3FORM — CLOSED.** 3-form refit on regenerated data: cubic <0.5%, PCHIP spline ≤1.04%
  (within the ±0.01 closure uncertainty; floor does not carry the periodic signal). Honest §8.2
  paragraph; PCHIP threshold-crossing flagged. `data/analysis/floor_thirdform.md`.
- **CONV-PITCH — CLOSED (geometry + transport).** Δκ4-vs-pitch bracketing: deconvolved Δκ4 stable
  within bootstrap CI at both topologies (rect ≤5%, gyroid ≤4%). §4.2 transport confirmation.
  `data/analysis/pitch_bracketing.md`.
- **DIAMOND — CLOSED (ran, resolved, kept excluded).** A-MAX 3e7 (30× original): signal resolves
  above zero for f≤0.40, C·N_eff on-line at 500 MeV / 10–30% low at 200 MeV; kept a consistency
  corner (NOT promoted). Retires Fable 3.2's "couldn't fail because it couldn't run." Appendix
  diamond rows updated to 3e7. `data/analysis/abmax_summary.md`.
- **VORONOI-SEED — CLOSED (demotion quantified).** B-MAX +4 seeds: realization scatter 2.5–6×
  the per-proton CI (±20–45% in C·N_eff); demotion confirmed with a measured number (Fable 3.5).

---

## C. Task 1 crosswalk — did each prior-flagged item land?

Every Fable numbered issue and every R0 diagnostic item, with a verdict. (Master-table ID in
brackets links to Section D.)

### Fable — fatal / near-fatal
| Fable | Item | Verdict | Evidence |
|---|---|---|---|
| 3.1 | Abstract headlines pooled −0.92/−0.916 that §8 disowns | **OPEN** [ABS-EXPONENT] | abstract `main.tex:62`; disowned `07_discussion.tex:19`; still headlined `08_conclusions.tex:20` |
| 3.2 | Diamond 1/30th Voronoi stats then excluded | **OPEN** [DIAMOND] | `04_simulation.tex:40–42` (1e6 vs 3e7); excluded `07_discussion.tex:220`, `appendix_configs.tex:69–74` |
| 3.3 | Abstract "confirms to 1%" hides ~2× MSC magnitude uncertainty | **OPEN** [ABS-1PCT] | `main.tex:59`; amplitude −40…−70% under Urban `07_discussion.tex:60–61` |
| 3.4 | Literal DOI placeholder; no computing acknowledgment | **OPEN** [DOI-ACK] | `08_conclusions.tex:51`; ack commented `main.tex:91–96` |
| 3.5 | Single-seed Voronoi contaminates main results | **OPEN (partly mitigated)** [VORONOI-SEED] | disclosed `04_simulation.tex:29`; Voronoi demoted to qualitative `07_discussion.tex:79–97`; still in pooled abstract exponent |
### Fable — major
| Fable | Item | Verdict | Evidence |
|---|---|---|---|
| 4.1 | Novelty margin thin vs Kiedrowski–Vu | **CLOSED-BY-DECISION** [NOVELTY-VU] | no primacy asserted; gated placeholder removed from `01_introduction.tex`; Vu-2021 full text inaccessible, access exhausted (`DECISION_LOG.md` 2026-07-16; `prior_art.md` Flag) |
| 4.2 | Floor deconvolution validated only by a correlation | **OPEN** [FLOOR-3FORM] | quadratic floor `04_simulation.tex:75`; ρ=0.80 correlation `:85–87`; 3rd form untried (R0-6) |
| 4.3 | a(t) energy-loss correlation asserted higher-order, unquantified | **OPEN** [AT-BOUND] | `theory.tex:70–72, 436–439`; exit-E not scored (R0-2) |
| 4.4 | No voxelization convergence for Δκ4 | **OPEN + worse** [CONV-PITCH] | verified: no Δκ4-vs-pitch at campaign cell; see [CONV-PITCH] |
| 4.5 | Material-transfer overreach (2 gyroid pts) + duplicate sentence | **OPEN** [MATTRANSFER]+[DUP-SENTENCE] | 2 gyroid carbon pts `05_results.tex:419–422`; duplicate `:422–428` |
| 4.6 | MSC "robustness" n=4/2-dof but Conclusions overstate | **OPEN** [MSC-ROBUST-OVERSTATE] | careful in `07_discussion.tex:44–53`; but `08_conclusions.tex:22` says "robust to the MSC model" |
| 4.7 | §6 reconstruction numbers setup-specific, abstract generalizes | **OPEN** [RECON-SETUP] | EUDET-specific `impact.tex:15–26`; generalized in abstract `main.tex:64–66` |
| 4.8 | Abstract never says "simulation-only" | **OPEN** [ABS-SIMONLY] | abstract `main.tex:50–67`; caveat only in `07_discussion.tex:236–241` |
### Fable — citations
| Fable | Item | Verdict | Evidence |
|---|---|---|---|
| [45] Kim | electron-backscattering cited as proton-MCS validation | **OPEN** [CITE-KIM] | `references.bib:409–422` ("electron backscattering") cited `04_simulation.tex:128` |
| [46] Fioretti | soft-proton/X-ray-optics cited as proton-MCS validation | **OPEN** [CITE-FIORETTI] | `references.bib:383–396`; same sentence `04_simulation.tex:128` |
| [32] Krah | misattributed skew/kurtosis nuclear-tail claim | **OPEN** [CITE-KRAH] | `references.bib:227` ("Scattering proton CT"); claim `01_introduction.tex:124` |
| Missing | Titt 2008/2015, Ringbæk 2017, Baumann 2020 | **OPEN — STATUS-CHANGED** [CITE-MEDICAL] | all absent from `references.bib`; deliberately withheld under a zero-medical-terms constraint (`docs/REFEREE_CHECKLIST.md` Round-2; `docs/USER_INPUT_NEEDED.md`) |
| Missing | Stolzenberg 2017 (NIM A 845) | **OPEN** [CITE-STOLZENBERG] | absent from `references.bib`; non-medical, addable |
### Fable — minor / special verdicts
| Fable | Item | Verdict | ID |
|---|---|---|---|
| minor | [45]/[46] rescoping | OPEN | [CITE-KIM]/[CITE-FIORETTI] |
| minor | gyroid N_eff(α) commensurability over-confident | OPEN (partly hedged `05_results.tex:390–394`) | [NEFF-COMMENS] |
| minor | two cost conventions §7.1/7.3 unify | **NEAR-CLOSED** — bridging note already at `channel.tex:127–131` | [COST-CONV] |
| minor | [24]/[34] unrefereed preprints mark as such | OPEN | [CITE-PREPRINTS] |
| minor | §7 "who needs this channel" thin | OPEN (3 use cases `channel.tex:95–105`) | [CHANNEL-THIN] |
| minor | length/figure count upper edge | OPEN (11 included figures) | [LENGTH] |
| special | Result 2 partially tautological, offense is presentational | OPEN — theory itself says "exact by construction" `theory.tex:267, 295` | folded into [ABS-EXPONENT] |
| special | Result 1 one-model self-consistency; 7.9% not mere bookkeeping | OPEN | [RESULT1-NUANCE] |

### R0 — repo diagnostic
| R0 | Item | Verdict |
|---|---|---|
| 1 | Voxel convergence pitch gap | **OPEN — verified & worse** [CONV-PITCH] |
| 2 | Energy-loss bound / exit-E not scored | **OPEN** [AT-BOUND] |
| 3 | Prior-art proton-therapy keywords not queried | **OPEN** [CITE-MEDICAL] (deliberate omission) |
| 4 | Reproducibility: DOI + deposit + smoke-test are the gaps | **CONFIRMED** [DOI-ACK]+[SMOKE-TEST] |
| 5 | Exponent double-value | **RESOLVED (direction settled)** [PERIODIC-COMMENT] |
| 6 | Floor third form untried | **OPEN** [FLOOR-3FORM] |
| 7 | USER_INPUT_NEEDED / CT_REQUEST track open items | **CONFIRMED** [USER-INPUT]+[CT-PARKED] |
| 8 | Duplicate sentence 05:~422–428 | **CONFIRMED OPEN** [DUP-SENTENCE] |
| 9 | Diamond 1e6 vs 3e7 exact | **CONFIRMED** [DIAMOND] |
| 10 | Voronoi single-seed; +4 seeds ≈80 core-h vs diamond ≈20 | **CONFIRMED** [VORONOI-SEED] |
| (a) | periodic double-value | = R0-5 [PERIODIC-COMMENT] |
| (b) | LIT_DELTA vs prior_art on koch2024 | **RESOLVED** — koch2024 present (`references.bib:211`) + cited (`01_introduction.tex:102`); `prior_art.md` is the stale doc [DOC-STALE-PRIORART] |

---

## D. Master table — all 44 issues

Sorted **blocking → strengthens → cosmetic**; within each tier grouped by category.
Columns: **ID · issue · source · status(+evidence) · category · agent · phase · priority.**
Agent legend: **G4**=Geant4-compute-session · **AN**=analysis-only-CC · **CV**=citation-verification-needs-websearch ·
**LP**=dedicated-language-pass-CC · **PK**=packaging-CC. Phase legend: **P1**=Phase1 · **AB**=AB-MAX ·
**P2**=Phase2 · **NEW**=needs-new-phase-item.

### ▶ BLOCKING (10)

| ID | Issue | Source | Status / evidence | Category | Agent | Phase |
|---|---|---|---|---|---|---|
| **ABS-EXPONENT** | Abstract + Conclusions headline the pooled free-fit exponent (−0.92 / −0.916) as if a discovered measurement, while §8.1 disowns it as foam-carried and the theory calls the −1 exponent "exact by construction." Presentational overreach. | Fable 3.1 + special-verdict(R2); R0-5-adjacent | OPEN — `main.tex:62`; `01_introduction.tex:75`; `08_conclusions.tex:19–20`; disowned `07_discussion.tex:19–25`; tautology stated `theory.tex:267,295` | structural-manuscript-edit | AN/LP | P1 |
| **ABS-SIMONLY** | Abstract proposes a new measurement channel but never states the work is simulation-only. | Fable 4.8 | OPEN — abstract `main.tex:50–67`; caveat only in `07_discussion.tex:236–241` | structural-manuscript-edit | LP | P1 |
| **ABS-1PCT** | Abstract "Geant4 confirms to 1%" reports the k_eff closure precision but hides the factor-~2 MSC-model dependence of the Δκ4 *magnitude*. | Fable 3.3 | OPEN — `main.tex:59` vs `07_discussion.tex:55–65` (−40…−70% Urban) | structural-manuscript-edit | AN/LP | P1 |
| **DOI-ACK** | Literal `[REPOSITORY URL / DOI --- fill in]` placeholder; no public deposit; computing/acknowledgment block commented out. | Fable 3.4; R0-4 | OPEN — `08_conclusions.tex:51`; `main.tex:74,91–96`; tracked `docs/USER_INPUT_NEEDED.md` | packaging-reproducibility | PK (+user) | P1 |
| **CITE-KRAH** | `krah2020` ("Scattering proton CT", an FBP reconstruction paper) cited for "skew and kurtosis dominated by nuclear tails" — a characterization it does not make (verified false this session + Fable). | Fable [32] + SOURCE-3 | OPEN — `01_introduction.tex:124`; `references.bib:227` | citation-fix | CV (replacement) / AN (rescope) | P1 |
| **CITE-KIM** | `kim2015` ("Validation test of Geant4 simulation of **electron backscattering**") cited as "published Geant4 **proton-MCS** validation literature." | Fable [45] | OPEN — `04_simulation.tex:128`; `references.bib:409–422` | citation-fix | AN | P1 |
| **CONV-PITCH** | No Δκ4- or γ2-vs-voxel-pitch convergence at the campaign 2.5 mm cell. Rect pitch (spc=48, 52 µm) sits in the untested gap between the failed spc=40 (62.5 µm) and first-converged spc=60 (41.7 µm); the **other four topologies run at res=32 = 78 µm, coarser than the entire tested range**; and the paper states the pitch as a uniform "≈52 µm." | Fable 4.4; R0-1; **[NEW]** 78 µm/wording | OPEN + worse — `geom/resolution_convergence.py:28` (f/Var only); `geom/make_campaign_voxels.py:32–33`; paper wording `04_simulation.tex:27` | new-compute + methods-correction | G4 + AN | P2 (amend) |
| **NOVELTY-VU** | Novelty margin depends on Vu & Kiedrowski 2021 (angular deflection in binary Markovian media) NOT reaching a 4th-moment/N_eff scaling; its full text is inaccessible (1-page ANS transactions, members-only). No primacy asserted; residual risk scoped to a stochastic-case overlap only, not the periodic dichotomy or foam-shape boundary. | Fable 4.1; R0-3; `prior_art.md` Flag | **CLOSED-BY-DECISION** (2026-07-16) — access exhausted; primacy placeholder removed from `01_introduction.tex`; `DECISION_LOG.md` + `prior_art.md` Flag | citation-verification + structural | CV | NEW |
| **DIAMOND** | Diamond given 1/30th of Voronoi statistics (1e6 vs 3e7) and then excluded as the unresolved consistency corner — "a test that couldn't fail because it couldn't run." | Fable 3.2; R0-9 | OPEN — `04_simulation.tex:40–42`; `appendix_configs.tex:69–74` (CIs cross zero) | new-compute (honest-reversal branch) | G4 | AB |
| **VORONOI-SEED** | Voronoi fields are single-seed realisations, yet feed the pooled abstract exponent. Mitigated by the §8.2 demotion of Voronoi to qualitative, but the abstract still leads with the pooled (Voronoi-inclusive) value. | Fable 3.5; R0-10 | OPEN (partly mitigated) — `04_simulation.tex:29`; demoted `07_discussion.tex:79–97,223–227` | new-compute (+4 seeds/fill) | G4 | AB |

### ▶ STRENGTHENS-BUT-OPTIONAL (9)

| ID | Issue | Source | Status / evidence | Category | Agent | Phase |
|---|---|---|---|---|---|---|
| **RESULT1-NUANCE** | Result 1 (1.9% closure) is a self-consistency of ONE Geant4 model calibrated in the same model/windowing; the 7.9% uncorrected envelope is not "mere bookkeeping" for the transport-model/design use case. Both nuances need promotion into §5.2/Conclusions. | Fable special-verdict(R1) | OPEN — 7.9% framed as "mismatch, not a width-law violation" `05_results.tex:74–75` | structural-manuscript-edit | AN/LP | P1 |
| **RECON-SETUP** | §6 reconstruction penalties (1.3–1.7× tail, 2.35× loss) are specific to a 6-plane EUDET telescope, σ_hit=5 µm, fL=3 mm, Highland process-noise; the abstract generalizes them without the setup qualifier. | Fable 4.7 | OPEN — `impact.tex:15–26`; abstract `main.tex:64–66` | structural-manuscript-edit | LP | P1 |
| **MSC-ROBUST-OVERSTATE** | Conclusions say the exponent is "robust to the MSC model," but the supporting test is n=4 / 2-dof with intervals so wide they preclude a precision claim (Discussion says exactly this). | Fable 4.6 | OPEN — `08_conclusions.tex:22` vs `07_discussion.tex:44–53` | structural-manuscript-edit | LP | P1 |
| **FLOOR-3FORM** | The all-order floor deconvolution is validated only by a correlation (ρ=0.80); no alternative functional form (a third floor model) was tried. | Fable 4.2; R0-6 | OPEN — `04_simulation.tex:75,85–87`; two forms only (free-interp abandoned, quadratic current) | analysis-only | AN | P1 |
| **AT-BOUND** | The a(t) energy-loss correlation (thicker chords → more downstream energy loss → higher local scattering power) is asserted higher-order but never quantified; per-proton exit energy is not scored anywhere. | Fable 4.3; R0-2 | OPEN — `theory.tex:70–72, 436–439` | analysis (analytic bound) or new-compute (score E) | AN / G4 | P1 |
| **MATTRANSFER** | The material-transfer claim ("transfer directly from printed polymer to detector carbon foam") rests on 2 gyroid-only carbon points at f=0.05, 0.30. | Fable 4.5 | OPEN — `05_results.tex:419–422` | structural-edit (scope down) / optional compute | AN / G4 | P1 |
| **CITE-FIORETTI** | `fioretti2017` (soft-proton scattering in X-ray optics, grazing-incidence keV–MeV) cited as proton-MCS width validation — a very different regime; rescope or drop (keep `fuchs2017`, the one apt proton-MCS validation ref). | Fable [46] | OPEN — `04_simulation.tex:128`; `references.bib:383–396` | citation-fix | AN | P1 |
| **CITE-STOLZENBERG** | Stolzenberg 2017 (NIM A 845, 173) — methodological parent of Poley [21] and (via lineage) the ATLAS ITk work — is missing. Non-medical, so not blocked by the medical-terms constraint. Bibliographic data verified this session. | Fable "missing"; SOURCE-3 | OPEN — absent from `references.bib` | citation-fix | CV (verify) | P1 |
| **CITE-MEDICAL** | Titt 2008/2015, Ringbæk 2017 (modulation-power definition), Baumann 2020 (porous-lung/modulation-power literature) are missing — but were **deliberately withheld** under a standing zero-medical-terms constraint. Needs an author decision, not a mechanical add. | Fable "missing"; R0-3; SOURCE-3 | OPEN — STATUS-CHANGED; `docs/REFEREE_CHECKLIST.md` Round-2 ("NOT added … flagged in USER_INPUT_NEEDED") | citation-fix + author-decision | CV + user | NEW |

### ▶ COSMETIC (25)

| ID | Issue | Source | Status / evidence | Category | Agent | Phase |
|---|---|---|---|---|---|---|
| **DUP-SENTENCE** | Near-duplicate sentence in §5.6: "…floor-dominated small-signal behaviour … excluded from quantitative use (Sec. discussion)" appears twice. | Fable 4.5; R0-8 | OPEN — `05_results.tex:422–424` and `:424–428` | language-only | LP | P1 |
| **PERIODIC-COMMENT** | Stale `% SOURCE` comment gives periodic-only exponents −0.958/−0.907/−1.016; the reproducible periodic-only OLS on the cited data is −0.9735/−0.8908/−1.0156 → −0.97/−0.89/−1.02, matching the body + ledger. The comment's 200/500 values are wrong/unreproducible. | R0-5; **[NEW]** resolution | RESOLVED-direction — `05_results.tex:149–150` vs body `:145` + `claims_ledger.csv` row 4 (both correct) | analysis-only (comment fix) | AN | P1 |
| **AEFF-ROUND** | a_eff/a_Highland at 500 MeV printed as 0.843 in the manuscript but the data give 0.84376 → 0.844 (a truncation, two non-identical values). | **[NEW]** Task-2 | OPEN — `05_results.tex:154`, `07_discussion.tex:30` vs `e2_results_combined.json:13,17` | number-fix | AN | P1 |
| **DEAD-JSON-REF** | `% SOURCE` comments cite `e2_results.json`, which does not exist (only `e2_results.md`). `figs/src/fig_neff_collapse_campaign.py` also reads it and would `FileNotFoundError`. | **[NEW]** Task-2 | OPEN — `05_results.tex:141,160`; `fig_neff_collapse_campaign.py:20` | analysis/hygiene | AN | P1 |
| **PREFACTOR-K** | Same dead-ref comment claims "prefactor_k 0.977–0.987 across energies"; committed per-energy prefactors are 0.908/0.913/0.979/1.393 — not reproduced. | **[NEW]** Task-2 | UNVERIFIED (resolvable only by the missing `e2_results.json`) — `05_results.tex:160` | analysis/provenance | AN | P1 |
| **WIDTH-79** | The "7.9%" nominal-control envelope is not a stored value in either cited JSON; it is recompute-traceable (as-built ⟨t⟩/fL max 1.0787 → 7.9%) but not persisted. | **[NEW]** Task-2 | value correct via recompute, provenance thin — `claims_ledger.csv` row 3; `05_results.tex:74–75` | ledger/provenance | AN | P1 |
| **COUNT-52-50** | The text says "52 configurations" (verified: width closure genuinely spans 52 rows) but the appendix `tab:configs` lists only 50 (diamond f=0.40 & 0.50 at 200 MeV absent), while its caption claims to cover the width_invariance figure. | **[NEW]** Task-2 | OPEN — `05_results.tex:70,99` vs `appendix_configs.tex:33–82`; n=52 confirmed in data | structural/number | AN | P1 |
| **FIG-MECHANISM** | ~~Caption states panel (a)'s bars equal panel (b)'s discrete lengths…~~ **FALSE POSITIVE (closed, no fix):** the audit compared the caption against the archival prototype `fig_mechanism.py`; the manuscript builds from `fig_mechanism.tex` (TikZ), which *does* use 2.2/5.0/9.5 (mean 4.63). Caption is correct as-is; prototype neutralized in `117a378`. | **[NEW]** Task-2 | FALSE POSITIVE — caption verified against `figs/src/fig_mechanism.tex:36–42,126–134` | figure-caption-fix | AN/LP | P1 |
| **LEDGER-COMPLETE** | Some load-bearing numbers are not ledgered: Highland residual span (−5.21…−3.07%), a_eff/a=0.843, print-realism spans, the MSC per-model exponent intervals. `check_ledger.py --scan-tex` lists them as advisory "numbers-not-in-ledger." | **[NEW]** Task-2 | OPEN — `paper/claims_ledger.csv` (31 rows); advisory scan hits `05_results.tex`, `08_conclusions.tex` | ledger | AN | P1 |
| **LEDGER-COMMIT** | `last_verified_commit` is the literal string "working" for 26 of 31 ledger rows (only 5 pinned to a real hash) — provenance column mostly un-pinned. | **[NEW]** Task-2 | OPEN — `paper/claims_ledger.csv` | packaging/ledger-hygiene | AN | P1 |
| **STALE-SCRIPTS** | 8 unused `figs/src/*.py` (their PDFs are never `\includegraphics`'d). Two are hazards: `fig_homog_boundary.py` reads `foam_spotcheck.json` (γ2=1.923, ratio 0.836) — *different numbers* from the committed record (γ2=1.965) the included figures use; `fig_neff_collapse_campaign.py` is broken (reads the nonexistent `e2_results.json`). | **[NEW]** Task-2 | OPEN — `figs/src/{fig_boundary_map,fig_break,fig_break_boundary,fig_floor_correction,fig_homog_boundary,fig_neff_collapse,fig_neff_collapse_2energy,fig_pipeline}.py` | hygiene | AN | P1 |
| **STALE-CAPTIONS** | `figs/CAPTIONS.md` is self-labeled SUPERSEDED and lists stale figure filenames (`fig_neff_collapse_2energy.pdf`, `fig_boundary_map.pdf`) and stale numbers (Fig 3 "7.9%… both energies" vs the manuscript's "1.9%… three energies"). Authoritative captions live in the `.tex`. | **[NEW]** Task-2 | OPEN — `figs/CAPTIONS.md:1–5` | hygiene | AN | P1 |
| **500-EXP-VARIANTS** | Three coexisting "500 MeV pooled exponent" values across floor/repro treatments: −0.911 (full floor, used), −0.948 (short floor), −0.958 (repro). Documented variants, not a defect; manuscript uses the correct −0.911. | **[NEW]** Task-2 | INFO — `e2_results.md:15`, `e2_results_500_shortfloor.md:15`, `results/phase0_repro/e2_results_repro500.md:15` | provenance/info | — | — |
| **AFFORD-208** | The ray-traced N_eff "2.08" (channel prose) is not in `posterior.json`; traceable to the geometry ray-trace record but not the cited file. | **[NEW]** Task-2 | UNVERIFIED-here — `channel.tex:117`; resolves via `geom_consistency.json` | provenance | AN | P1 |
| **CITE-PREPRINTS** | Load-bearing unrefereed items not marked as preprints/white-papers: `kiedrowski2024` (arXiv 2412.19359), `yu2025momentum` (2509.12800), `hohlmann2013` (Snowmass WP), `kose2024` (NUFACT proc). | Fable minor; **[NEW]** name-mapping | OPEN — `references.bib:255–289,428–436,610–620` | citation-fix | AN | P1 |
| **CITE-FEHER** | `feher2022` (thermal-modeling of carbon foams, *J. Therm. Anal. Calorim.*) cited for carbon foam as a detector mechanical support — venue/claim fit is weak. (Also key says 2022; published 2024.) | **[NEW]** Task-4 | OPEN — `01_introduction.tex:18`; `references.bib:321–334` | citation-verification | CV | NEW |
| **CITE-VUENERGY** | `prior_art.md` recommends citing the Vu–Kiedrowski 2021 energy-loss-straggling companion (Trans. ANS 125, DOI 10.13182/t130-36566) as part of the line; not wired. Optional. | **[NEW]** Task-4; `prior_art.md:116` | OPEN — absent from `references.bib` | citation-fix | CV | NEW |
| **NEFF-COMMENS** | The gyroid N_eff(α) chord-commensurability structure (tan α≈1/4) is discussed with more confidence than its "converged against the integrator, not probed with Geant4" shading warrants. | Fable minor | OPEN (partly hedged) — `05_results.tex:390–394` | language | LP | P1 |
| **COST-CONV** | Two cost conventions in §7.1/7.3. A bridging sentence already reconciles them; likely satisfies Fable's "unify." | Fable minor | NEAR-CLOSED — `channel.tex:127–131` | language | LP | P1 |
| **CHANNEL-THIN** | §7 "who needs this channel" rests on 3 surviving use cases; Fable found it thin. | Fable minor | OPEN — `channel.tex:95–105` | structural | LP | P1 |
| **LENGTH** | 11 included figures + long appendices — at the upper edge for JINST. | Fable minor | OPEN — 11 `\includegraphics` across `sections/` | structural | LP | — |
| **LANG-ANTITHESIS** | Pervasive "X, not Y" antithesis cadence (~20 instances). HIGH-CARE: most are load-bearing scope limits. | **[NEW]** Task-3 | OPEN — see Section E | language-only | LP | P1 |
| **LANG-G4REPEAT** | "confirmed directly with Geant4" repeated 3–4× in the intro results enumeration. | **[NEW]** Task-3 | OPEN — `01_introduction.tex:64,70,79,88` | language-only | LP | P1 |
| **LANG-CONNECTIVE** | Mild hollow connective "Finally, we turn to the consequences…" | **[NEW]** Task-3 | OPEN — `01_introduction.tex:85` | language-only | LP | P1 |
| **DOC-STALE-PRIORART** | Internal doc drift: `prior_art.md` lists `koch2024` as "NOT CITED, must-cite," but it is present and cited. `LIT_DELTA.md` is the current record. Not a manuscript defect. | R0-(b) | RESOLVED/info — `data/analysis/prior_art.md:93–96,114` vs `references.bib:211` | hygiene | AN | P1 |

**Separately tracked packaging items (not manuscript defects; part of DOI-ACK/R0-4/R0-7):**
- **[SMOKE-TEST]** `docs/REPRODUCTION.md` is a prose + results-table historical checkpoint; there is **no runnable one-shot smoke-test script**. (packaging · PK · P1)
- **[USER-INPUT]** `docs/USER_INPUT_NEEDED.md` tracks 6 open metadata/decision items (affiliation/contact, DOI, cover-letter fields, acknowledgments, title/keywords, optional specificity). (packaging · user)
- **[CT-PARKED]** `docs/CT_REQUEST.md` — the micro-CT as-built-geometry study (N1) is parked; no open-licensed dataset found as of 2026-07-10; scan spec filed. (info)

---

## E. Task 3 — language & framing catalog (locations only; nothing rewritten)

The manuscript is, overall, in a clean formal JINST register. The tics are narrow and specific.

**Em-dashes are NOT a problem — do not manufacture concern.** Zero Unicode em-dashes; every literal
`---` is in a `%` comment, a section-divider, or a `[BLOCKED]`/`[fill in]` placeholder (the one in
prose, `08_conclusions.tex:51`, is the DOI placeholder itself). No em-dash edits are warranted.

**Dominant tic — "X, not Y" antithesis (HIGH-CARE).** ~20 instances, e.g. `01_introduction.tex:22,29`;
`05_results.tex:75,169,180,193,295,298,306,344,353`; `07_discussion.tex:13,33,76,95,179,240`;
`impact.tex:40,42,54`; `channel.tex:83`. Individually each does real scope-limiting work; the
repetition is what reads as monotone. **Most are load-bearing** ("confirmation, not a precision
measurement"; "validated against Geant4, not against a beam"; "qualitative, not the geometry effect
itself") — a naïve de-hedge would strengthen claims beyond `claims_ledger.csv` support. Thin, not cut.

**Second tic — repeated opener.** "confirmed directly with Geant4" at `01_introduction.tex:64,70,79`
plus "confirmed directly" `:88`. De-duping must preserve the per-result evidence-tier signal.

**Hollow connective.** "Finally, we turn to the consequences…" `01_introduction.tex:85`. (Only one;
the prose is otherwise free of "it is worth noting"/"it should be emphasized" filler.)

**Already-eloquent — PRESERVE (do not touch in a language pass):**
- The dark-field analogy paragraph, esp. "Photons take texture from the second moment; charged
  particles must pay in the fourth" — `01_introduction.tex:47–61`.
- The scale-mixture physical picture — `01_introduction.tex:36–45` and `theory.tex:80–102`.

**HIGH-CARE de-hedge zones (a "de-hedge for eloquence" edit here would over-claim past the ledger):**
`07_discussion.tex:11–25` (confirmation-not-measurement); `05_results.tex:187–194` (no sub-scaling
claim); `07_discussion.tex:79–97` (Voronoi qualitative); `07_discussion.tex:236–241` (simulation
only); `05_results.tex:319–328` (rect-anchored foam claim; gyroid model-predicted).

---

## F. Task 4 — citation completeness sweep (light; no web verification performed)

`references.bib` has 54 entries; `docs/LIT_DELTA.md` records that each was DOI/arXiv-verified before
entry. Beyond the load-bearing refs already flagged, this pass checked title/venue vs the citing
sentence for the remainder.

**Confirmed mismatches (title/venue alone):** `kim2015` [CITE-KIM], `fioretti2017` [CITE-FIORETTI],
`krah2020` [CITE-KRAH] — see Section D.
**Missing:** Titt/Ringbæk/Baumann [CITE-MEDICAL], Stolzenberg [CITE-STOLZENBERG], Vu-energy-straggling
[CITE-VUENERGY].
**Unrefereed preprints/white-papers** [CITE-PREPRINTS].
**Weak fit:** `feher2022` [CITE-FEHER].
**Residual pre-emption risk:** `vu2021angular` full text inaccessible — CLOSED-BY-DECISION, no primacy asserted [NOVELTY-VU] (`DECISION_LOG.md` 2026-07-16).
**Everything else** (Molière/Bethe/Highland/PDG/Geant4 trio/dark-field set/stochastic-transport
lineage/statistics background) reads as apt for its sentence — no further structurally-odd citation
found. This was a title/venue sweep, not a full-text re-verification; the flagged items above still
need a **citation-verification-agent pass with web access** to finalize replacement refs and confirm
the Titt author-order ambiguity noted in SOURCE-3.

---

## G. Task 5 — do Phase 1 / AB-MAX / Phase 2 cover everything?

**Caveat:** the phase prompts are not persisted files; this maps against their restated summaries.

- **AB-MAX — ADEQUATE as-scoped.** Covers DIAMOND (high-stats grid), VORONOI-SEED (+4 seeds/fill),
  and an honest branch that may reverse the demotion/exclusion decisions.
- **Phase 2 — NEEDS AMENDMENT.** Scoped for a rect+gyroid Δκ4-vs-pitch bracketing at the campaign
  pitch gap. Must additionally (a) correct the methods wording (only rectilinear is 52 µm; the other
  four topologies run at 78 µm / res=32, below the tested convergence range) and (b) either extend
  the bracketing to those coarser topologies or justify res=32 for the tail observable. [CONV-PITCH]
- **Phase 1 — NEEDS AMENDMENT.** Its restated scope (exponent reconciliation, Voronoi demotion,
  diamond prose, floor 3rd form, a(t) bound, duplicate-sentence, citation fixes [45]/[46]/[32] + new
  refs, smoke-test + computing-ack) covers many items but **does not yet include 11 items this audit
  adds**: ABS-EXPONENT, ABS-SIMONLY, ABS-1PCT, RECON-SETUP, RESULT1-NUANCE, MSC-ROBUST-OVERSTATE,
  AEFF-ROUND, DEAD-JSON-REF, PREFACTOR-K, COUNT-52-50, FIG-MECHANISM (plus the hygiene set
  STALE-SCRIPTS / STALE-CAPTIONS / LEDGER-COMMIT / LEDGER-COMPLETE / PERIODIC-COMMENT / WIDTH-79 and
  the language items). Phase 1 also cannot mechanically resolve CITE-MEDICAL (constraint conflict).
- **No phase home (NEEDS-NEW-PHASE-ITEM):**
  1. **NOVELTY-VU** — RESOLVED 2026-07-16 CLOSED-BY-DECISION (not verification): full text
     inaccessible (members-only ANS Transactions, access exhausted); closed by asserting no
     primacy — gated placeholder removed from `01_introduction.tex`. See `DECISION_LOG.md`.
  2. **CITE-MEDICAL** — author decision on the zero-medical-terms constraint vs adding the
     porous-lung/modulation-power literature.
  3. **A provenance/hygiene cleanup pass** — most of it Phase-1-absorbable, but currently unassigned
     (dead JSON ref, prefactor_k, stale scripts, stale captions, ledger commit column,
     fig_mechanism caption, CITE-FEHER, CITE-VUENERGY).

---

## H. Summary

- **Total distinct issues: 43** — **10 blocking**, **9 strengthens**, **24 cosmetic**
  (+3 separately-tracked packaging items: SMOKE-TEST, USER-INPUT, CT-PARKED). *(Was 44; corrected to
  43 after FIG-MECHANISM proved a false positive — see Section B2.)*
- **Genuinely new (found only in Tasks 2–4, absent from Fable and R0): 17** —
  AEFF-ROUND, DEAD-JSON-REF, PREFACTOR-K, WIDTH-79, COUNT-52-50, LEDGER-COMPLETE,
  LEDGER-COMMIT, STALE-SCRIPTS, STALE-CAPTIONS, 500-EXP-VARIANTS, AFFORD-208, CITE-FEHER,
  CITE-VUENERGY, LANG-ANTITHESIS, LANG-G4REPEAT, LANG-CONNECTIVE, and the 78 µm/pitch-wording half of
  CONV-PITCH. *(FIG-MECHANISM removed — false positive.)*
- **Prior items that resolved on inspection:** the exponent double-value (direction settled in favour
  of body+ledger; only a stale comment is wrong), the koch2024 doc conflict (already wired), and the
  two-cost-conventions minor (bridging note already present).
- **Phases needing amendment before they run: 2 of 3** (Phase 1, Phase 2). AB-MAX is adequate.
  **3 items need a new phase home** (NOVELTY-VU, CITE-MEDICAL, provenance/hygiene cleanup).
- **Verification anchors clean:** `check_ledger.py` green; 10/10 spot-checked ledger rows match
  their data; 10/11 included figures match their source scripts; no manuscript/reference/analysis
  file edited this session.

*End of catalog. Fix nothing until the phase prompts are amended per Section G.*
