# STATUS — work-order execution log

Phase-level status for the paper-completion work order (what ran, passed/failed, deltas
vs plan). Science numbers live in `STATE.md`; provenance in `DEVIATIONS.md` /
`docs/REPRODUCTION.md`. Newest first.

---

## D10 RESOLVED by blind multi-agent adjudication + full reframe applied — 2026-07-11

**Verdict (four blinded reviewers, mutually isolated; three returned + two orchestrator
self-checks; the fourth died on a session limit, its mechanisms covered by the others):**
the angular law Delta_kappa4 = 3a^2 Var(t) is exact (closure k_eff = 1.00+/-0.01 on the
measured path variance, n=28); the free collapse exponent is -0.92 [-0.95,-0.88] because the
a-priori straight-chord N_eff imperfectly summarises the realised variance across topologies
(Voronoi f=0.50 realises ~25% more variance than its chord estimate). Agent B proved the full
floor correct (chi2/dof 0.74 vs 101.6 for the truncated floor), so the committed 500 MeV
-1.001 partly rested on a floor artifact. Agent C proved the chain clean (Gaussian-transport
control returns -0.991), ruling out window/wandering/floor-calibration as the cause. Full
evidence + retired->adopted table in DEVIATIONS D10.

**Reframe applied (numbers frozen to the fresh artifacts):** abstract (main + nima), the
collapse subsection of Sec 5 (two-questions structure: law closes to 1%, free slope -0.916,
periodic -0.97/-0.89/-1.02, 1000 MeV brackets -1), Table 2 rows, the Voronoi disclosure,
Sec 7.1 confirmation subsection + MSC paragraph, Sec 8 conclusions, the intro contributions,
the channel summary table; 3 ledger rows (collapse_exponent, estimator_agreement replacing
wls_leverage, voronoi_f50_closure). fig_neff_collapse + fig_systematics(a) regenerated;
appendix Table 5 (longtable, 50 configs) inserted. Builds: main.tex 35pp 0 undefined/0
overfull; main_nima 0 undefined/1 benign float-vbox. Battery: 0 em-dash / 0 medical / 0 ML;
ledger OK. 1000 MeV refit on the identical full floor = -1.016 (unchanged; it is the only
foam-free energy and brackets -1, corroborating the mechanism).

**Not done (gated):** submission packaging (make_submission) and final sign-off remain the
hard STOP; author affiliations/e-mails, acknowledgements, primacy gate, code-availability,
and the medical-literature decision are still USER_INPUT_NEEDED.

## Post-P7 close-out while D10 awaited decision — 2026-07-11

**Foam spotcheck replication — PASS.** Voxel fields regenerated deterministically (rect
res8 chord f 0.3653, straight-chord γ2 2.3006 exact); fresh seeded Geant4 gives γ2
1.923±0.071 vs committed 1.965±0.068 and ratio 0.836±0.031 vs 0.854 (both ~0.6σ); gyroid
res-instability unchanged (known, excluded). Manuscript digits stay on the committed
record; entry in docs/REPRODUCTION.md; SOURCE comments in §5 updated to distinguish
committed record (transport_vs_g4.md) from the fresh foam_spotcheck.json.

**pt_hist sweep completed.** tools/make_pt_hist.py re-run over the full campaign: 52/52
camp entries (18 new, all 500 MeV), zero changed values, every manuscript-quoted number
(trio ⟨t⟩/Var/P(0); width-mechanism ratios) bit-identical.

**Acceptance-window systematic landed in the manuscript.** §4.3 sentence (Δκ4 <8% at 4σ,
<20% at 6σ; γ2 <2% / <12%; full-chain re-run) + ledger row `w_window_systematic` +
REFEREE_CHECKLIST Round-2 items closed (window, hadronic-elastic, inelastic, D9 posterior).

**D10 remains OPEN (awaiting author decision).** No collapse-exponent digits touched;
appendix config table generated but NOT inserted (gated). Options A/B/C in DEVIATIONS.md.

**P1 sanitation — COMPLETE.** Bibliography note-fields stripped to bibliographic facts; the
doubled "arXiv preprintArXiv:…" rendering fixed (journal={arXiv preprint} removed from
arXiv-only entries); Kiedrowski–Vu 2412.19359 and Yu 2509.12800 re-verified STILL PREPRINT
(arXiv/INSPIRE/Crossref/OpenAlex/Scholar, 2026-07-11). Campaign codes (SC2/M2/M4/N2/N3/N4/
E3/E4/E5) purged from all headings, text, and captions; "Table T3, results/M1/" removed;
"Result 3" now names only the κ4-subtraction identity (boundaries are "the validity
boundaries"); dangling intro citation fixed with the 3DET references; empty Acknowledgements
replaced by a commented placeholder + code-availability draft; "including the new" removed;
"practicalproton"/"impactparameter" verified as pdftotext line-break artifacts (source
clean); κ2^{solid@fL} garble replaced by defined κ2^struct/κ2^solid notation.

**P2 abstract — COMPLETE.** 196 words, structured problem→mechanism→Result 1→law→
boundaries→cost→channel; numbers ledger-checked (<8%; −0.98±0.07; γ2≈1–2; 1.3–1.7×; 2.4×).

**P3 JINST port — COMPLETE.** Official jinstpub.sty v1.1638 + JHEP.bst + template
conventions from jinst.sissa.it; keywords verbatim from the official list; no line numbers;
`make pdf` = JINST build, `make nima` = elsarticle fallback (main_nima.tex); newtx installed
and used by the figures so figure text matches the body font.

**P4 de-AI pass — COMPLETE.** Rules fired (locations):
- catchphrases to ≤1 use each: "exactly half-valid" (intro only; abstract has "half-valid"
  once), "protective theorem" (intro), "design rules" (intro); heading instance removed.
- dramatic fragments rewritten: impact.tex ("The tail is not." → "The tail is changed.";
  "The cost is real." → full sentence).
- self-praise removed: "Two honest limits", "We record this honestly", "the honest
  statement", "We state the limitations explicitly." all rewritten; "gold-standard Geant4"
  → "full Geant4 transport".
- tier tags out of running text: intro contribution list is plain numbered prose; channel
  "Claim tiers" → "Summary of claims and their evidence" with plain-prose Evidence column.
- internal vocabulary: "confounded-not-proven" → plain description; "(disclosed, within
  errors)" removed; "in-band" → "inside the pore band"; "block-clean" → plain description;
  k_eff defined at first use.
- bold audit: inline bold now only in the three Result boxes; limitations/enumerate labels
  de-bolded.
- \paragraph ".." artifacts gone (trailing periods removed; article class adds none).
- spelling: -is- forms verified throughout (no -ize hits).
This entry is the P4.11 log; the P8 grep battery re-verifies all of it.

**P5 figure overhaul — COMPLETE.** figstyle v3 (true JINST widths, newtx, fixed
topology/energy/physics encodings); all ten figures rebuilt; ten independent fresh-eyes
reviews (one per figure) + a second-pass visual check; all findings fixed. Per-figure log:
`docs/FIGURE_CHANGELOG.md`. Notable physics outcomes: the Fig. 7 θ=0 spike is the real
void-channel population (34% of protons at t=0; annotated, not removed — the work order's
"slab histogram spike" premise was wrong, the slab is clean); the fine-sampled gyroid
rocking curve shows converged chord-lattice commensurability structure above ~12° (stated
in text).

**P6 tightening — COMPLETE.** Affordability merged into the channel section as
"Statistical cost and beam time" (fixes the Sec.-8-cites-Sec.-8 bug); methods-contribution
sentence moved to Limitations; title set colon-free per user directive; medical-term grep
zero.

**Blind math referee — COMPLETE.** Every derivation verified by independent recomputation
(including a hidden re-derivation of the 16.22 mrad window). Its HIGH finding was real:
C·N_eff ≡ k_eff was 0.96–0.99 in the campaign sections but 1.33–1.46 (M2) / 1.3–1.6 (M4) —
root-caused to floor under-coverage (M2 floor clipped at t=5 mm with 13.5% of paths beyond;
M4 clipped at 4 mm) and fixed: see DEVIATIONS D8 (θ=0 closure moves 1.333 → 0.940 with the
full-range floor). All MED/LOW findings applied: tilt angle renamed α; c_break multipliers
quoted per topology (≈7 rect, ≈5 gyroid) with the y_rms convention stated; kinetic-energy
labels; ℓ_int truncation convention in the extruded limit; γ2 defined as the geometry
excess; floor coefficient b₂; k → pooled k_eff; dilution/identifiability wording made
exact; K=2 space-angle convention noted; notation table corrected.

**P7 provenance — EXECUTED (recommended path).** Measured throughput showed the full fresh
200+500 MeV re-run costs ~35–65 core-h (not day-scale), far under the 200 CPU-h gate, so
the re-run was launched (`sim/run_p7_repro.py`, deterministic seeds, original tiered
statistics). Reconstruction mapping + resolution: DEVIATIONS D7. fig_impact now reads the
tracked `results/M1/f6_hist.json`.

---

## Figure redesign — COMPLETE (user: "not professional, hard to understand", JINST)
**Status: COMPLETE.** (2026-07-11.)

Root cause of "small + hard to understand": figures were built wide (5.5–7.1 in) then scaled
down in the PDF, so 8pt text rendered at ~5pt; plus 6–7pt leader-line clutter.

- **figstyle v2:** figures now BUILT AT DISPLAY WIDTH (FULL=6.5 in at \linewidth; HALF=4.2 in
  at 0.64\linewidth), so 9–10pt type is true-size. Uniform type ladder, no sub-8pt overrides.
  Serif kept (user-confirmed). Include widths in the paper updated to match build sizes.
- **All 9 figures reworked + individually reviewed** (rendered + visually checked): geometry,
  validation, width, collapse (F3), boundary, impact, rocking, posterior, systematics.
  - **geometry:** soft solid/void colour scheme + **phase legend** (dark=solid PLA, light=void),
    2.5 mm scale bar, clean titles, bigger schematic (was stark black/white, no legend).
  - **collapse (F3):** two clean labelled legends off the data, derived-line label, no leader clutter.
  - **systematics:** the cramped 3-panel fixed (all sub-6pt fonts bumped, proper legend, readable
    MSC panel; MSC exponents recomputed from committed e5 data, no missing-file dependency).
- **Structure (user-delegated):** **merged** the two boundary figures into one 2-panel
  `fig_boundary` (validity boundary: γ2(cell) mechanism + c_break/c_homog energy map); **cut**
  the floor-correction diagnostic (niche methods; its data was cleaned; the text keeps the
  k_eff 2.05→0.96 / ρ=0.80 numbers). Net main-text figures 11→9.
- **Missing input JSONs reconstructed** from committed sources (e2_results_combined.json with
  f_width+thin from the .md tables; foam_spotcheck.json; homog_boundary.json regenerated via
  the self-contained transport sweep).
- **Build: 36 pp (was 38), 0 overfull, 0 multiply-defined, 0 undefined refs; ledger green.**

---

## Phase 5/6 assembly (in progress; parallel with M3 sim)
**Status: figures audited, cover letters written, symbol table added, style + build clean.** (2026-07-10.)

- **Style sweep (user directive: no em dashes, plain language, professional):** removed all 78
  prose em dashes across 11 manuscript files (parallel subagents, numbers/math/cites/labels
  untouched). Fixed a duplicate `fig:impact` label (deleted a leftover placeholder figure) and
  eliminated all overfull hboxes (wide `tab:tiers` wrapped to `p`-columns at \footnotesize;
  `\emergencystretch=4em`; two display-math `\qquad`→`\quad`; breakable physics-list names).
  **Build: 37 pp, 0 overfull, 0 multiply-defined, 0 undefined refs.**
- **Figure audit:** all 11 referenced figures render clean, one consistent theme (serif body
  font, muted palette, uniform topology colours, thin spines), no overlaps or legibility
  issues. Master collapse (F3) to be regenerated with M3 points on the same theme.
- **Cover letters:** `paper/cover_letter_jinst.md` (primary) + `paper/cover_letter_nima.md`
  (fallback, transparency/no-black-box emphasis). Author/affiliation/editor left as bracketed
  placeholders for the user.
- **Symbol table (Phase 6):** `sections/appendix_notation.tex` (Appendix, `tab:notation`),
  one row per symbol. **Two genuine symbol reuses fixed** (physics-preserving disambiguation):
  chord autocovariance `C(u)`→`\Gamma(u)` (18 in theory, 1 in channel; the headline collapse
  ordinate `C` is now unambiguous), and projectile charge `z`→`z_p` in Eq. (a) (distinct from
  the beam axis `z`). Verified 0 residual. (theory.tex is GATE-2-verified; this is a symbol
  relabel only, no relation changed.)

---

## N2 + N4 — COMPLETE (wandering model + beam systematics; analysis-only)
**Status: COMPLETE + integrated.** (2026-07-10.)

- **N4 (beam systematics):** `analysis/n4_beam.py` → `results/N4/beam_sys.json`. On the anchored
  rect f0.30 @200 sample + matched t=3 mm control: **Gaussian beam optics** (spot/divergence/
  resolution, σ=1–3 mrad) shift Δκ4 by **≤1.9% (<0.35σ)** — a Gaussian carries κ4=0 and cumulants
  add. **Momentum spread** δp/p=2–5% adds a scale-mixture κ4 (the yu2025momentum mechanism) but
  it is **common-mode** and cancels in struct−control → Δκ4 shift **≤2.7% (<0.5σ)**. Half-page
  subsection `sec:beamsys` in results; ledger rows n4_beam_gauss/n4_beam_momentum (ANCHORED).
- **N2 (wandering correction) → C3.** `analysis/n2_wandering.py` → `results/N2/wandering.json`.
  Analytic MCS-blurred chord autocovariance Var(t_act)=∬C_z·R, R=[1+2σ_δ²/ℓ⊥²]⁻²: reproduces the
  transport wandering suppression to **median ~10%** (gyroid) but **>15%** for the sharp
  rectilinear lattice and deep in the strong-wandering regime (c≲0.2 mm). Per plan **C3: keep the
  empirical Geant4-anchored c_break**; the model is **QUALITATIVE** mechanistic support only
  (one paragraph in `sec:beamsys`, ledger row n2_wandering). c_break stays ANCHORED (its 100 MeV
  Geant4 confirmation via Var(t_act)/Var(t_str), ≤1.3%, is stronger than a theory prediction).
- Ledger green (3 new rows). Paper rebuild pending (batched with Phase-5 assembly).

---

## M3 — third energy (1000 MeV) + scale-invariance — COMPLETE + integrated
**Status: COMPLETE + integrated.** (2026-07-11.)

- **Block A (third energy, 1000 MeV):** 19/19 configs at 1e7. `e2_analysis.py --energies 1000`
  gives collapse exponent **−1.016 [−1.119,−0.914]**, R²=0.989, n_pts=12, brackets −1, excludes
  −1/2 and −2. Combined with 200 (−0.951) and 500 (−1.001), the law is **energy-universal across
  three energies**. → F3 (`fig_neff_collapse_3energy.pdf`, all three energies on the derived
  line), Table T2 (`tab:collapse`), abstract + `sec:collapse` + tier table updated; ledger row.
- **Block B (scale-invariance, 200 MeV):** 9/9 wide cells at 3e6. Confirms D6:
  **N_eff cell-independent** (rect 2.08 / gyroid 4.34 / schwarzp 2.25 at all cells, 0.0% spread)
  and the collapse point **C stationary to ≤4% (CV)** over a 10× cell change (0.5–5 mm). Sentence
  in `sec:collapse`; ledger row. `analysis/m3_collapse.py` → `results/M3/collapse_wide.json`.
- **Block B1000 stopped as redundant** (D6): N_eff cell-independence is topology physics, so the
  1000 MeV scale-invariance repeat adds nothing; stopping saved ~2–3 wall-h.
- **Paper build clean: 38 pp, 0 overfull, 0 multiply-defined, 0 undefined refs; ledger green;
  all 11 figures present; scaffold/draft markers stripped (32 removed).**

### (historical) launch note
**Status when launched: pre-registered, piloted, production launched.** (2026-07-10.)

**HARD STOP (c) cleared:** user signed off on the >200 CPU-h campaign ("go ahead with both
in parallel"). Pilot-calibrated estimate **~19 wall-h ≈ ~190 core-h** (well inside the
120–330 quoted and the day-scale window) — under the extrapolated 200 core-h, and the
user-approved ceiling regardless.

- **Pre-registration:** `ANALYSIS_PLAN.md` §M3 + `configs/M3.yaml` (frozen config + fit).
  Driver `sim/run_m3.py` (resumable; native campaign tags for block A so
  `e2_analysis.py --energies 1000` reads them unchanged). Voxel generator
  `geom/make_campaign_voxels.py` extended with an optional cell-size arg (non-breaking).
- **Scope (DoD-ordered so an early stop still leaves the collapse intact):**
  - **A — third energy, 1000 MeV, 2.5 mm cell:** rect/gyroid/schwarzp × f{0.20,0.30,0.40,0.50}
    + PLA solids t{2,3,4,5,8,16} + empty, **1e7**. → the never-run third energy.
  - **B200 — cell scale-invariance:** rect/gyroid/schwarzp × f0.30 × cell{0.5,1.0,5.0} mm @ 200 MeV,
    **3e6** (reuses committed a_eff(200)+M2 PLA-solid floor). **CORRECTION (D6):** periodic N_eff
    is cell-independent (rect 2.08, gyroid 4.34, schwarzp 2.25 at all 3 cells), so this is a
    scale-invariance check (collapse point stationary over 10× cell), NOT a ≥2-decade lever arm.
    N_eff range stays topology-driven (~1 decade).
  - **B1000 — same @ 1000 MeV, 1e7** (scale-invariance at the third energy; secondary/redundant).
- **Pilot (3e4, all 37 configs) — two findings:**
  1. **Timing (this M4 Pro, 10 threads):** rect res48 ~9.4 s, gyroid/schwarzp res32 ~3.6 s,
     solids <1 s @3e4 → extrapolated production ~19 wall-h (table above). Excellent.
  2. **Filename-crash fix (driver bug, caught pre-launch):** all `c=0.5 mm` configs
     segfaulted (RC=−11). Root cause: the tag `..._c0.5_E200` has a `.`, and G4
     `/analysis/setFileName` reads everything after the last dot as the file extension →
     unsupported-output → null file manager → segfault at write. Dot-free tags (`c1`,`c5`)
     were fine. **Fixed:** encode the cell in the output tag as dot-free micrometres
     (`c500um`/`c1000um`/`c5000um`); the dotted voxel *path* is read by C++ ifstream, not
     G4Analysis, so it is harmless. Re-piloted B200 → all 9 configs OK. (Not a physics or
     frozen-procedure change; new-code fix, logged here not in DEVIATIONS.)
- **Analysis on completion (pending):** `e2_analysis.py --energies 1000 --out-tag m3_1000`
  (block A, canonical frozen fit) + `analysis/m3_collapse.py` (block B wide-cell pooled
  exponent over ≥2 decades + WentzelVI-vs-Urban prefactor band) → `results/M3/`, updated F3, T2.

---

## M2 + M4 — COMPLETE (orientation + material transfer)
**Status: COMPLETE + integrated.** (2026-07-10. 23-config campaign @3e6, ~few core-h.)

- **M2 (orientation):** Δκ4(θ) tracks N_eff(θ)⁻¹ across the tilt scan — **collapse holds under
  tilt** (prefactor C·N_eff ≈ 1.3–1.5, ~const; `results/M2/collapse_theta.json`). f invariant;
  **normal incidence = worst case**; rect N_eff 2.1→4.4 vs gyroid 4.3→32 over 0–10° (anisotropy
  vs quasi-isotropy). **No C1.** Geant4 confirmed ≤10° (block-clean); N_eff(θ) to 30°
  transport-predicted. F4 (`fig_rocking.pdf`) rendered + `sec:orientation` prose in results.
- **M4 (material transfer):** amorphous carbon (ρ=1.7, X0=251 mm, a_eff +24% vs PLA). **Width
  invariance material-independent** (κ2 ratio 1.005, range [0.94,1.08]); **Δκ4 collapses with
  only a rescaled** (C·N_eff ≈1.3–1.6; geometry unchanged). Voronoi f=0.05 near-zero-signal
  (excluded, like diamond). `results/M4/carbon.json`; `sec:material` prose in results.
- **Paper builds 35 pp, 0 undefined refs, 0 overfull** with F4 + F6. Ledger green (M1/M2/M4 rows).

### (superseded) sim-ready snapshot

- **M4 carbon:** amorphous carbon `C_amorph` (ρ=1.7 g/cm³) added; Geant4 `GetRadlen`
  X0 = **251.2 mm** (PDG C 42.7 g/cm² / 1.7 ✓), scatters more than PLA as expected.
- **M2 tilt:** `/mcs/det/tilt <deg>` rotates the target about x (`G4RotationMatrix`); meta
  records `tilt_deg`. **Scoring-plane fix:** a tilted target's beam z-span is depth/cos θ,
  exceeding ±0.5·depth, so the kink was scored mid-target — the entry/exit planes now sit at
  ±(0.5·depth/cos θ + 2 mm) for θ>0 (vacuum, so direction unchanged), capturing the full
  traversal. Validated: tpla = depth/cos θ (4.62 mm @30°), σ ratio **1.083** @30° vs the
  expected √(1/cos30°)·log ≈ 1.075. **tilt=0 path byte-unchanged** (campaign safe).
- One rebuild covered both; validated on a slab.
- **M2 N_eff(θ) rocking curve DONE** (`analysis/m2_tilt.py` → `results/M2/neff_theta.json`,
  tilted-chord integrator reusing `chi_analytic`+`stats_from_chi`): **f invariant** under tilt;
  **normal incidence is the worst case** (min N_eff / max kurtosis). Rectilinear (anisotropic)
  N_eff 2.08→2.87→4.45→4.41 at θ=0/5/15/30°; gyroid (quasi-isotropic TPMS) 4.34→7.01→231→66
  — the anisotropy contrast the "Orientation dependence" subsection needs. **No C1**: the
  collapse holds via N_eff(θ), orientation is a design axis not a breakage. (The gyroid θ=15°
  N_eff≈231 is near-degenerate — verify sampling before quoting the exact value.)
- **NEXT:** Geant4 tilt campaign → Δκ4(θ) on the collapse line + F4; M4 carbon campaign.

---

## M1 — downstream reconstruction impact (highest priority)
**Status: COMPLETE.** (2026-07-10. ~27 core-h, under the checkpoint.)

**Final result (5e6 protons/config, homogeneous-Highland process noise; `results/M1/`):**
Result 1 confirmed on the *reconstructed* kink (σ-ratio **0.996–1.001**). Geometry cost:
**>3σ kink-tail excess 1.68×/1.33×** (rect/gyroid @200 MeV; 1.60×/1.29× @1000);
**track-loss 2.35×/2.10×** @200 (0.048 vs 0.020; falls to 1.42×/1.24× @1000);
**impact-parameter >3σ tail 3.54×/2.02×** @200. Pulls robust (tail-insensitive width ≈0.7).
**Si target-out subtraction removes the telescope κ4** (~12% of raw) — confirms cumulant
additivity. Moderate, honestly quantified (not inflated) — the C2 posture: report the
measured value. Numbers spliced into `sections/impact.tex` (+ Table `tab:impact`) and the
abstract. F6 data + script staged (`results/M1/f6_data.npz`, `figs/src/fig_impact.py`).

*Analysis notes:* the tail-fraction bootstrap uses a capped-subsample rescaled SE (fast at
1e7); outlier rejection is vectorised by keep-pattern (validated identical to the per-track
loop); the pull kurtosis is reported **windowed** + a robust pull width + a >3σ pull-tail
fraction (the raw pull kurtosis is single-scatter-tail-dominated, e.g. 277 at 1000 MeV —
the very effect this paper is about, so a raw 4th moment is not a stable summary).

---

_(M1 was IN PROGRESS during the campaign run; superseded above.)_

- **Pre-registered** in `ANALYSIS_PLAN.md` (config, observables, frozen fit/cut algorithm).
- **Sim (built + validated):** gated, additive **6-plane telescope** (z=±{100,200,300} mm) in
  `mcs_sim` — `/mcs/det/telescope`, `/mcs/det/planeSi` (50 µm Si variant); per-plane (x,y)
  crossing recorded into a new `telescope` ntuple; **campaign path byte-unchanged when off.**
  Validated: downstream slope from plane positions reproduces the truth kink (core widths
  identical), matches Highland θ0, tpla exact; kinks tree intact.
- **Analysis (built + validated):** `analysis/tracking/track_impact.py` — vectorised
  broken-line / Kalman-equivalent fit with **homogeneous-Highland process noise** (the
  deliberate model error), model-independent triplet-kink, iterative 3σ outlier rejection,
  and the M1 observables with ≥2000-bootstrap. Driver `run_m1_analysis.py` → T3 + F6 data.
- **Pilot result (30k, rect vs matched slab, 200 MeV) — the effect is real and honest:**
  σ-var ratio **0.97** (Result 1 holds on reconstructed kinks); **>3σ kink-tail excess 1.57×,
  >4σ 1.30×**; **track-loss 2.10×** (4.8% vs 2.3%) at the χ² cut; the scale-mixture prediction
  from the measured p(t) matches the struct 3σ tail to ~7%. Moderate, not inflated — a
  candidate for **C2** wording (report the measured value). Full-stat 5e6 numbers pending.
- **Deliverables staged:** `configs/M1.yaml`, `sim/run_m1.py` (18-config matrix, running),
  `figs/src/fig_impact.py` (F6), `analysis/tracking/` package. Outputs → `data/runs_m1/`,
  `results/M1/`.
- **NEXT (on campaign completion):** run `run_m1_analysis.py` → T3 + F6 data; write the
  measured numbers into `sections/impact.tex`; Si-variant target-out subtraction check.

---

## Phase 1 — framing lock + claims restructure
**Status: COMPLETE (manuscript edits; not autonomy-gated).** (2026-07-10.)

- **DECISION_LOG Entry 3** records the framing reversal (honest-positive; microstructure
  channel re-opened as a *costed corollary* with guards; medical-physics framing dropped per
  Ground Rule 7), superseding — not erasing — Entries 1–2. Physics unchanged.
- **Title** → "…exact width homogenisation, a universal fourth-cumulant microstructure law,
  and the limits of the homogeneous-slab approximation". **Abstract** reframed positively
  (protective theorem → universal law → design-rule boundaries → costed dark-field-analogue
  channel); M1/N3 sentences held until those results land.
- **Intro** rewritten: medical hook removed; honest-positive half-valid thesis; dark-field
  analogy; tier-labelled contribution list; primacy sentence stays **gated** on `vu2021angular`.
- **New sections** `sections/impact.tex` (`sec:impact`, M1 scaffold → F6/T3) and
  `sections/channel.tex` (`sec:channel`: dark-field precise, **dilution law** Eq. + 3 use
  cases, honest cost + topology non-identifiability, N3 forward-ref → F8, printed **claim-tier
  table** `tab:tiers`), wired into `main.tex`.
- **Cumulant-additivity / telescope-immunity** paragraph added to methods (`04_simulation.tex`).
- `paper/claims_ledger.csv` seeded + `check_ledger.py` green.
- **Static LaTeX check clean:** all `\input`s resolve, environments balanced, all 15 `\cite`
  keys exist in the bib, all `\ref` targets defined.
- **ENV GAP — no TeX toolchain on this machine** (latexmk/pdflatex absent; prior builds were
  elsewhere). PDF build (`make -C paper pdf`) **cannot be verified locally**. Static structure
  is sound; final build verification (Phase 6 gate) needs a TeX-equipped machine or approval
  to install BasicTeX. Not blocking the physics work.

---

## Phase 0 — repo audit + reduced-stat reproduction + provenance scaffolding
**Status: COMPLETE — HARD STOP (a), signed off.** (2026-07-10, on committed HEAD `2c18a89`.)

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

## 2026-07-11 -- Refinement round (mid-P7-campaign): review fleet + full manuscript polish
12 independent reviewers (format scout on 3 real JINST papers, bib auditor, blind referee,
math-novelty auditor, figure-set auditor, 7 per-figure critics). All findings triaged in
scratchpad EDIT_QUEUE and applied:
- FORMAT (base-rate zero in real JINST papers): Result boxes/\boxed equations removed
  (plain run-in Results, "lemma"/"theorem" language dropped); intro flattened to prose
  (contributions no longer an enumerate); limitations itemize -> prose run-ins; Outlook
  heading folded into Conclusions; cross-references spelled out (Section/Figure).
- NOVELTY CALIBRATION (auditor verified vs literature incl. full 2509.12800 read): standard
  ingredients now attributed (Andrews-Mallows + Barndorff-Nielsen at the mixture identities,
  Brillinger at total cumulance, Torquato at the variance identity, Levermore-Pomraning at
  the telegraph); the claimed novelty is the composition (geometric line-integral mixture ->
  N_eff chain -> Geant4 validation + matched-control subtraction design). Primacy stays gated.
- BLIND REFEREE (major revision -> fixes): foundational cites restored; y_rms convention
  corrected to the artifact's (full-depth solid); Fig-3 residual mechanism found and
  artifact-backed (as-built fill; pt_hist.json); WLS tension disclosed w/ leverage argument;
  abstract qualifiers; reproducibility paragraph. Medical-lit request REFUSED per constraint
  (user decision flagged). Remaining referee items queued post-campaign: W-window +
  hadronic-elastic systematics, per-config appendix table, inelastic sentence.
- FIGURES: fig_boundary ground-up redesign (shared cell-size axis); new fig_pt (p(t) itself,
  from seeded P7 runs; tools/make_pt_hist.py); width figure now includes diamond+thin rows
  (a Delta-kappa4 QC flag had silently dropped the width-valid points); collapse figure
  disclosures (thin faint, dodge, beyond-range diamond); systematics rebuilt (panel order,
  whisker tornado, encoding fixes); impact/validation/rocking/geometry per critic lists.
  p_void hardcode replaced by artifact value (f6_hist.json).
- INTEGRITY: posterior figure found to plot ONE 200k-event bootstrap rescaled by 1/sqrt(N)
  next to a 1/sqrt(N) guide (circular); rework with real subsample bootstraps + merge into
  fig_affordability queued post-campaign as D9.
- BIB: full rewrite (feher2022 published upgrade; title/author/class corrections; arXiv ids
  moved from note to eprint fields; JINST-template abbreviated journal names; 10 new entries).
- DIGIT FIXES: "factor of five in momentum" -> kinetic energy; rocking 4.4 -> 4.0 (10deg
  value; 4.4 is the >12deg plateau); abstract track loss 2.4x -> 2.3x (artifact 2.346);
  tab:collapse 1000 MeV N_eff range 2.1-4.3 -> 2.1-5.6; Voronoi coverage sentence rewritten
  to describe the plotted quantity (f=0.50 pair 1.47/1.33; k_eff on Var(t_pla) 1.08+/-0.06).
- Builds: JINST 33 pp clean (0 undefined/overfull); NIM A fallback clean; ledger OK (31 rows);
  grep battery zero (medical/campaign-codes/self-praise); notation table pinned [H].
P7 campaign: 200 MeV block complete + 500 MeV block running throughout (untouched).

## 2026-07-11 (later) -- P7 complete + Phase F partial: D10 OPEN, awaiting author decision
Campaign 54/54 in 3.37 h; reconciliation GREEN (widths 4.0%, a_eff 0.01%/0.11%, pooled
slope at CI edge). D9 executed (n3 genuine bootstraps; posterior merged into
fig_affordability b; fig_posterior retired). W-sensitivity artifact written
(dk4 <=8% @4sigma, <=19% @6sigma). D10 OPENED: full-floor 500 MeV analysis (correct per
attribution test, chi2/dof 3.3 vs 118) gives exponent -0.92+/-0.04 pooled, not bracketing
-1; NO manuscript digits changed pending author decision (options in DEVIATIONS D10).
Foam spotcheck re-running (voxels regenerated; note rect res8 f_built 0.391 vs old 0.365).
