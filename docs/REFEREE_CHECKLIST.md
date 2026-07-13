# Hostile-referee checklist (R1-R7)

Each row is a likely referee objection and the exact manuscript location that preempts it.
Section numbers refer to the JINST build (main.tex): 1 Introduction, 2 Theory, 3 Targets,
4 Simulation, 5 Results, 6 Impact on track reconstruction, 7 Fourth-cumulant channel,
8 Discussion, 9 Conclusions, Appendix A Notation.

| # | Anticipated objection | Where the manuscript preempts it |
|---|---|---|
| R1 | "Simulation only, no experimental data." | Framed as a validated-simulation methods study, not a data claim (cover letters + Sec. 8 Limitations, "Simulation only"). Engine and transport tool validated against Highland and against each other in Sec. 5.1 (`sec:validation`, fig_validation); physics list locked and stated (Sec. 4, `sec:sim`). Micro-CT route to as-built data filed in `docs/CT_REQUEST.md`. |
| R2 | "The fourth-cumulant effect is too small or statistically inaccessible to matter." | Reach quantified, not asserted: bootstrap recovery gives the proton count for a target precision (Sec. 7.3 `sec:metrology`, fig_affordability b: $N_\mathrm{eff}$ to 2.6% at the simulated $3\times10^6$-proton anchor and 1.4% at the explicitly extrapolated $10^7$ point). The simulated reconstruction cost is reported separately through tail, track-loss, and impact-parameter penalties (Sec. 6 `sec:impact`, tab:impact). Channel cost is stated plainly (1e3-1e6x the width channel, Sec. 7.1 `sec:afford`, fig_affordability a). |
| R3 | "This is just known Moliere tail physics; where is the novelty?" | Novelty scan and prior-art delta documented (`docs/LIT_DELTA.md`); Sec. 1 Related work distinguishes the closest works (`yu2024mst` caps the signal as noise; `yu2025momentum` runs the same cumulant mechanics with momentum mixing, the opposite role; `vu2021angular`/`kiedrowski2024` are Markovian-media transport, no periodic dichotomy, no fourth-moment law). New content: width-invariance theorem (Sec. 5.2, Result 1), parameter-free N_eff^-1 law (Sec. 5.3, Result 2 + Sec. 2), the two validity boundaries (Sec. 5.4), and the intrinsic Moliere floor explicitly modelled and subtracted (Sec. 4) so the excess is geometry-induced. |
| R4 | "The collapse exponent is driven by a few points, has a wide CI, or is MSC-model-dependent." | Estimator choice stated and defended (OLS primary, WLS secondary, Birge-inflated bootstrap CI; Sec. 5.3 + tab:collapse per energy). High-N_eff small-signal points are disclosed with wide CIs and not treated as slope anchors; diamond is excluded as the $N_\mathrm{eff}\to\infty$ corner. MSC dependence is tested on a matched four-configuration periodic subset: the WentzelVI and Urban OLS intervals overlap and are compatible with the derived $-1$ within their stated uncertainty (Sec. 8.2, fig_systematics b). The third energy and wide-cell scan establish energy universality and periodic scale invariance (Sec. 5.3). |
| R5 | "Voxelization, step size, or geometry resolution creates the effect." | Convergence checked (step x0.5, voxel x2); the transport-aware ray-tracer (no voxels, no steps) reproduces full Geant4 (Sec. 5.1). Foam-scale failure is anchored on the rectilinear lattice with full Geant4 at a resolvable 0.2 mm cell, not extrapolated (Sec. 5.4); the smooth-TPMS foam-scale point is labelled resolution-limited and transport-predicted. The qualitative failure survives both MSC models (fig_systematics c). Fine-cell gamma2 is stable to <5% across 3x step and 2x sample count (Sec. 5.4). |
| R6 | "Beam divergence or momentum spread fakes the kurtosis." | Quantified in Sec. 5.7 (`sec:beamsys`): Gaussian beam optics carry zero fourth cumulant (shift <=1.9%); momentum spread adds one but is common-mode and cancels in the structured-minus-control subtraction (shift <=2.7%). The silicon target-out check confirms the telescope kappa4 subtracts cleanly (Sec. 6). |
| R7 | "The homogeneous approximation is fine in practice; the width is all anyone measures." | The width channel is explicitly protected after realised-path calibration (Result 1). The boundary figure shows that the foam/print band is at least two orders of magnitude above the extrapolated shape-recovery envelope, and the reconstruction-impact section quantifies the simulated consequence of ignoring the tail. The evidence tier for every claim is collected in `tab:tiers`. |

## Cross-checks

- Every numeric claim in the manuscript has a ledger row (`paper/claims_ledger.csv`, `tools/check_ledger.py` green).
- Symbols consistent with Appendix A (`tab:notation`); tilt angle is alpha, kink angle theta.
- Build clean: 0 undefined refs, 0 overfull boxes, no line numbers (JINST jinstpub + JHEP.bst).
- A blind mathematical review verified every derivation step (see STATUS.md, 2026-07-11); its
  findings were fixed, including the M2/M4 floor-coverage correction (DEVIATIONS D8).
- Reproduction status and deviations: `docs/REPRODUCTION.md`, `DEVIATIONS.md` (D7: fresh
  seeded re-run of the 200+500 MeV headline campaign).

## Round 2 (2026-07-11): blind-referee report mapped to fixes
- Foundational MCS cites (Highland/Lynch-Dahl/PDG/Moliere/Bethe/Gottschalk/Fruhwirth): now
  cited at eq:a, the Moliere-floor section, and the intro (they were in the bib but uncited).
- Eq (5.1) y_rms convention: stated exactly as the artifact computes it (full-depth solid
  wander, sqrt(aL^3/3); analysis/break_map.py); f=0.40 sweep stated.
- Fig 3 residuals: mechanism identified and artifact-backed (as-built mean line-integral;
  pt_hist.json mean_t_over_fL; voronoi 1.079 vs ratio 1.080); stat errors stated.
- WLS-vs-OLS: estimator dependence disclosed with the leverage argument (24/31 points span
  N_eff 2.1-5.6) + periodic-only refits (-0.99..-1.05, all bracket -1) as the leverage-free check.
- Abstract: 95%-interval label, gamma2 1-2.2 with depth + MSC-band conditioning,
  c_homog identified as a threshold-defined transport extrapolation below the sweep,
  track loss 2.3x (artifact 2.346).
- Reproducibility: protons/config, voxel pitch, beam sampling, Voronoi realisation count,
  bootstrap conventions, ray-tracer algorithm now in section 4. Per-configuration appendix
  table: DONE (D10 resolved) -- Table 5 (longtable, 50 configs, per-row dk4[CI] + C*N_eff),
  inserted after the notation appendix in both wrappers.
- Collapse exponent honesty (was the biggest exposure): DONE via blind multi-agent
  adjudication (DEVIATIONS D10). Paper now separates the law (k_eff=1.00+/-0.01 on measured
  variance) from the straight-chord-N_eff summary (free slope -0.92), states periodic
  consistency with -1, and shows the full per-config closure table. No "brackets -1 at every
  energy" claim survives; 1000 MeV (foam-free) brackets -1 and is labelled as such.
- Acceptance-window: DONE 2026-07-11. Full chain re-run at 4/5/6 sigma_core
  (tools/w_sensitivity.py -> data/analysis/w_sensitivity.json); dk4 <8% (4s) / <20% (6s),
  gamma2 <2% / <12%; sentence in section 4.3 + ledger row w_window_systematic.
  Hadronic-elastic-floor sentence: DONE (section 4.6, inclusive-floor argument).
  Nuclear-inelastic handling sentence: DONE (section 6, acceptance-cancellation argument).
- Proton-therapy lung literature: NOT added (violates the zero-medical-terms constraint);
  flagged in USER_INPUT_NEEDED for the author's decision.
- Fig fixes (2.35/2.3 rounding, sigma-ratio definition, pull wording, Fig-2 inset, Fig-9
  circularity): applied. Posterior real-bootstrap rework: DONE (D9; genuine resamples at
  1e5/1e6/3e6, results/N3/posterior.json; merged into fig_affordability panel b).
