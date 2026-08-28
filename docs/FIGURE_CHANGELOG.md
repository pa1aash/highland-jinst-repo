# Figure changelog

## HEP-convention restyle and re-pack (2026-08-27)

Driven by a measured comparison against nine adjacent papers (Larmier JQSRT, Kiedrowski
& Vu, Jansen & Schutze APL, Feher, Weber, Bisanz JINST, Poley JINST, CMS Tracker JINST).
Figure density there splits cleanly: transport-theory papers run 0.22-0.29 figures/page,
JINST instrumentation papers 0.45-0.86.  This manuscript sat at 0.26 -- theory density in
an instrumentation venue.  The conclusion was *not* to pad: the carbon material-transfer
result (`results/M4/carbon.json`) was checked as a candidate figure and rejected, since
two of its four points are floor-dominated and disclosed as qualitative.  It stays a table.

**Frame.**  `figstyle.py` v4 set `xtick.direction: out` and stripped the top/right spines
via `despine()`.  That is a data-journalism idiom.  v5 follows the HEP convention used by
every LHC collaboration (mplhep's ATLAS/CMS sheets): closed four-spine box, ticks inward
on all four sides, minor ticks on.  `despine()` and `panel_title()` are gone.

**Colour.**  Replaced the ad-hoc muted palette with the Petroff colour-vision-deficiency-safe
sequence (arXiv:2107.02270) as shipped by mplhep, one fixed hue per topology.  Schwarz-P
moves green -> purple, which also absorbs the off-palette purple `fig_systematics` had
invented for the Urban MSC model; the two MSC models now separate by marker and value
contrast, never by hue.  The body font stays newtx/Times to match the JINST text -- the one
deliberate departure from mplhep, which is sans only because ROOT is.

**Annotation purge.**  The caption is now the only prose.  Removed, as duplicating the
caption verbatim: `fig_geometry`'s five-line text block and red beam arrow; `fig_boundary`'s
two-headed `>=10^2x` arrow, `5 um sweep floor` and `shape recovery (extrapolated)` labels,
`foam / print pores` band labels and `c_break` label; `fig_impact`'s `void channel, 34%`
leader line and per-marker `x1.4` ratios; `fig_pt`'s `P(t=0)=...` atoms and `designed fL`;
`fig_systematics`'s `derived -1` and `homogeneous: gamma_2 = 0`; `fig_rocking`'s
`prediction only` and `tan alpha = 1/4`; `fig_affordability`'s inline `20%`/`10%` and
`open: sqrt(N) extrapolation`; `fig_mechanism`'s per-ray `t = 7.4 mm, w = 0.20`.
Descriptive panel headers became bare `(a)`/`(b)`, matching every adjacent paper measured.
Direct coloured curve labels became legend entries in `fig_boundary`, `fig_rocking` and
`fig_affordability`.  `fig_neff_collapse_3energy` carried two legends on the paper's
headline panel; they are merged into one.  Every removed value was checked into, or was
already present in, its caption.

**Re-pack.**  `fig_width_invariance` panel (b) -- the parameter-free `y=x` scale-mixture
closure, the mechanism proof of the paper -- was subordinate to a figure titled about
width.  Split out as `fig_scale_mixture` (fig:scale_mixture), shown at 0.78\linewidth.
`fig_systematics` panel (b) was a lollipop chart carrying two numbers (1.97 and 0.90) that
the discussion text already states in prose; dropped, leaving a single panel at
0.62\linewidth.  Active set: eleven -> twelve figures.

**Fixed along the way.**  `fig_systematics` was built at 0.62 x linewidth but included at
`width=\linewidth`, which scaled it 1.61x and would have printed its 8.5 pt labels at
~13.7 pt.  Separately, the four `diamond_*_camp_vox.raw` voxel fields on disk were stale
res-32 leftovers whose committed `.raw.meta` already declared the published res-80 AB-MAX
geometry (240x240x320); `make figures` crashed on the reshape.  Regenerated at
DIAMOND_RES=80, which also un-blocks the build and renders the diamond panel of
`fig_geometry` at its published resolution.


## From-scratch publication redesign (2026-07-12)

- Replaced the mechanism with a native TikZ/PGFPlots figure whose chord lengths,
  weights, component widths, mixture, mean, and tail inset are generated from one
  consistent illustrative model.  Straight rays now match the derivation.
- Rebuilt the topology overview as five matched orthographic vector isosurfaces from
  the unfiltered campaign voxel fields.  Removed raster masks, soft transparency, and
  the renderer-dependent black-band failure.
- Removed the unreferenced pipeline flowchart; reduced the active set to eleven figures.
- Recomputed the $p(t)$ visual from geometric straight chords rather than transported
  particle paths, and put continuum bins and endpoint atoms on one probability scale.
- Made the width/shape contrast the main two-panel evidence figure: all 52 widths close
  to the realised mean path within 1.9%, followed by direct fourth-cumulant closure.
- Redrew validation to show the simulated control-slab Highland thickness trend, and redrew the
  three-energy collapse without the invalid fixed-intercept slope “confidence band.”
- Redrew the validity boundary to separate computed sweep evidence, Geant4 anchors,
  and the threshold-defined extrapolated shape-recovery region.
- Redrew orientation, reconstruction impact, affordability, and systematics with
  shorter annotations, complete uncertainty ranges, and grayscale-safe redundancy.
- Raised the final-display text floor to 8.5 pt and added an automatic text-size lint
  to the shared style.  Every active PDF was reviewed standalone and in the compiled
  JINST manuscript.

## P5 overhaul (2026-07-11)

## Referee round 2 (2026-07-11): explanatory figures added, validation split
- **fig_pipeline (NEW, fig:pipeline):** left-to-right flowchart, inserted after the
  topologies figure. One geometry source feeds three colour-coded lanes: Geant4
  measurement chain (blue) -> measured Delta_kappa4; analytic prediction
  (chord autocov -> Var(t) -> N_eff, black); ray-tracer (green) -> Var(t_act) ->
  boundaries. Measured meets predicted at the N_eff-collapse box; dashed cross-link
  = ray-tracer validation vs Geant4 (2.5/1.0/0.5 mm). Schematic, no data.
- **fig_mechanism (NEW, fig:mechanism):** the scale-mixture concept, inserted in
  Sec 2 after Eq (2.5). (a) proton pencil through a porous slab, rays accumulating
  different solid path t at a common mean (accumulator bars); each kink
  ~N(0,at). (b) marginal = p(t)-weighted sum of narrow+wide component Gaussians =
  peaked/heavy-shouldered vs same-variance Gaussian (dashed); log-tail inset.
  Schematic, illustrative values.
- **fig_validation -> two panels (A2):** (a) NEW solid-slab Highland residual
  (sigma_core/theta_0-1 vs t, 200/500/1000 MeV, 16 mm points annotated; committed
  VALIDATION.md numbers, log-t); (b) the y=x ray-tracer-vs-Geant4 scatter with the
  0.2 mm foam-scale chord-variance-ratio inset RESTORED (Geant4 0.854 vs transport
  0.868, committed values hardcoded to match the caption). Width -> \linewidth.
- **fig_pt (C1):** N_eff panel labels now read the canonical straight-chord N_eff
  from e2_results_combined.json (Table 5 source), so Voronoi reads 9.3 not 9.4.


One line per figure: what changed and why. Global first. Every figure was rebuilt through
the shared style file and then reviewed one-by-one by an independent fresh-eyes pass; the
fixes below include those findings.

**Global (figs/src/figstyle.py v3).** Built at true JINST display width (0.72 x A4 =
15.1 cm and the used fractions), so fonts are true-size; text set in newtx to match the
jinstpub body font; one fixed topology encoding everywhere (rectilinear = red circle,
Schwarz-P = green square, gyroid = blue triangle, Voronoi = orange inverted triangle,
diamond = grey thin diamond); energy by marker fill (200 open / 500 half / 1000 filled);
physics list by marker edge style (WentzelVI solid, Urban dashed); 300-dpi PNG previews
written alongside every PDF.

| Figure | What changed and why |
|---|---|
| fig_geometry (1) | Schematic arrows neutralised (were topology-coloured), scale bar put on a white chip (was invisible on the dark phase), line-integral t annotated on the beam path, kink-fan minimum opacity raised; caption now states that slice-plane solid fraction varies with depth. |
| fig_validation (2) | Highland-offsets panel dropped (three numbers, now in the text); promoted to a single y=x panel with per-point cell-size labels (leader lines where points crowd); axis range extended so no CI is clipped; inset added showing the 0.2 mm foam-scale check on the committed chord-variance-ratio observable (0.854 vs 0.868). |
| fig_width_invariance (3) | Re-plotted on a categorical axis grouped by topology, sub-grouped by fill, energy by marker fill with a visible dodge; +-8% band and unity line; framed opaque legend (was overprinting the band label); leading-zero ticks. Now includes the 1000 MeV periodic points. |
| fig_neff_collapse_3energy (4) | Lower residual panel added (C x N_eff, log-x, pooled-fit 95% CI band) so deviations are visible point by point; per-energy x-dodge so the fill encoding survives overplotting; OLS fit drawn dashed on top of the derived line (was hidden); labelled x ticks 2/3/5/10/20; diamond flagged "excluded from fit" in the legend; truncated lower CIs noted in the caption. |
| fig_boundary (5) | Both panels in micrometres; Geant4 anchors use the physics-edge encoding (filled solid edge = WentzelVI, open dashed = Urban) with a capped, labelled MSC-model bracket replacing the ambiguous connecting line; curves direct-labelled; c_homog drawn as the committed threshold band (gamma2 = 0.1-1); 100 MeV Geant4-confirmed onsets marked for both topologies; caption corrected (the pore band sits above c_homog; c_break crosses it). |
| fig_rocking (6) | Prediction curves resampled at 0.5 deg (the gyroid structure above ~12 deg is converged chord-lattice commensurability, stated in the text); Geant4-run angles shown as rug ticks (the old open markers overstated a Geant4 measurement of N_eff); panel (b) now carries 2000-resample bootstrap 95% error bars with the two series dodged; tilt angle renamed alpha. |
| fig_impact (7) | The theta=0 spike investigated and kept: it is physical (34% of protons through the rectilinear f=0.30 lattice traverse zero material) and is now annotated as the void-channel population; the slab curve is clean. Log-y ranges tightened, 0.1-sigma bin width stated, readable y ticks on the tail panel, integer-k ticks, ratio annotations kept clear of the frame. Reads the tracked f6_hist.json instead of the 159 MB npz. |
| fig_posterior (8) | Flat recovered-value panel cut; single panel of posterior precision vs N for N_eff and f with the 1/sqrt(N) guide offset above the data (was drawn on top of the N_eff series) and series distinguished by marker shape and line style. |
| fig_affordability (9, new) | The affordability curves moved out of the systematics figure into their own single panel in the channel section, with the Geant4 campaign anchors marked, threshold labels moved clear of the curves, and the beam-time top axis. |
| fig_systematics (10) | Rebuilt as three panels: print-realism tornado (tight limits, dominant tolerance pair in red, stated in the caption); periodic-only exponent per energy x physics list with the derived -1 and pooled-fit band (legend handles match the dashed-edge encoding); foam-scale gamma2 bars under both MSC models with value labels. The old inset-inside-a-panel is gone. |

Removed relative to the previous set: the two-panel Highland-offsets figure content (text),
fig_floor_correction (input artifact unrecoverable; methods text retained), and the merged
boundary pair (already consolidated in the previous pass).

## Refinement round (2026-07-11): fresh-eyes fleet on every figure + set-level audit

Global: NEW figure fig_pt (the line-integral distribution p(t), the set auditor's
highest-priority missing figure; data tools/make_pt_hist.py -> data/analysis/pt_hist.json
from the seeded P7 runs). Figure count 10 -> 11 pre-merge; the posterior/affordability
merge (post-campaign, with real subsample bootstraps replacing the law-scaled points)
will bring it to 10.

- fig_geometry: topology-coloured panel titles (seeds the paper-wide colour key), panel
  letters (a)-(f), opaque scale-bar chip, schematic redrawn with a real longitudinal
  rectilinear slice and the ray's solid crossings highlighted in red (t = sum of
  highlighted segments); ray row chosen to cross strut bodies.
- fig_pt (NEW): p(t) for rect/gyroid/voronoi f=0.40 at 200 MeV; shared mean line,
  N_eff labels, void-channel atoms annotated; 0.4 mm display rebin of the 0.1 mm artifact.
- fig_validation: inset boxed on white (axis-label confusion fix), Geant4 marker now
  carries its bootstrap uncertainty (+-0.03, from the committed gamma2 1.965+-0.068),
  fonts >=8pt, tick formats harmonised.
- fig_width_invariance: diamond + thin-flagged Voronoi point INCLUDED (the `thin` flag is
  a Delta-kappa4 QC cut, not a width cut; caption's "every configuration/five topologies"
  now true; no quoted number changed, max dev stays 7.9%); +-8% label moved onto the band;
  markers 5.0pt.
- fig_neff_collapse_3energy: thin-flagged point drawn faint + disclosed; diamond extra
  x-dodge (clears the Voronoi f=0.50 outlier pair); legend swatches bottom-half fill
  (matches data); 8pt annotations; caption now discloses the +-5% energy dodge, the
  beyond-range diamond pair, and names the pooled (200+500) OLS.
- fig_boundary: GROUND-UP REDESIGN (author flagged "a mess"): both panels share one log
  cell-size y-axis; pore band one continuous strip; panel (a) = gamma2 profile (x=gamma2)
  with 3 open WentzelVI Geant4 anchors, MSC cluster/legend/regime-words CUT (MSC story
  lives in fig_systematics); panel (b) = boundary map with c_break multipliers as line
  labels, c_homog band recoloured neutral grey + labelled rectilinear-only, invented
  geometric-mean midline REMOVED, 100 MeV onsets open markers at ~100 MeV, and the
  ">= 2 orders of magnitude" gap arrow as the payoff.
- fig_rocking: alpha>10deg shaded "transport prediction only"; tan(alpha)=1/4 annotation
  at the commensurability peak; legend 8pt. (Text fix: N_eff 2.1->4.0 over 0-10deg, 4.4 is
  the >=12deg plateau.)
- fig_impact: slab long-dashed (greyscale), unit Gaussian dotted; spike leader retargeted
  to the spike; k=5 ratio label moved clear of the line; p_void now read from
  results/M1/f6_hist.json (computed from the pencil run tpla; hardcode removed).
- fig_systematics: panels reordered to prose order (a=exponent, b=foam gamma2, c=tornado);
  exponent panel markers all open with physics-by-edge-style only (fill/energy collision
  removed); tornado rebuilt with cross-config min-max whiskers (tolerance visibly reaches
  -18/+15% so the red "dominant" story is true), tolerance merged to one two-sided row,
  rows sorted by largest shift, symmetric xlim, labels unabbreviated.
- fig_affordability / fig_posterior: PENDING post-campaign merge into one two-panel
  figure; posterior points to be replaced by REAL subsample bootstraps at 1e5/1e6/3e6
  with 1e7 as a marked extrapolation (critic finding: current points are one 200k-event
  bootstrap rescaled by the very 1/sqrt(N) law the guide line displays).

## D10 reframe (2026-07-11): collapse figures re-rendered on the seeded full-floor campaign
After the blind multi-agent adjudication resolved the collapse exponent (DEVIATIONS D10),
two figures were regenerated from the fresh data and one panel redesigned:
- fig_neff_collapse_3energy: reads the fresh e2_results_combined.json + e2_results_m3_1000.json;
  dashed OLS fit now -0.916 (was -0.983) and rides above the parameter-free line at high
  N_eff; bottom C*N_eff panel shows the periodic cluster on 1.0 and Voronoi f=0.50 pulled to
  1.22/1.26. Caption fixed: four thin Voronoi points excluded (was "one"), slope stated.
- fig_systematics panel (a): redesigned. Was periodic-only WVI-vs-Urban absolute exponents
  from the sparse (n=4) pre-seed e5 subset, which no longer matched the fresh headline. Now
  plots the fresh periodic-only WentzelVI exponent at 200/500/1000 MeV (-0.97/-0.89/-1.02,
  n=12 each, matching Table 2 and the text) with the derived -1 line and the pooled-fit band;
  the MSC-model shift (<0.05) is stated in text. Panels (b) foam gamma2 and (c) tornado
  unchanged.
- appendix_configs (new Table 5, longtable): per-config dk4[CI] + C*N_eff for all 50 rows,
  inserted after the notation appendix; renders across two pages, primary build 0 overfull.

## Professional-clarity pass (2026-07-11, same day): aesthetics doctrine applied set-wide
Author verdict on the previous state: confusing/unprofessional. Root causes addressed:
sentences on the canvas, small type, half-empty axes, legend/label overload.
- figstyle: type scale raised (ticks 9pt, axis labels 10pt, legend 9pt, base 9.5pt),
  data lines 1.6pt; annotation doctrine codified in the header (<=2 short in-axes labels,
  no sentences, no data-crossing leaders, one legend max, direct labels for <=3 series,
  no half-empty ranges).
- fig_pt: REDESIGNED as three stacked small multiples (linear density per panel, filled
  steps, void atoms as bold ticks with printed probabilities, one shared mean line).
- fig_boundary: panel (a) given its own data range (half-empty shared axis removed);
  panel (b) stripped of the two-sentence annotation and long labels (multipliers to the
  caption/equation); onsets tag shortened; gap arrow label now ">= 10^2 x".
- fig_rocking: legend removed (direct curve labels); shading lightened.
- fig_systematics: (a) in-axes note removed, legend to empty upper-left; (b) angled model
  labels, zero-based y; type raised throughout.
- fig_validation: in-inset value texts removed (caption carries 0.868/0.854).
- fig_collapse: hero-line label shortened.
- fig_geometry: schematic tag shortened, ray crossings heavier (3.4pt).
- fig_affordability: per-anchor "measured" labels, larger dots.
All eleven figures rebuilt; every one re-inspected at 300 dpi.

---

## Phase-5 packaging flag (logged 2026-07-16, audit ID LENGTH)

The manuscript carries 11 included figures + two appendix longtables — at the upper edge of
JINST norms. NO action taken this phase (content is not cut). Phase 5's final packaging pass
should reconsider whether 1–2 supporting figures (e.g. fig_systematics or fig_rocking) could
move to supplementary material to bring the count down, rather than cutting content now.

---

## P3 figure-count recommendation (2026-07-16, audit ID LENGTH)

Current set: **11 figures, 40 pages, 2 appendix longtables** — at the upper edge for JINST
(which has no hard figure cap, so this is acceptable, not a violation). AB-MAX added no figures
(it updated fig_neff_collapse in place). Recommendation:

- **Keep as-is is defensible.** JINST imposes no figure limit; all 11 earn their place.
- **IF a referee or the page count flags length, move exactly two SUPPORTING figures to
  supplementary material** (bringing the main set to 9, all primary-result-carrying):
  1. **fig_systematics** — the MSC-model + print-realism robustness stress-tests. It supports
     §8.2, whose Table (tab:systematics) already carries the numbers; the figure is corroborative,
     not a primary result.
  2. **fig_affordability** — the fourth-moment channel statistical cost + parameter recovery. It
     supports the §7 fourth-cumulant-channel corollary (a secondary contribution), not Results 1-3.
- **Do NOT move** the eight primary-result figures: mechanism, geometry, validation,
  width_invariance, neff_collapse_3energy, boundary, impact, pt.
- Decision deferred to the author at submission (JINST vs NIM A supplementary handling differ).
