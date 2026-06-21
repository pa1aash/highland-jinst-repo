# DIRECTION_AUDIT.md — cell_break / homogeneous-approximation validity direction

**Session S5-audit (2026-06-21). Diagnosis only — NO paper edits, NO framing
change, NO Geant4 recompute (one CPU-light transport eval at 5 mm). The committed
HEADLINE's directional claim is examined against the code and existing data; the
audit was run open (could confirm or refute).**

## VERDICT: the inversion is CONFIRMED. The committed direction is BACKWARDS.

The homogeneous (Highland) approximation is valid for **fine** cells (cell <
cell_break) and **fails** for **coarse** cells (cell > cell_break) — the opposite
of the committed "safe to average for cell ≥ cell_break." A foam of pore d is
non-Gaussian **above** the momentum p\*(d), not below.

---

## PHASE 1 — what cell_break keys on (from the code)

`analysis/break_map.py`, verbatim:

```python
# ratio_at():
va = np.var(r["t_actual"], ddof=1)
vs = np.var(r["t_straight"], ddof=1)
rs.append(va / vs)                      # ratio = Var(t_actual)/Var(t_straight)

# break_cell():  curve sorted DESC in cell; target = 1.0 - THRESHOLD (=0.90)
if r0 >= target and r1 < target:        # first crossing BELOW 0.90 as cell shrinks
    ... return interpolated cell
```

**cell_break is keyed on `ratio = Var(t_actual)/Var(t_straight)`**, and is the cell
at which `ratio` first falls **below 0.90** as cell **decreases**. So:
- large cell → `ratio ≈ 1` (Var_act ≈ Var_str);
- small cell → `ratio < 0.90` (Var_act < Var_str, wandering reduces the spread);
- **cell_break sits on the small-cell side of the ratio≈1 plateau.**

### 1b — which model is valid on which side (code as evidence)

The geometry-induced excess 4th cumulant of the kink angle is a Gaussian scale
mixture: Δκ₄ = 3a²·Var(t). Three models:
| model | predicts Δκ₄ | uses |
|--|--|--|
| homogeneous (Highland) | **0** (uniform mean density, no path spread) | — |
| line-integral / scale-mixture (paper's tool) | 3a²·Var(t_straight) | straight chord |
| truth (transport / Geant4) | 3a²·Var(t_actual) | wandering path |

`Var(t_straight)` is **cell-independent** (data: ≈11.67 rect / ≈6.28 gyroid at every
cell); `Var(t_actual)` → Var_straight at large cell, → 0 at small cell. Therefore:

- **cell > cell_break (coarse, ratio≈1):** Var_act ≈ Var_str → truth ≈ line-integral
  prediction → **line-integral model VALID; homogeneous INVALID** (its error
  3a²·Var_act is at maximum).
- **cell < cell_break (fine, ratio<0.9):** Var_act → 0 → truth → 0 → **homogeneous
  VALID** (Δκ₄→0, Gaussian); **line-integral INVALID** (over-predicts by
  3a²·(Var_str−Var_act)).

**cell_break is the LINE-INTEGRAL model's lower validity limit and simultaneously
the HOMOGENEOUS model's upper validity limit — the two models are valid on
OPPOSITE sides.** The committed framing conflated "line-integral valid above the
break" (true, and what SC2 shows) with "homogeneous valid above the break" (false).

---

## PHASE 2 — keystone direction check (Δκ₄ vs cell, with numbers)

### 2a — Δκ₄_actual (transport) vs cell, fixed (topology, f=0.40, momentum)

rectilinear @ 100 MeV (from `e0_break.json` grid; Var_str cell-independent ≈11.67):

| cell mm | 3.0 | 1.0 | 0.5 | 0.2 | 0.1 | 0.03 |
|--|--|--|--|--|--|--|
| Var(t_act) | 11.51 | 11.03 | 10.38 | 8.68 | 6.97 | 4.74 |
| ratio | 0.99 | 0.94 | 0.89 | 0.74 | 0.60 | 0.41 |
| **Δκ₄_act** | **8.08e-9** | 7.74e-9 | 7.29e-9 | 6.09e-9 | 4.89e-9 | **3.33e-9** |

gyroid @ 100 MeV: Δκ₄_act 4.39e-9 (3 mm) → 2.12e-9 (0.03 mm).
rectilinear @ 1000 MeV: 1.35e-12 → 1.08e-12. gyroid @ 1000 MeV: 7.35e-13 → 6.17e-13.

**TREND (all four curves): Δκ₄_actual DECREASES as cell shrinks ⇒ INCREASES with
cell size.** ⇒ the homogeneous error (= Δκ₄_actual, since homogeneous predicts 0)
grows for COARSE cells ⇒ **homogeneous valid BELOW cell_break — the inversion is
real.**

### 2b — limit sanity (new 5 mm transport eval + fine end), γ₂ = 3·Var(t_act)/(fL)²

rectilinear @ 100 MeV:
| cell mm | 5.0 | 3.0 | 1.0 | 0.1 | 0.02 |
|--|--|--|--|--|--|
| ratio | 0.990 | 0.985 | 0.944 | 0.592 | 0.361 |
| γ₂_act | 2.183 | 2.168 | 2.082 | 1.304 | 0.797 |

The coarse end **saturates** (5 mm ≈ 3 mm ≈ 1 mm: ratio→1, Var_act→Var_str, γ₂ max
≈2.18) and the fine end **→ Gaussian** (γ₂ falls toward 0 as Var_act→0). gyroid
identical in shape (γ₂ 1.19 → 0.52). **Coarse = strongly non-Gaussian; fine →
Gaussian (homogeneous becomes valid).**

### 2c — confirmed direction (one sentence)

**When the MCS lateral wander over the depth, y_rms(p) = (L/√3)·θ₀(p), grows to
order the cell size (fine cells / low momentum), the proton samples many cells and
averages the structure out (Var(t_act)→0, Gaussian, homogeneous VALID); for coarse
cells / high momentum it resolves individual chords (Var(t_act)→Var(t_straight),
strongly non-Gaussian, homogeneous FAILS).**

**This CONTRADICTS the committed HEADLINE**, which states the homogeneous
approximation is "safe to average for cell ≥ cell_break" and that foams are
affected "below" certain momenta. Both the cell-direction and the momentum-direction
are inverted in the committed text.

---

## PHASE 3 — corrected re-derivation (interpretation only; geometry untouched)

### 3a — correctly-oriented homogeneous-validity map

Homogeneous predicts Δκ₄=0, so its fractional error is the true excess kurtosis
γ₂_act = 3·Var(t_act)/(fL)² (fL=4 mm). γ₂ rises monotonically with cell, saturating
at the coarse value γ₂^max = 3·Var(t_straight)/(fL)² (≈2.19 rect, ≈1.18 gyroid) and
falling toward 0 at fine cells. The homogeneous approximation is "good to X%" only
where the structure is wandering-averaged, i.e. **cell below the ratio-defined
cell_break(p)**; above it the error sits near the (large) coarse-cell plateau.

### 3b — corrected foam-overlap p\*(d): homogeneous FAILS for foam pore d at p > p\*(d)

(d > cell_break(p) ⟺ pores not averaged ⟺ homogeneous error large; cell_break
decreases with p, so the condition is p > p\*(d). From `break_sensitivity.csv`.)

| threshold | topo | p\*(500 µm) | p\*(250 µm) | p\*(100 µm) |
|--|--|--|--|--|
| 5%  | rect   | 202 MeV | 420 MeV | >1000 MeV |
| 5%  | gyroid | 124 MeV | 243 MeV | 694 MeV |
| 10% | rect   | **111 MeV** | 209 MeV | **567 MeV** |
| 10% | gyroid | <100 MeV | 148 MeV | 376 MeV |
| 20% | rect   | <100 MeV | 108 MeV | 268 MeV |
| 20% | gyroid | <100 MeV | <100 MeV | 183 MeV |

Reading: **a foam of pore d is non-Gaussian (homogeneous fails) for p ABOVE p\*(d).**
At 10% this reproduces the audit's predicted ~500 µm → ~110 MeV and ~100 µm → ~570 MeV.
"<100" = fails at all feasible momenta (≥100 MeV). This is the OPPOSITE momentum
sense to the committed "coarse foams affected below ~[p] MeV."

### 3c — corrected criterion/design-rule verdict (does it flip?)

**YES — the verdict flips toward CRITERION for the foam/printed regime.** With the
correct direction, printable and foam-scale pores (~100–500 µm) are COARSE relative
to y_rms at moderate-to-high momentum, so they sit ABOVE cell_break and the
homogeneous approximation **fails robustly**: across thresholds 5–20% a
representative 250 µm foam has homogeneous failing for p above ~108–420 MeV (rect) /
<100–243 MeV (gyroid) — the failure always occurs within the feasible range; only
the onset momentum shifts with the threshold. (Contrast S5-verify's
"robustness" test, which required cell_break to stay strictly INSIDE the band and
counted a boundary rising ABOVE the band — more foams affected — as a failure; that
is the mis-specification this flip corrects.)

**Corrected headline candidate (for the reframe session, not executed here):**
*"For 3D-printable and foam-scale porous detectors — whose pores (~100–500 µm) are
coarse relative to the MCS lateral-wandering scale at moderate-to-high momentum —
the homogeneous-density (Highland) approximation FAILS and the internal structure
imprints an N_eff-governed excess kurtosis, line-integral-predicted and
Geant4-validated. It is recovered only for sub-wandering (fine) structure or at low
momentum (y_rms ≳ pore). The result is thus a robust validity CRITERION above
p\*(d): coarse ~500 µm foams above ~110 MeV, ~250 µm above ~210 MeV, fine ~100 µm
above ~570 MeV (rect, 10%); the safe-averaging design rule holds on the fine /
low-momentum side."* The FDM-printability angle stays dropped (genuinely
threshold-fragile, §4 of DECISION_LOG); this flip concerns only the foam-relevance
direction.

### 3d — geometric results CONFIRMED UNAFFECTED

`Var(t_straight)` is cell-independent for periodic lattices (data: ≈11.67 rect /
≈6.28 gyroid at every cell) and `N_eff_exact = f(1−f)L²/Var(t_straight)` is built
from the **straight-chord** quantity — both are straight-chord geometric facts,
computed without any wandering. The N_eff dichotomy (periodic cell-independent,
stochastic ∝1/cell) and the collapse plot are therefore **untouched** by this audit;
the audit's scope is strictly the wandering/break DIRECTION (interpretation of which
side each model is valid on), not the geometry.

---

## PHASE 4a — correction manifest over committed artifacts

Every directional claim that the Phase 2–3 evidence implies is inverted. (Proposed
corrected wording shown; NOT applied this session.)

| # | file:loc | CURRENT (committed) | CORRECTED (implied) |
|--|--|--|--|
| 1 | `paper/main.tex:53` (abstract) | "homogeneous … is safe to average whenever the internal cell size **exceeds** a validity boundary … **below which** wandering smears the line-integral picture" | safe to average whenever the cell is **below** cell_break (wandering averages the structure); **above** cell_break the structure imprints a measurable N_eff kurtosis |
| 2 | `paper/main.tex` (abstract, foam) | "for **low-momentum** probes of foam-scale supports the internal geometry becomes a measurable correction" | for **moderate-to-high-momentum** probes (p > p\*(d)); coarse 500 µm foams above ~110 MeV, fine 100 µm above ~570 MeV |
| 3 | `paper/sections/05_results.tex:29-30` | "For any cell size safely **above** c_break the homogeneous approximation **is valid**" | for any cell safely **below** c_break the homogeneous approximation is valid; above c_break it fails and the line-integral/N_eff model applies |
| 4 | `05_results.tex:10` heading | "The safe-averaging boundary (design rule)" | keep boundary; safe-averaging is the **fine-cell / low-p** side — reframe as the validity boundary with the criterion (coarse side) co-equal |
| 5 | `05_results.tex:50` (SC2) | "For cells well **above** c_break, Δκ₄_G4 agrees with the line-integral prediction" | **CORRECT as-is** — line-integral IS valid above the break; leave unchanged |
| 6 | `paper/sections/07_discussion.tex:28` | "**low-momentum** protons probing foam-scale … geometry makes the distribution non-Gaussian" | **moderate-to-high-momentum** protons (p > p\*(d)); low momentum averages it out |
| 7 | `07_discussion.tex:21-31` (secondary) | foam-scale breakdown as §7 secondary reading | per reframe brief: this is the robust, Geant4-confirmed reading → belongs in §5/abstract, not §7 |
| 8 | `STATE.md:7-10` HEADLINE | "below an internal cell set by the lateral-scattering scale, full Geant4 transport departs … safe-averaging bound for cell ≥ boundary" | departs **above** the cell scale; safe-averaging holds for cell **≤** cell_break; coarse/foam structure (cell > cell_break) is where homogeneous fails |
| 9 | `STATE.md:19` | "criterion — boundary reaches foam scale at **≤~150 MeV**, where geometry begins to matter" | geometry matters at **≥ p\*(d)** (foam-dependent: ~110–570 MeV), i.e. ABOVE, not below |
| 10 | `DECISION_LOG.md:77-84` | condition (iii) treats boundary rising above the foam band as a robustness FAILURE; design-rule sole lead | (iii) mis-specified (symmetric band-exit); corrected → foam-relevance robust → criterion co-equal/primary (see this file §3c) |
| 11 | `data/analysis/foam_overlap.md:3,10` | "cell_break ENTERS the band … sweeps THROUGH the band" (relevance = inside band) | relevance = cell_break **≤** pore (homogeneous fails for foams coarser than the break); momentum sense is p **>** p\*(d) |
| 12 | `data/analysis/break_sensitivity.md:25` | "criterion bites if cell_break ≥ nozzle (break at/above a printable feature)" | FDM-printability stays dropped (fragile); not a directional fix, no change needed beyond the drop |

**Not inverted / confirmed correct:** the SC2 result (#5), all geometry
(Var(t_straight) cell-independence, N_eff dichotomy, collapse — Phase 3d), the
Geant4 confirmation of the boundary LOCATION, and the FDM-printability-is-fragile
finding (it stays dropped).

## STOP

This is the examination before the corrected reframe. The inversion is confirmed
with code + numbers; the criterion/design-rule verdict flips toward criterion for
the foam/printed regime; geometry is unaffected; the manifest above lists every
artifact needing a directional correction. **No paper edits, no framing change, no
HEADLINE rewrite made this session** — only the honesty flag (Phase 4b) is added,
pending user review.
