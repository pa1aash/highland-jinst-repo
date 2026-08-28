# Referee briefs — R1, R2, R3

Prepared during the gate remediation. **No manuscript text was changed for any of these.**
Each is a question a referee is likely to ask, the honest answer from what is actually in the
repository, and — for R1 and R2 — the numbers under the alternative choice, computed here so
they do not have to be derived under review pressure.

Every number below was recomputed directly from the committed data during this pass, not
copied from the pre-submission audit. Where the audit's framing did not survive that
recomputation, it is said so explicitly.

---

## R1 — Voronoi `N_eff` is measured on a 7.5 mm block; the beam illuminates 2.5 mm

**The question.** `N_eff` for the periodic families is justified by unit-cell periodicity: any
cell is representative, so averaging over the block is exact. A stochastic Voronoi foam has no
such periodicity. `N_eff` is computed over the full 3×3-cell, 7.5 mm block, while
`sim/campaign.py` sets `/mcs/gun/spotXY 2.5 mm`, so the beam illuminates one cell — one ninth
of the area the collapse abscissa was computed on. Is the x-axis measured on the wrong ensemble?

**The premise is correct and confirmed.** On the one committed Voronoi field
(`voronoi_f40_c2.5_camp_vox.raw`, f = 0.40):

| quantity | value |
|---|---|
| block (7.5 mm, 3×3 cells) `N_eff` | **9.320** |
| nine 2.5 mm sub-cells, `N_eff` span | **5.890 – 14.471** |
| central sub-cell `N_eff` | **9.454** |

The beam demonstrably sees the central sub-cell: its as-built fill is 0.4107, and the
Geant4-realised fill for that run (`tpla_mean`/L) is **0.4105** — agreement to **0.05%**. The
block-wide fill is 0.4000, which is 2.6% away. So the illuminated region is the central patch,
not the block, and the sub-cell spread is a factor of 2.5. The periodicity argument genuinely
does not transfer.

**But the consequence is small, and it does not point the way the audit suggested.** Switching
the abscissa to the illuminated crop moves this configuration by only **1.4%**:

| | block | central crop |
|---|---|---|
| `N_eff` | 9.320 | 9.454 |
| `C·N_eff` | 0.9610 | 0.9749 |

Two things follow. First, the correction moves `C·N_eff` **toward** unity, so it slightly
*improves* the closure. Second — and this is the part that matters for the shallow-slope
question — it moves the point **to the right** on the `N_eff` axis. On a negative slope, that
makes the all-topology fit marginally *shallower*, not steeper. The crop/block choice therefore
**cannot** be the explanation for the shallow all-topology exponent; it works in the wrong
direction. The manuscript's stated explanation (the stochastic foam's realised path variance
exceeds its straight-chord estimate at high fill) is not displaced by this.

**Honest limitation.** Only the f = 0.40 Voronoi field is committed, so this is quantified at
one fill. The 5.89–14.47 sub-cell spread means the 1.4% block-to-crop agreement is a property
of this realisation, not a guarantee. At f = 0.50, which also enters the fit, it is unchecked.

**Recommended answer.** Concede the point of principle — the block ensemble is not justified by
periodicity for a stochastic medium — state the measured 1.4% shift and that it moves the wrong
way to explain the slope, and note that a full re-derivation on illuminated crops at every fill
requires regenerating the f = 0.20/0.30/0.50 fields.

---

## R2 — Restoring the four QC-passing diamond rows moves the free exponent to −1.00

**The question.** Figure 5's QC rule has three gates (non-positive `Δκ₄`, CI ≥ 30% of |`Δκ₄`|,
fewer than 5×10⁵ events). Four diamond rows pass all three and are still excluded. The internal
record (`RUN_COMPLETE.md`) gives a fit-aware reason — "promoting it would distort the clean
periodic fit" — while the appendix states exclusions are computed "before and independently of
the collapse fit". Does the exclusion manufacture the result?

**The sensitivity, recomputed here.** My OLS replication reproduces the published fits first
(periodic-only −0.9331 vs published −0.932; all-topology −0.9164, R² 0.9898 vs published −0.916,
R² 0.990), so the numbers below are on the same footing:

| fit | n | slope | R² |
|---|--:|--:|--:|
| periodic only (published) | 24 | **−0.9331** | 0.9843 |
| periodic + 4 diamond rows | 28 | **−1.0016** | 0.9936 |
| all-topology (published) | 28 | −0.9164 | 0.9898 |
| all-topology + 4 diamond | 32 | −0.9713 | 0.9899 |

Restoring diamond moves the periodic exponent by **−0.068**, from −0.933 to **−1.002**, and R²
*improves* from 0.984 to 0.994.

**Why it moves so much.** The four rows sit at `N_eff` = 12.47 and 19.07, well outside the
periodic span of 2.07–5.55. They are a long lever arm on a log–log fit, which is exactly why
they are consequential rather than incidental.

**The direction is the strongest defence.** Including the excluded points moves the slope
*toward* the derived value of −1, not away from it. The exclusion therefore costs the paper its
cleanest agreement with its own theory; it cannot be exclusion manufacturing a result. It does,
however, dissolve the §8.1 argument that the free slope excludes −1 at ~2σ — with diamond in,
the free slope sits essentially *on* −1.

**Also note.** Those four rows carry `thin: true` flags that contradict the QC rule applied to
their own stored CIs (verified: exactly 4 of 40 rows are self-inconsistent this way; the other
36 are consistent). The AB-MAX rerun updated `dk4` and its interval but the flags were never
recomputed. The exclusion is defensible on the separate structural ground that diamond is the
floor-dominated `N_eff`→∞ corner — which is what the manuscript argues in §5.3 — and Figure 5's
caption has now been corrected to disclose that a structural exclusion is applied in addition to
the three gates.

**Recommended answer.** Report the −0.933 → −1.002 shift as an explicit robustness note, state
that it moves toward theory, and justify the diamond exclusion structurally (floor-dominated,
1–8% of raw κ₄) rather than statistically. Decide separately whether to refresh the stale flags;
doing so changes which rows enter the fit and is a physics decision, not a bookkeeping one.

---

## R3 — "Width-based methods are geometry-safe" holds for κ₂, not for a Gaussian core width

**The question.** Result 1 is stated on the second cumulant κ₂ and is used to reassure the
radiation-length-imaging community that their measurements are safe on structured modules. But
the committed rows carry a *second* width estimator, `width_ratio` = σ_core(struct)/σ_core(solid),
and it is not geometry-blind at all.

**Recomputed from the committed rows, at f = 0.20:**

| topology | `width_ratio` @ 200 MeV | @ 500 MeV | @ 1000 MeV |
|---|--:|--:|--:|
| Schwarz-P | 0.5295 | 0.5292 | 0.5288 |
| rectilinear | 0.6346 | 0.6343 | 0.6325 |
| gyroid | 0.8360 | 0.8357 | 0.8347 |
| diamond | 0.9214 | 0.9225 | — |
| Voronoi | 0.9950 | 0.9947 | — |

The core width varies by nearly a **factor of two** across topologies at fixed fill, while being
energy-independent to **≤0.2%** over a factor of five in kinetic energy. Energy-independence at
that level means this is pure geometry, not a statistical or transport artefact. It is the same
physics as Result 2 — the non-Gaussian shape — read in the *core* of the second moment rather
than in the fourth cumulant.

So both statements are true simultaneously, and they are not in conflict:

- κ₂ (the full second cumulant) **is** geometry-blind — `R_width` closes to 1.9% across all 52
  configurations. Result 1 is correct as stated.
- σ_core (a fitted Gaussian core width) is **strongly** geometry-dependent.

**The open question, which is a literature judgment and not a repository query:**

> Do the radiation-length-imaging analyses cited here — Stolzenberg et al. 2017, Koch et al.
> (ATLAS ITk), the CMS Phase-2 tracker measurement, and the DESY multi-GeV electron work
> (Jansen & Schütze, Poley et al., Arling & Gregor) — estimate material budget from the **full
> second cumulant / RMS** of the kink distribution, or from a **fitted Gaussian core width**
> (or a truncated/tail-robust width, which behaves like the core)?

If they use the second cumulant, Result 1 protects them exactly as the manuscript claims. If any
of them fit a Gaussian core, **the protective framing inverts for that method**: at f = 0.20 a
Schwarz-P and a Voronoi structure of identical areal density would return core widths differing
by a factor of 1.9, which would read as a factor-1.9 error in inferred material budget.

This cannot be settled from the repository. It needs someone to read the analysis sections of
those six papers and determine the estimator each actually uses. **This is the single highest-value
outstanding item in the referee-exposure set**, because the answer determines whether one of the
paper's two headline claims is stated at the right generality.

**Compounding wording issue (worth fixing whichever way the above resolves).** Table 5's caption
in `impact.tex` describes the σ-ratio as "tail-robust core widths", while the body text on the
same page correctly calls the analogous campaign quantity the "second cumulant". Those are the
two different estimators above. Whatever the literature answer turns out to be, the manuscript
should not use the two names interchangeably.
