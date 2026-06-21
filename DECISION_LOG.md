# DECISION_LOG.md — S5-verify autonomous framing decision

**[DIRECTION UNDER AUDIT — see `data/analysis/DIRECTION_AUDIT.md`; the current
directional wording (homogeneous valid above cell_break; foams affected below
momenta) is DISPUTED and was confirmed inverted by the S5-audit data check. The
design-rule-vs-criterion verdict below is affected: with the corrected direction
the foam-relevance reading flips toward criterion. NOT yet rewritten, pending the
corrected reframe. The Geant4 confirmation of the boundary location and the
FDM-printability-fragile finding stand.]**

Transparent, auditable application of the Phase-4b ROBUST-CRITERION rule to the
**Phase-1 Geant4-confirmed** data (not the transport map alone). The choice is
autonomous; this log makes it fully reproducible.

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
