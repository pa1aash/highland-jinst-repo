# DECISION_LOG.md — framing decision history

## ENTRY 3 (Phase 1, 2026-07-10) — PRESENTATION REFRAME: honest-positive + microstructure channel re-opened (current, supersedes Entry 2 on *framing*; physics unchanged)

User-directed (master work order), calibrated "whatever is correct and honest". This
changes **presentation and scope**, not a single number: the physics of Entry 2 (width
theorem, N_eff⁻¹ law, the two boundaries, foam-failure regime) is intact and still leads.

**What changes.**
1. **Tone → honest-positive.** Lead with the three robust pillars as a *protective theorem*
   (width is geometry-blind → every width-based material-budget measurement and homogenised-
   slab model is safe for σ), a *universal parameter-free law* (Δκ4 = 3a²Var(t) ∝ 1/N_eff),
   and *design-rule validity boundaries* (c_break, c_homog). "Broad failure of the
   homogeneous approximation" becomes "homogenisation is exactly half-valid".
2. **Re-open the fourth-cumulant microstructure channel** — the framing `ROADMAP_SOURCE.md`
   and Entry 1 deliberately dropped ("stop selling it as a new imaging channel: circular;
   statistically hopeless"). It returns as a **bounded, explicitly-costed corollary**, not a
   headline "opportunity", with the guards that answer the two prior objections:
   - *"statistically hopeless"* → N3 **quantifies** the feasibility (posterior width on N_eff
     vs proton count) and the cost is stated up front (~10³–10⁶× the width channel).
   - *"circular"* → the paper's own universality law makes **topology class NOT identifiable**
     from the angular distribution; this is stated as a limitation, not hidden.
   - The X-ray dark-field link is an **analogy** (identical cumulant mechanics: photons get
     texture from the 2nd moment, charged particles must pay in the 4th), NOT a claim of a
     deployed imaging system.
3. **Drop medical-physics framing entirely** (Ground Rule 7): no therapy energies, range
   modulators, dose, SOBP, or clinical pCT as motivation. Motivation is detector-physics
   (low-mass supports, printed active detectors, carbon foam). Proton-CT hardware is
   mentioned once, only as an existing single-proton-rate beam source in the feasibility
   subsection.
4. **New pillars to be added as results land** (tier-labelled): M1 track-reconstruction
   impact, M2 orientation dependence, N3 Bayesian metrology, dark-field analogy prose. The
   strength of the "ignoring the tail costs reconstruction performance" statement is set by
   the **measured M1 numbers** (contingency C2 downgrades it to the measured value; never
   inflated).

**Guardrails (why this is not a return to over-claim).** A printed **claim-tier table**
(ANCHORED / PREDICTED / QUALITATIVE) gates every foam-scale and stochastic statement; the
honest-cost statements and topology-non-identifiability are in the abstract-adjacent text,
not buried; C2 governs the impact claim. The anti-fishing guard (Entry 1) and the dropped
FDM-printability claim are NOT reopened.

**Unaffected.** Entry 2's physics direction; all committed numbers; the gated primacy
sentence stays gated pending the `vu2021angular` reading.

---

## ENTRY 2 (S5-reframe, 2026-06-21) — PHYSICS-DIRECTION CORRECTION (supersedes Entry 1; superseded on *framing* by Entry 3)

The S5-audit (commit 53b3106, `data/analysis/DIRECTION_AUDIT.md`) confirmed from
data that Entry 1's directional reading was inverted. This entry records the
correction and the resulting framing; Entry 1 is preserved below as history.

**Keystone evidence (Δκ₄ vs cell, transport + Geant4, fixed topology/f/momentum):**
Δκ₄_actual INCREASES with cell size — rect@100 MeV: 8.08e-9 (3 mm) → 3.33e-9
(0.03 mm); all four (rect/gyroid × 100/1000 MeV) curves monotone; the 5 mm eval
saturates and the fine end → Gaussian. Since the homogeneous model predicts
Δκ₄=0, its error = Δκ₄_actual is LARGE for coarse cells and →0 for fine cells.

**Model-side disentanglement:** cell_break keys on Var(t_act)/Var(t_str) crossing
0.90 as cell shrinks. Var(t_str) is cell-independent; Var(t_act)→Var_str at coarse
cells, →0 at fine cells. ⇒ **homogeneous valid BELOW cell_break (fine), fails
ABOVE (coarse); line-integral valid ABOVE (coarse), fails below.** The two models
are valid on OPPOSITE sides. Entry 1 conflated "line-integral valid above the
break" (true, = SC2) with "homogeneous valid above the break" (false).

**Corrected p\*(d)** (homogeneous fails for pore d at p > p\*(d)), rect/10%:
500 µm > ~111 MeV, 250 µm > ~209 MeV, 100 µm > ~567 MeV (gyroid lower).

**Corrected verdict — foam-failure regime is PRIMARY, momentum-gated.** With the
right direction, foam/print-scale (coarse, 100–500 µm) structure sits ABOVE
cell_break at moderate-to-high momentum, so the homogeneous approximation fails
robustly there (the failure exists across 5–20% thresholds; only the onset p\*(d)
shifts). This supersedes Entry 1's design-rule-as-sole-lead, which rested on the
**mis-specified condition (iii)** (it tested whether cell_break stays strictly
INSIDE the foam band and counted a boundary rising ABOVE the band — i.e. MORE foams
on the failing side — as a robustness FAILURE; that is backwards). NOT over-claimed:
the failure is momentum-gated, finest foams at therapy energies remain averaged.

**Explicitly:** (a) geometry results — Var(t_str) cell-independence, the N_eff
dichotomy, the collapse, and the Geant4 boundary LOCATION — are UNAFFECTED by the
direction correction (straight-chord facts). (b) **FDM-printability stays DROPPED**
(Entry 1 §4 finding, genuinely threshold-fragile). The anti-fishing guard was NOT
reopened: the foam-relevance is robust on corrected-direction physics grounds, not
via a re-fished printability threshold. SC2 is intact and now positioned as the
predictor for the failing regime.

---

## ENTRY 1 (S5-verify, 2026-06-21) — autonomous framing decision [SUPERSEDED by Entry 2 on direction]

Transparent, auditable application of the Phase-4b ROBUST-CRITERION rule to the
**Phase-1 Geant4-confirmed** data (not the transport map alone). The choice is
autonomous; this log makes it fully reproducible. *(Directional wording below is
inverted — see Entry 2; preserved as history. The FDM-printability-fragile finding
and the Geant4 boundary-location confirmation stand.)*

## Inputs (Geant4-confirmed, 100 MeV; data/analysis/confirm_100mev.json)

Break observable = Var(t_actual)/Var(t_straight) (= Δκ₄_TA/Δκ₄_LI; needs no floor
subtraction). Geant4 `tpla` = t_actual. 300k protons/cell, voxel res20, W(100).

| topo | cell mm | ratio_G4 | ratio_TA | ΔVar(G4 vs TA) | Δκ₄_TA in CI |
|--|--:|--:|--:|--:|:--:|
| rect | 1.00 | 0.934 | 0.945 | −1.1% | Y |
| rect | 0.56 | **0.891** | 0.898 | −0.7% | Y |
| rect | 0.30 | 0.824 | 0.821 | +0.3% | Y |
| gyroid | 0.56 | 0.928 | 0.941 | −1.3% | Y |
| gyroid | 0.38 | **0.896** | 0.903 | −0.7% | Y |
| gyroid | 0.20 | 0.810 | 0.808 | +0.2% | Y |

Geant4 reproduces transport's Var(t_act) AND ⟨t_act⟩ (wandering lowers ⟨t⟩ by
−4% rect / −11% gyroid — a real effect, matched exactly). Break onset (ratio=0.90)
in Geant4: **rect ≈ 0.56 mm, gyroid ≈ 0.38 mm** = the transport-predicted 559/376 µm.

## Guard evaluations

### (i) 100 MeV break Geant4-CONFIRMED and step-regime STABLE
- **CONFIRMED: YES.** ratio_G4 ≈ ratio_TA to ≤1.3% at all 6 cells; the break onset
  is directly bracketed at the predicted cell for both topologies.
- **STEP-STABLE: YES.** Same res20 geometry (28 µm voxels), maxStep 0.1 (≈28 µm
  steps, above the S3 0.02 mm floor) vs maxStep 0.01 (≈10 µm steps, below floor):
  **Var(t_act) ΔVar = 0.00%** (the break observable is exactly step-independent);
  Δκ₄ bootstrap CIs overlap (mild, non-significant central drift). Sub-floor cells
  (rect 0.3 @15 µm, gyroid 0.2 @10 µm) match transport identically to above-floor
  cells, independently confirming step-stability of the break observable.
- **(i) = TRUE.**

### (ii) Geant4-confirmed cell_break in carbon-foam band (100–500 µm) at feasible p
- gyroid @100 MeV: cell_break = 376 µm (directly Geant4-confirmed) — **IN band**.
- rect @100 MeV: cell_break = 559 µm (confirmed) — just ABOVE the 500 µm band top.
- **(ii) = TRUE for gyroid** (the TPMS topology, application-relevant for engineered
  printed/foam supports).

### (iii) Foam-band overlap holds across thresholds 5–20% (not a single 10% cut)
From break_sensitivity (10% baseline; c_break in µm), foam-band (100–500 µm) membership:

| topo | p | 5% | 10% | 20% | in-band across 5–20%? |
|--|--:|--:|--:|--:|:--:|
| gyroid | 100 | 630 (above) | 376 (in) | 187 (in) | **NO** (out at 5%, high side) |
| rect | 100 | 1174 (above) | 559 (above) | 271 (in) | **NO** (in only at 20%) |
| rect | 200 | 504 (in) | 260 (in) | 131 (in) | YES — but NOT directly Geant4-bracketed at 200 MeV |

- The only momentum with foam-band overlap robust across the full 5–20% is
  **rect @200 MeV**, whose break (260 µm) was **not directly Geant4-bracketed** (the
  S5-rebuilt 200 MeV Geant4 cells were ≥0.5 mm, above the break; the tracer is
  validated there but the break itself wasn't bracketed at 200 MeV).
- For the **directly-Geant4-confirmed** momentum (100 MeV), the foam-band overlap is
  NOT robust across the full 5–20%: gyroid exits the band on the printable (high)
  side at 5% (630 µm); rect enters only at 20%.
- **(iii) = NOT cleanly satisfied by a directly-Geant4-confirmed point.**

### ANTI-FISHING HARD GUARD (any one true ⇒ do NOT select criterion)
1. **Overlap requires threshold >10%?** YES for rectilinear (foam-band entry needs
   20%). **GUARD TRIPS.** (Gyroid holds at 10%, but see (iii).)
2. Foam band stretched beyond cited 100–500 µm? NO (used the cited band verbatim).
3. Any supporting point not Geant4-confirmed / MSC-unstable? The across-5–20%-robust
   foam point (rect @200 MeV) is **not directly Geant4-bracketed**. (Step regime is
   stable.) **Partially TRIPS** (the robust point is not directly confirmed).
4. FDM-0.5 nozzle overlap (Phase 2): rect@100 c_break ≥ 0.5 mm holds at 5%/10% but
   **FAILS at 20%** (271 µm) — the original headline FDM point is threshold-fragile.

## DECISION

**ROBUST-CRITERION = FALSE.** The break is GENUINELY Geant4-CONFIRMED (real, not
extrapolated; rect 559 / gyroid 376 µm at 100 MeV/10%, step-stable), but the
*printability / foam-band classification is threshold-fragile*: the literal
robustness test (iii) fails for both directly-confirmed topologies (gyroid out of
band at 5%, rect needs 20%), the hard guard trips for rectilinear (overlap requires
>10%), the across-threshold-robust point (rect@200) is not directly bracketed, and
the original FDM-0.5 overlap fails at 20%.

**⇒ HEADLINE = DESIGN-RULE.** Per the rule's design-rule branch: lead with the
safe-averaging bound; report cell_break(p, topology) honestly as the
**Geant4-confirmed but threshold-fragile graded boundary**, with the carbon-foam
pore-band overlap stated as the regime where it would matter (the criterion
reading, §7 secondary).

Note: this is a *much stronger* design rule than the S5 provisional one (which
claimed "sub-printable, no feasible breakdown"). The boundary is now Geant4-
confirmed at carbon-foam / low-FDM scales; only its *printability label* (which
side of a given nozzle/pore size) is threshold- and momentum-dependent. The
criterion reading is real and strong — it is held as the secondary interpretation
because its operational punchline ("breaks at printable scale") does not survive
the 5–20% threshold sweep for a directly-confirmed point.

---

## 2026-07-16 — Phase-1 fix pass: zero-medical-terms constraint REAFFIRMED (CITE-MEDICAL)

The MASTER_AUDIT flagged the missing proton-therapy porous-lung / modulation-power
literature (Titt 2008/2015, Ringbaek 2017, Baumann 2020) as a Fable "missing citations"
item. Reviewed this phase and **deliberately NOT added**, to respect the standing
zero-medical-terms constraint (docs/REFEREE_CHECKLIST.md Round-2). This is a documented,
reaffirmed decision — not a silent gap — and should be re-flagged as "closed by decision,"
not "open oversight," by any future audit. The one non-medical member of that literature
cluster, Stolzenberg et al. 2017 (NIM A 845, the high-resolution-telescope
radiation-length-imaging method), WAS added and wired into the Introduction width-channel
paragraph. Revisit the medical-literature decision only on explicit author instruction.

---

## 2026-07-16 — NOVELTY-VU gate CLOSED BY DECISION (no primacy claim; access exhausted)

**Item.** `vu2021angular` — Vu & Kiedrowski 2021, "Angular Deflection Distribution for
Condensed History Electron Transport in Binary Markovian Media," Trans. Am. Nucl. Soc. 125,
427 (DOI 10.13182/t130-36565). Tracked since Phase 0 as the single residual pre-emption risk
to the kurtosis-scaling result (C1–C3).

**Access attempt (genuine, exhausted).** The full text could not be obtained. It is a
members-only 1-page ANS *Transactions* proceeding; checked arXiv, ANS's own listing,
ResearchGate, Google Scholar, and the authors' University of Michigan pages — none hosts an
open copy. Access is therefore treated as exhausted, not merely deferred.

**Decision.** Close the gate **by decision, not by verification.** We make **no primacy claim**
on the MCS-angular-kurtosis N_eff⁻¹ scaling law — permanently, not pending. The gated
placeholder + blocking comments in `01_introduction.tex` are removed; the related-work
paragraph already distinguishes the Kiedrowski–Vu line on structural grounds
(Markovian/binary-stochastic media is stochastic-only by construction and cannot express the
periodic-vs-stochastic cell-independence dichotomy that is central here, nor the
homogeneous-shape foam boundary), and that argument does **not** depend on the unread paper's
specific content.

**Residual risk (scoped, accepted).** The one unverified possibility is narrow: whether that
single paper's angular-deflection derivation for the **stochastic/Markovian case alone**
overlaps our N_eff⁻¹ law. It does **not** threaten the periodic-vs-stochastic dichotomy or the
foam-shape boundary, which lie structurally outside a Markovian-media-only framework. Because
the manuscript asserts no primacy, nothing in the paper needs defending on this point.

**Referee-response posture.** If a referee raises this specific paper, the honest answer is
"we could not access it and do not rely on it; our positioning distinguishes the
Kiedrowski–Vu line on structural grounds and claims no priority." No access-difficulty
explanation is placed in the manuscript body — that would be an odd defensive aside; the
paper's correctness here is simply that it makes no claim requiring that defence.

**Deliberate, recorded — not a silent gap.** Any future audit should read this as
**closed-by-decision**, not closed-by-verification, and not as an open oversight. Revisit only
if the source later becomes accessible or an author instructs otherwise.

---

## 2026-07-16 — FLAG 3 (affordability .root regen) CLOSED BY DECISION (accepted limitation)

**Item.** `data/analysis/e3_affordability.md`'s fitted-Voronoi cost re-anchor (referee M2) uses
the committed `e2_results_combined.json` for the beam-time figures (`N@10% = N_have*(cif/0.10)^2`,
fully valid from committed data) and the signal-independent width-channel `cif_theta0` for the
cost ratio. The RATIO TABLE's Voronoi rows still carry the earlier f=0.30 `.root`-derived
`cif_theta0`/`cif_k4raw`; refreshing them for f=0.40/0.50 needs a rerun of
`analysis/e3_affordability.py` (its `REP` is already updated to the fitted points) against the raw
`.root` campaign files.

**Decision.** Close by decision, not by regeneration. The raw `.root` files are gitignored and no
compute box is currently provisioned; the manuscript text (~5--8e7 protons, ~10^5x) and
`fig_affordability` are confirmed correct as displayed (beam-time and figure use only the committed
`cif_dk4` + `N`). The stale ratio-table cells are an internal-provenance nicety, not a manuscript
number. This is accepted as a **known, disclosed limitation** (FLAGGED_FOR_REVIEW.md FLAG 3),
recorded here rather than pursued further, by explicit author decision. Do not spin up compute to
resolve it; regenerate only if a compute box is provisioned for other reasons.

**Audit posture.** Read as CLOSED-BY-DECISION (like NOVELTY-VU), not an open oversight.
