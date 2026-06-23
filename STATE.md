# STATE — highland-jinst-repo

Live state across the 13-session build. `ROADMAP.md` holds the plan + checkboxes; this file
holds the session log, the numbers as they land, and the gate results. Update at the end of
every session.

**HEADLINE = HOMOGENEOUS-APPROXIMATION VALIDITY BOUNDARY (S5-reframe 2026-06-21; corrected
direction per audit `DIRECTION_AUDIT.md` / commit 53b3106).** We establish and Geant4-confirm a
validity boundary **cell_break(p) ≈ 5–7·y_rms(p) ∝ 1/(βcp)** for the homogeneous-density (Highland)
approximation, set by the lateral-scattering scale. **Structures COARSER than cell_break fail**
(the proton resolves individual chords; porosity imprints an N_eff-governed excess kurtosis the
Gaussian/Highland model cannot reproduce); **structures FINER than cell_break recover the
homogeneous limit** (MCS wandering averages the structure out). The geometry-induced Δκ₄ therefore
GROWS with cell size (rect@100 MeV: 8.1e-9 @3 mm → 3.3e-9 @0.03 mm — the keystone trend confirming
the direction). cell_break(p): rect 559/260/111/62 µm, gyroid 376/183/76/44 µm at 100/200/500/1000
MeV. **Geant4-confirmed at 100 MeV**: break ratio Var(t_act)/Var(t_str) matches transport to ≤1.3%,
onset at rect ≈559 / gyroid ≈376 µm, ⟨t_act⟩ wandering shift (−4/−11%) matched, step-regime stable.

**Operational consequence (primary, MOMENTUM-GATED — not universal):** detector carbon foams and
3D-printed cells (~100–500 µm) sit on the FAILING (coarse) side for p **above** p\*(d): coarse
~500 µm pores fail from ~111 MeV, ~250 µm from ~209 MeV, fine ~100 µm from ~567 MeV (rect, 10%;
gyroid ~1.5× finer). Robust to the departure-threshold choice (p\*(d) shifts across 5–20% but stays
feasible) — NOT robust across all momenta: at therapy energies (~100–200 MeV) the finest foams
remain safely averaged. The complementary safe-averaging design rule holds on the fine/low-momentum
side. **SC2** is correctly positioned as the predictor FOR the failing regime: Δκ₄_G4 ≈ Δκ₄_LI to
0.97–0.99 for cell > cell_break (the line-integral scale mixture reproduces the kurtosis exactly
where the homogeneous model fails).

**FDM-printability stays DROPPED** as a load-bearing claim (separate, correct S5-verify finding —
genuinely threshold-fragile: rect@100/FDM-0.5 holds at 5–10% but fails at 20%, one topology/one
momentum; §7 caveated note only). The anti-fishing guard was NOT reopened; the foam-relevance is
robust on corrected-direction physics grounds, not a re-fished threshold.

*Supersedes the S5-verify DESIGN-RULE-as-sole-lead (it rested on the now-corrected mis-specified
robustness condition iii — see DECISION_LOG) and the S5-rebuilt CRITERION (rect@100/FDM/10% point,
threshold-fragile). Geometry (Var(t_str) cell-independence, N_eff dichotomy, collapse), the Geant4
boundary LOCATION, and SC2 are unaffected by the direction correction. Both framings were
pre-registered first (ROADMAP "HEADLINE BRANCH").*

**S5.5 (2026-06-21): production detector integration DONE + 4 validations passed.** `mcs_sim`
now macro-selects `slab`/`stl`/`voxel`/`reflective` (CADMesh + G4 voxel parameterisation). The
S5 empirical BLOCKER is cleared. GEOMETRY CONSISTENCY **PASS** (Geant4-seen f and Var(t) match
the ray-tracer to <0.6% / <0.8%). Reflective single-cell **INVALID → S5 must use true multi-cell
blocks** (and voxelise the deepest cells). See `data/analysis/geom_consistency.md`. The Δκ₄ break
sweep is now runnable, pending only cluster compute.

---

## Session log

| S | Date | What happened |
|---|------|---------------|
| S6-Stage2B | 2026-06-23 | **{200} MeV campaign + energy-universality of SC2 (GATE B PASS, fallback single-added-energy path).** Ran the full-stats 200 MeV matrix (25 cfg, same tiers: rect/schwarzp 3e6, gyroid 6e6, voronoi 3e7, diamond 1e6, solids 1e7; **0 stuck**). **Adopted OLS as the PRIMARY collapse-exponent estimator** (the WLS over-weights the near-degenerate N_eff≈2 cluster — no lever arm — biasing the slope shallow; surfaced + user-approved). **OLS exponents bracket −1 at both energies:** 200 **−0.951 [−1.040,−0.866]**, 500 **−1.001 [−1.095,−0.908]**, combined (31 cfg) **−0.983 [−1.052,−0.914]**; all exclude −½ & −2. **Energy-universality holds**: 200+500 collapse onto one C=1/N_eff line with consistent k≈0.93 (`fig_neff_collapse_2energy.pdf`). Honest scope: adding an energy does NOT tighten the exponent (same geometries → same N_eff span); the value is universality, not precision. Disclosed: WLS-shallow bias + the consistent ~8–16% voronoi-k_eff elevation at high N_eff (within CI). Per-energy/combined outputs in `e2_results_{200,combined}.{json,md}` (canonical `e2_results.{json,md}`=500, OLS-primary). NOTE: 1000 MeV NOT run (fallback). |
| S6-Stage2A | 2026-06-23 | **Methods-lock on existing 500 MeV data (GATE A PASS, NO cluster), commit d75f71d.** Audited the all-order floor subtraction (Stage-1 voronoi fix): both-subtractions table (k_eff: voronoi 2.05→1.08; rect 0.89→0.96; schwarzp 0.98→1.01; gyroid 0.96→0.98). The literal "periodic unchanged" gate (systematic-vs-statistical, ill-posed) was replaced by the defensible criterion — the all-order is the EXACT deconvolution (law of total cumulants), licensed iff biased configs move TOWARD k_eff=1, keyed to skew/Var(tpla), no over-subtraction — which PASSES (all 7 biased move toward 1; ρ(Δ,skew/Var)=0.78 vs 0.17 for skew alone; `fig_floor_correction.pdf`). METHODS_NOTES motivates it a priori. Framing fixes: slope (parameter-free, load-bearing) vs prefactor k (transferability via calibrated a_eff); periodic-within-errors vs voronoi-noisier. |
| S6-Stage1 | 2026-06-22 | **500 MeV campaign + E2 N_eff⁻¹ collapse — SC2 CONFIRMED at one energy (GATE PASS).** Ran the full-stats 500 MeV campaign (25 cfgs: 20 lattice + 4 matched solids + empty), tiered to resolve the deconvolved Δκ₄ to <30% CI: rect/schwarzp 3e6, gyroid 6e6, **voronoi 3e7**, diamond 1e6, solids 1e7; **0 stuck across all**. **Collapse: Δκ₄ ∝ N_eff⁻¹ with fitted exponent −0.947, 95% CI [−1.024, −0.873]** (OLS −1.00, Birge-inflated for chi²/dof≈7 real scatter) — **brackets −1, excludes −½ and −2**; prefactor k=0.93; R²=0.975; 16 cfgs over N_eff 2.1–16.5 (`fig_neff_collapse_campaign.pdf`). **Scale mixture Δκ₄=3a²Var(t) confirmed UNIVERSALLY** (k_eff≈1 for all 4 lattice families incl. stochastic voronoi) using a_eff from solids (a_eff/a_H=0.843) + the MEASURED path variance Var(tpla). **Methods finding:** an apparent ~2× voronoi excess (survived a 3e7 escalation → not statistics) was traced to the deconvolution — the solid@f·L + 2nd-order D4 baseline is inadequate for small-signal/skewed-tpla configs; the **all-order floor subtraction ⟨κ_M(tpla)⟩** removes it → not foam physics, a deconvolution artifact. Width invariance (Result 1) κ₂_struct/κ₂_solid@f·L=1.000 (≤7.9%); f_width recovers f exactly; mixture-MLE f closure 0.74 (straight-chord omits wandering). **Diamond = N_eff→∞ consistency corner** (signal≈0, excluded). `e2_results.{json,md}`, `e2_scalemix_check.{py,json}`, `CAMPAIGN_QC.md`. **HARD STOP: exponent brackets −1 cleanly → Stage 2 (cluster: {200,1000} MeV + cell_homog boundary) warranted. Did NOT proceed.** |
| S5-verify | 2026-06-21 | **Geant4-confirm 100 MeV break + threshold/foam framing; HEADLINE REVISED CRITERION→DESIGN-RULE by autonomous rule (GATE PASS).** **Phase 1:** ran full Geant4 at 100 MeV bracketing both breaks (rect 1.0/0.56/0.3, gyroid 0.56/0.38/0.2 mm; voxel res20=28µm, correct f, W(100), 300k, 0 stuck). **Break Geant4-CONFIRMED:** ratio Var(t_act)/Var(t_str) matches transport to ≤1.3% at all 6 cells; onset (0.90) at rect≈0.56/gyroid≈0.38 mm as predicted; ⟨t_act⟩ wandering shift (−4/−11%) matched exactly. **Step-regime STABLE** (1b): same geom, maxStep 0.1 vs 0.01 → ΔVar=0.00%, Δκ4 CIs overlap; sub-floor cells match transport. `confirm_100mev.json`, `transport_vs_g4.md`. **Phase 2:** threshold {5,10,20,30}% + nozzle sensitivity (`break_sensitivity.{csv,md}`): FDM-0.5 overlap holds at 5/10% but FAILS at 20% (rect@100=271µm). **Phase 3:** foam-framing fig (`fig_break_boundary.pdf`) + `foam_overlap.md` — boundary sweeps the ~100–500µm carbon-foam pore band (rect p~111–567, gyroid <100–376 MeV; refs atlasibl2018/feher2022). **Phase 4:** ROBUST-CRITERION rule + anti-fishing guard (`DECISION_LOG.md`): break confirmed+step-stable (i ✓), gyroid@100 in foam band (ii ✓), but foam overlap NOT robust across 5–20% for a directly-confirmed point (iii ✗: gyroid exits at 5%, rect needs 20%) and hard guard trips (rect overlap requires >10%) ⇒ **DESIGN-RULE**. Wrote abstract+§5 (design-rule lead, SC2 durable: Δκ4_G4≈Δκ4_LI 0.97–0.99 above break) + §7 (criterion secondary). `make pdf` OK. |
| S5-rebuilt | 2026-06-21 | **Resolution fix + transport-aware break map + Geant4 confirmation; HEADLINE = CRITERION (GATE 5 PASS).** **Phase A:** resolution convergence (`resolution_convergence.md`) — rect/gyroid/schwarzp/voronoi converge at spc=60; **diamond Var(t) flagged** (extreme-suppression numerical floor, doesn't affect rect/gyroid break map). Regenerated `summary.csv` at spc=80 (`e1.py`); N_eff dichotomy intact (rect 2.08 cell-indep, voronoi ∝1/cell), B7 identity 4e-16, B9=1.000; shifts sub-%. **Phase B:** built `geom/transport_raytrace.py` (proton SDE through analytic χ: dθ²=a·χ·dz, dy=θ·dz, t_actual=∫χ dz). **Solid-limit covariance unit-test PASS** (`transport_raytrace_unittest.md`: Var(θ)=aL, Var(y)=aL³/3, Cov=aL²/2 all <0.16%). Δκ₄_TA=3a²Var(t_act)(1+d4); break ratio = Var(t_act)/Var(t_str)=Δκ₄_TA/Δκ₄_LI. **Phase B4/D Geant4 validation** (`transport_vs_g4.md`, voxel geom, 200 MeV, 400k, W(200)): Var(t_act) G4-vs-TA ≤1.1%, **Δκ₄_TA in bootstrap CI at all 6 cells (2.5/1.0/0.5 mm × rect/gyroid), 0 stuck**; above break Δκ₄_G4≈Δκ₄_LI≈Δκ₄_TA (SC2), onset of departure at 0.5 mm; model-error STOP not triggered. **Phase C:** transport-aware break map on analytic geometry (`break_map.py`, `e0_break.{json,md}`, `fig_break.pdf`) — cell_break(p) rect 559/260/111/62 µm, gyroid 376/183/76/44 µm (100/200/500/1000 MeV), 10% threshold. **Topology contrast: ~1.45× (rect breaks larger), both ∝1/βcp ≈5–7·y_rms.** **Phase E: HEADLINE = CRITERION** — break reaches FDM-printable scale at 100 MeV (rect 1.12× FDM), SLA-reachable all p. Needs Geant4 only for the ~6 confirmation cells (done) + S6 campaign; break map is CPU-light. Non-cubic VoxelParam added (rebuild). |
| S5.5 | 2026-06-21 | **Production detector integration (CADMesh + voxel + reflective) + 4 validations (GATE 5.5 PASS, one decision recorded).** Integrated STL loading into the production `DetectorConstruction` (was homogeneous-G4Box-only): `/mcs/det/geom {slab,stl,voxel}` + `/mcs/det/{stl,voxel,cell,depth,ntile,reflective,topology,infill}`; `slab` unchanged default. **stl** = CADMesh ASCII unit cell → shared `G4TessellatedSolid`, periodically tiled transversely (ntile) + along z (depth/cell) to L=10. **voxel** = binary field via `G4PVParameterised` (`VoxelParam`, per-voxel PLA/vacuum) for the high-facet Voronoi. Switched kink scoring to geometry-agnostic z-plane crossing + added per-primary PLA path-length column `tpla` (the geometry probe) + beam transverse sampling `/mcs/gun/spotXY`. **(4) GEOMETRY CONSISTENCY PASS** (STOP gate): geantino chords through the tiled build give f/Var(t) matching the ray-tracer — rect f −0.52%/Var +0.14%, gyroid f −0.47%/Var −0.74% (both <1%/<3%). Required regenerating E0 STLs at spc=80 (S4 spc=40 under-resolved rect struts → 1.78% f gap; `geom/regen_e0_cells.py`, +cells {0.2,0.03,0.01}). **(5) VOXEL-VS-TESSELLATED PASS**: same Voronoi block as voxel(128³) + STL(461k facets) agree on f (+0.27%), Var (+1.6%), and κ₂/κ₄ → voxelisation artifact-free. **(6) REFLECTIVE INVALID → use TRUE MULTI-CELL**: the specular momentum-fold gives stuck tracks + proton f=0.263 (35% low); decision recorded. Secondary: abutting unit-cell tessellations are navigation-fragile at small cells → use the voxel path for the deep break cells. **(7) HIGHLAND REGRESSION PASS**: slab re-run reproduces S3 exactly (−3.07/−3.65/−3.31% @16mm). **(8)** sub-printable test cells {0.2,0.03,0.01} regenerated (ASCII, watertight). **(9)** smoke tests clean. → `data/analysis/geom_consistency.{md,json}`, `VALIDATION.md §5`. NO κ₄ campaign (that is the re-run S5). Empirical S5/S6 now unblocked; needs cluster compute. |
| S0 | 2026-06-20 | Distilled `ROADMAP_SOURCE.md` → `ROADMAP.md` (4 sub-claims, E0–E5, BUILD + FIGURE manifests, template=elsarticle (NIM A) — venue JINST-first per plan, swap via a `make jinst` target (to add at venue switch), HEADLINE placeholder). Scaffolded `sim/ geom/ data/ analysis/ figs/ paper/`. Added MIT (code) + CC-BY-4.0 (data) licenses, README, .gitignore. `paper/` compiles a near-empty elsarticle PDF via `make pdf`. Committed + pushed. |
| S1 | 2026-06-20 | Verified `paper/references.bib` (33 refs, elsarticle-num, 6 thematic blocks): all arXiv IDs checked vs arXiv API, all DOIs/vols/pages vs Crossref — **0 fabricated, 0 unverified**. Kiedrowski–Vu (2412.19359) VERIFIED → STOP cleared. Caught 6 plan errors (Fioretti≠Lechner; Kim≠Batič; 1909.13725=EUDAQ2 not MBI→added Arling; Frühwirth=2001; Jansen res ~50µm not 50–180; 470M/kHz not from Jansen–Schütze). Extracted paraphrased cited-claim loci for the 4 load-bearing sources → `LIT_NOTES.md`. Gap stress-tested (30+ queries) + two-literatures-disjoint confirmed by direct reference-list reads: **gap HOLDS, no direct threat**; narrowed wording ("geometry- vs cross-section-induced", "kurtosis-based criterion") and added 4 cite-and-distinguish refs (su1996, gottschalk2010, poley2021, cmstracker2024). bibtex `\nocite{*}` test clean. Committed + pushed. |
| S2 | 2026-06-20 | **Theory typeset + verified + encoded (GATE 2 PASS).** Role: checked the supplied derivation, did not originate. `THEORY_CHECK.md`: per-equation independent verification — dims (§A), B1 scale-mixture κ₄=3Var(v), B2 floor κ_M=bt linearity + exact 2nd-order residual ½κ_M″Var(t), B3 law-of-total-cumulants κ₄=⟨κ_M⟩+3a²Var(t), B4 κ₄-additivity (γ₂ ratio not additive), B5 subtraction Δκ₄=3a²Var(t), B6 triangular-weight Var(t) identity, B7 N_eff shape law, B8 many-cell N_eff=L/2ℓ_int, B9 extruded N_eff=1 EXACT + verified factor-of-2 note (ℓ_int=L ⇒ asymptote=½ out of regime), B10 telegraph finite-L Var(t) + both limits + λc=ΛsΛv/(Λs+Λv), B11 TPMS suppression chain. **All PASS; 0 invented steps; 0 `\needswork` blockers.** 4 deferred items logged (D1 Highland-log a(t)→S3 residual; D2 Kiedrowski–Vu numerical match→E1/S4; D3 TPMS S₂ oscillation premise→S4; D4 2nd-order floor residual). Typeset → `paper/sections/theory.tex` (notation block, every symbol defined once, Results 1/2/3 boxed; wired via `02_theory.tex`→`\input`); `make pdf` exits 0, 8 pp, 0 undefined refs / 0 overfull. Encoded → `analysis/lib/theory.py` + `test_theory.py` (**21/21 pass**: extruded N_eff=1 & γ₂=3(1-f)/f; Markov L≫λc→L/2λc; L≪λc→1; γ₂-vs-N_eff & Δκ₄-vs-N_eff log-log slope=−1). Committed + pushed. |
| S3 | 2026-06-20 | **Geant4 core built + locked physics + Highland validation (GATE 3 PASS).** Built `sim/` from scratch (all S0 stubs) → `mcs_sim` (Geant4 11.3.2, conda env `g4highland`, MT, ROOT ntuple output). Physics LOCKED: `FTFP_BERT` + `ReplacePhysics(G4EmStandardPhysics_option4)` (gives WentzelVI MSC + single Coulomb scattering for protons) + `G4StepLimiterPhysics`; cut 0.05 mm, maxStep 0.1 mm (macro params). PLA = C₃H₄O₂ ρ1.24; **X₀=315.42 mm from `GetRadlen()`** (≈ lit. 32 cm ✓), used in Highland (no lit. number). Campaign: proton pencil, E∈{200,500,1000} MeV × t∈{3,4,8,16} mm + 3 empty-frame (vacuum). Scoring: per-primary projected kink (entry/exit dir). **Width gate PASS**: σ_core (tail-robust 68% half-width) vs Highland θ₀ at headline 16 mm = **−3.07/−3.65/−3.31%** (200/500/1000) — verified step-converged (maxStep 0.4→0.02 mm flat ⇒ physical Highland offset, not artifact). **κ_M linearity PASS**: κ₄ (fixed per-energy telescope-acceptance window 5·σ_core@16mm) linear in t to R²≈0.987; **but the quadratic gives a ~−18% D4 curvature correction** (κ_M″<0) that MUST be carried in the S6 Δκ₄ subtraction (∝Var(t), preserves N_eff⁻¹ exponent). Empty-frame κ₄≈0 (clean baseline). → `VALIDATION.md`, `METHODS_NOTES.md`. Committed + pushed. |
| S5 | 2026-06-21 | **E0 prediction + 100 MeV calibration; HEADLINE provisionally DESIGN-RULE; empirical break BLOCKED (GATE 5 PARTIAL).** Pre-registered BOTH framings (criterion / design-rule) into ROADMAP with verbatim abstract sentences + §5 emphasis + figure ordering, committed first. **(T2)** Ran 100 MeV solid calibration (`solid_E100_t{3,4,8,16}`@500k, ~3s/40k → trivial compute) → **W(100)=79.85 mrad**, σ_core@4=6.950, a(100)=1.72e-5, d4frac=−20.9%, appended to Locked-analysis-parameters (200/500/1000 reproduce S3 exactly). **(T3)** Built the line-integral null `analysis/e0_break.py`: Δκ₄_LI=3a²Var(t) with D4 renorm, Var(t) cell-INDEPENDENT (rect 11.53, gyroid 6.21 mm²) ⇒ the null is FLAT in cell (deterministic-periodic t(x,y)=L·g(x/c,y/c)). **(T5-analytic)** Break scale = lateral MCS y_rms=(L/√3)θ₀@4mm = **40/20/8.7/4.8 µm** at 100/200/500/1000 MeV — sub-printable at every p (100 MeV = 12.5× below 0.5 mm FDM, below even 0.05 mm SLA). Topology-contrast PREDICTED **same** break cell (y_rms scattering-set, topology-independent). → `data/analysis/e0_break.{json,md}` + `e0_li_prediction.csv` + `figs/fig_break.pdf`. **(T4 BLOCKER)** Full Geant4 on the lattice NOT runnable: `DetectorConstruction.cc` is homogeneous `G4Box` only — CADMesh/STL loading never integrated into `mcs_sim` (only the S4 standalone test harness), no reflective-cell boundary; campaign compute is the unfilled `[FILL]`. Δκ₄_G4, the measured residual, the empirical topology-contrast, and the above-break agreement are therefore UNMEASURED — reported, not fabricated. Remaining work + compute budget in `e0_break.md §5`. |
| S4 | 2026-06-20 | **Geometry + ray-tracer + E1 + E0 matched pair (GATE 4 PASS).** 5 topologies (`geom/topologies.py`): rectilinear strut, gyroid/schwarz-P/diamond TPMS, voronoi foam; f∈{.2,.3,.4,.5}, campaign cell 2.5 mm, L=10. `geom/generate.py` → 20 watertight ASCII STLs, **f<1%** (GUARD1 ascii re-check; outward-winding fix after G4 negative-volume/stuck-track bug; GUARD3 matched-f spread <0.15%). **GUARD2:** campaign parts = single transverse cell×L (62–105k facets; 4×4×4 = 1.1M) for S6 reflective boundaries; **voronoi 0.73–0.84M facets (~324s G4 load) → DECISION: voxelized G4 rep in S6**. CADMesh round-trip: all 5 load, G4 vol == trimesh, 0 nav err. **GATE 4 estimator validation** (`validate_estimator.py`): synthetic telegraph reproduces theory.py B10 Var(t)+l_int=λc to **worst 1.70%** (tol 5%) → PASS. E1 (`e1.py` → `summary.csv`, 120 rows): N_eff_exact + N_eff_asymp; **B7 identity 4e-16, B9 extruded N_eff=1.000**. **Finding: periodic-lattice N_eff is cell-INDEPENDENT (topology-fixed); only stochastic voronoi scales N_eff∝1/cell**; diamond = extreme D3 suppression (N_eff 40→∞). D2 foam exp-chord KS=0.31 (not strongly Markov). Ray density nxy=72,dz=cell/32 (converged <2% Var/N_eff, <3% l_int). **E0** (`e0_pair.csv`): **GUARD4 FLAG — rect↔gyroid l_int NOT matchable** (periodic, disjoint 4.32 vs 2.32); shipped matched-(f,cell) pair, topology varied; cubic-cell STLs cached (S5 reflects 3-axis); expected break sub-printable ~0.02–0.1 mm. `fig_neff_collapse.pdf` renders (117 pts, N_eff 2→10⁴). STLs gitignored (regenerable). Committed + pushed. |

---

## Headline numbers (fill as they land)

| Quantity | Symbol | Value | CI / systematic | Source (E#, session) |
|---|---|---|---|---|
| Highland-validation residual | (σ_core/θ₀ − 1), t=16 mm | **−3.07% / −3.65% / −3.31%** (200/500/1000 MeV) | step-converged (maxStep-independent) | E (solid slab) / S3 |
| κ_M(t) floor D4 curvature (per energy) | κ_M″/(6a²) | **−16.7% / −19.3% / −19.6%** (200/500/1000 MeV) | carry per-energy in S6 Δκ₄ (∝Var(t), keeps N_eff⁻¹); see Locked-analysis-parameters | S3 (κ₄-vs-t quad fit) |
| Geometry N_eff_exact range | N_eff = f(1−f)L²/Var(t) | **2.08 (rect) … ~10⁴ (diamond; →∞ at f0.5)**; gyroid 3.86, schwarzp 2.18, voronoi 7.5–27 | periodic=cell-indep, stochastic ∝1/cell | E1 / S4 |
| Ray-tracer estimator validation | telegraph Var(t)/l_int residual | **worst 1.70%** | tol 5% (GATE 4 STOP cleared) | S4 |
| Width invariance (Result 1) | κ₂_struct/κ₂_solid@f·L | **1.000** (range 0.96–1.08) | max\|dev\| **7.9%** | E2 / S6-Stage1 (500 MeV) |
| Δκ₄ vs N_eff fitted exponent (LOAD-BEARING, parameter-free; **OLS primary**) | (theory = −1) | **500: −1.001; 200: −0.951; combined: −0.983** | OLS 95% CI: 500 [−1.095,−0.908], 200 [−1.040,−0.866], combined [−1.052,−0.914] — **all bracket −1, exclude −½ & −2**. WLS runs shallow (over-weights degenerate N_eff≈2 cluster) → secondary | E2 / S6-Stage2B ({200,500} MeV) |
| Energy-universality of SC2 | exponent + k vs E | **holds**: 200 & 500 collapse onto one C=1/N_eff line (`fig_neff_collapse_2energy.pdf`) | consistent exponent & k≈0.93 at both E; no energy-dependence | E2 / S6-Stage2B |
| Scale-mixture prefactor (TRANSFERABILITY check, weaker) | k = exp(intercept), theory 1 | **k≈0.93** (k_eff: 200 voronoi 1.16/periodic ~1.0; 500 voronoi 1.08/periodic ~1.0) | a_eff from solids (a_eff/a_H=0.843); highest-N_eff voronoi sits ~8–16% above N_eff⁻¹ (consistent across E, within CI) | E2 / S6-Stage2B |
| Mixture-MLE f vs mass f (closure) | f_MLE/f_designed | **0.74** (voronoi ~1.0; periodic 0.6–0.76) | residual = straight-chord omits wandering; f_width recovers f exactly | E2 / S6-Stage1 |
| Break location (transport-aware, Geant4-confirmed) | cell_break(p), rect | **559 / 260 / 111 / 62 µm** (100/200/500/1000 MeV) | rect 100 MeV = 1.12× FDM; SLA-reachable all p | E0 / S5-rebuilt |
| Break location, gyroid | cell_break(p), gyroid | **376 / 183 / 76 / 44 µm** (100/200/500/1000 MeV) | 10% threshold; ≈5–7·y_rms(p) | E0 / S5-rebuilt |
| Transport-vs-Geant4 residual | Var(t_act) max\|Δ\|; Δκ₄_TA in CI | **1.1%; in CI at all 6 cells** | 200 MeV, cells 2.5/1.0/0.5 mm | E0 / S5-rebuilt (Phase B4/D) |
| SC2 above-break shape-law (Δκ₄_G4≈Δκ₄_LI) | ratio at 2.5/1.0 mm | **0.97–0.99** (rect & gyroid) | empirical SC2, indep. of S6 collapse | E0 / S5-rebuilt (Phase D) |
| Topology contrast | rect/gyroid break-cell ratio | **~1.45× (rect breaks larger)** | weakly topology-dependent; both ∝1/βcp | E0 / S5-rebuilt |
| Shape-channel track count | N_tracks | — | — | E3 / S7 |
| Print-realism Δκ₄ shift | δ(Δκ₄) | — | — | E4 / S8 |
| MSC-model systematic spread | Δκ₄ spread | — | — | E5 / S9 |

---

## Locked analysis parameters (for S6)

Measured in S3 (`VALIDATION.md` is source of truth). These freeze the κ₄
acceptance so the S6 Δκ₄ subtraction's single-scattering-tail cancellation is
exact (the raw 4th moment is acceptance-dependent / rare-event-dominated).

**Per-energy κ₄ acceptance window** W(E) = 5·σ_core(16 mm):

| E [MeV] | σ_core@16 mm [mrad] | W(E) = 5·σ_core@16 mm [mrad] | D4 amplitude corr. κ_M″/(6a²) |
|--:|--:|--:|--:|
| **100**  | **15.970** | **79.85** | **−20.9%** |
| 200  | 7.567 | 37.84 | −16.7% |
| 500  | 3.243 | 16.22 | −19.3% |
| 1000 | 1.790 |  8.95 | −19.6% |

**100 MeV added S5** (E0 momentum extension; `analysis/e0_break.py`, runs
`solid_E100_t{3,4,8,16}` @500k). σ_core@4 mm = 6.950 mrad, a(100) = 1.720e-05
rad²/mm, βcp = 190.37 MeV. Computed identically to S3 (same estimator + fixed-window
rule); 200/500/1000 reproduce S3 exactly. W(100) is applied as a FIXED ABSOLUTE cut,
identically to the line-integral prediction and to any future Geant4 lattice run.

**Application rule (S6) — do not deviate:** apply W(E) as a **FIXED ABSOLUTE
angular cut per energy**, identically to the structured target *and* its
areal-density-matched solid control. **Do NOT recompute 5·σ_core per run** — a
per-run (√t-scaling) window breaks the κ₄-subtraction tail cancellation and
spuriously inflates curvature. The D4 amplitude correction is **per-energy**
(κ_M″/(6a²) varies −16.7%…−19.6%, *not* a single −18%): renormalize the measured
Δκ₄ at each energy (divide by 1+κ_M″/(6a²), equivalently subtract ½κ_M″·Var(t)).

**FLAG — window is provenance, not a mandate:** the 16 mm anchor was an S3
linearity-check convenience. **S6 must DECIDE the window deliberately**: anchor it
to the ~4 mm areal-density-matched solid control, apply it uniformly across all
targets at a given energy, and **scan the window width as a systematic** (report
Δκ₄ stability vs W). The W(E) above is the starting point/provenance, not the
final locked value.

---

## Gate results

| Gate | Session | Status | Notes |
|---|---|---|---|
| GATE 0 | S0 | PASS | roadmap+scaffold+license present; `cd paper && make pdf` compiles a 2-page elsarticle PDF (needed user-tree install of `elsarticle`+`siunitx` at `~/Library/texmf`); committed + pushed to origin |
| GATE 1 | S1 | PASS | 33/33 refs verified (0 UNVERIFIED); Kiedrowski–Vu confirmed; `LIT_NOTES.md` has paraphrased cited-claim loci for the 4 load-bearing sources; gap confirmed + narrowed in writing (§4b, 6 threats neutralized); references.bib passes bibtex `\nocite{*}` test (33 bibitems, 0 Warning--, 0 errors) and the real `make pdf` still exits 0 |
| GATE 2 | S2 | PASS | every equation PASS in `THEORY_CHECK.md` (§A dims, §B1–B11, §C results) — **0 `\needswork` blockers, 0 invented steps**; `theory.tex` compiles inside `make pdf` (8 pp, 0 undefined refs, 0 overfull), all symbols defined once in the notation block; `theory.py` passes the limit-tests via `test_theory.py` (**21/21**): N_eff→1 reproduces bare-shape 3(1−f)/f, telegraph reproduces Var(t) + both limits (L≫λc→L/2λc, L≪λc→1), γ₂-vs-N_eff slope = −1. Deferred (non-blocking) cross-checks D1–D4 logged in `THEORY_CHECK.md §D`. |
| GATE 4 | S4 | PASS | watertight ASCII STL per topology×infill (f<1%, GUARD1/3), all 5 load via CADMesh (G4 vol==trimesh, 0 nav err); `summary.csv` complete w/ N_eff_exact+N_eff_asymp (120 rows); **synthetic-telegraph estimator validation reproduces theory.py Var(t)+l_int to worst 1.70%** (recorded; STOP cleared); `e0_pair.csv` ships matched-(f,cell) pair with **l_int_match_ok=False FLAGGED** (rect↔gyroid l_int disjoint, not matchable — periodic; unmatched not silently shipped, reason logged); facet counts reported, **voronoi >200k decision recorded (voxelize in S6)**; `fig_neff_collapse.pdf` renders; l_int converged in ray density. Finding: periodic N_eff cell-independent, stochastic ∝1/cell. |
| GATE 5-verify | S5-verify | **PASS** | 100 MeV break Geant4-CONFIRMED (directly bracketed; ratio matches transport ≤1.3%, onset at predicted cells) not extrapolated; step regime validated (ΔVar=0.00% across the 0.02mm floor); threshold/nozzle sensitivity explicit (`break_sensitivity.md`); c(p,topology) + carbon-foam figure produced (`fig_break_boundary.pdf`, `foam_overlap.md`); HEADLINE decided autonomously by the ROBUST-CRITERION rule + anti-fishing guard → **design-rule** (criterion's printability overlap threshold-fragile), audit in `DECISION_LOG.md`; chosen framing written to abstract+§5, criterion secondary in §7; SC2 durable result recorded. Does NOT touch S6. |
| GATE 5 | S5-rebuilt | **PASS** | **Phase A:** `summary.csv` regenerated at converged spc=80; N_eff dichotomy intact; shifts documented; **diamond Var(t) non-convergence FLAGGED** (extreme-suppression floor, not a geometry under-resolution; doesn't affect rect/gyroid break map). **Phase B:** transport-aware ray-tracer passes the solid-limit MCS-covariance unit-test (<0.16%) AND agrees with full Geant4 at 3 tractable cells × 2 topologies — Var(t_act) ≤1.1%, Δκ₄_TA in bootstrap CI at all 6; 2nd-order residual bounded ≤ Var/κ₄ width. **Phase C:** cell_break(p) mapped both topologies (rect 559/260/111/62, gyroid 376/183/76/44 µm; threshold 10%); topology-contrast ~1.45× recorded. **Phase D:** Geant4 confirms SC2 shape-law agreement above the break (ratio 0.97–0.99) and departure onset approaching it; sub-printable scope stated honestly (`e0_break.md §Scope`). **Phase E:** HEADLINE = **criterion** (exactly one), justified, both framings pre-registered first. Model-error STOP not tripped (LI matches G4 at large printable cells). |
| GATE 5.5 | S5.5 | **PASS** | `mcs_sim` builds; `DetectorConstruction` macro-selects slab/stl/voxel/reflective (CADMesh + `G4PVParameterised` voxel). **GEOMETRY CONSISTENCY PASS** — geantino f AND Var(t) match the ray-tracer (rect Δf −0.52%/ΔVar +0.14%; gyroid −0.47%/−0.74%; tol 1%/3%) after regenerating E0 STLs at spc=80. **Voxel-vs-tessellated PASS** (Voronoi f +0.27%, Var +1.6%, κ₂/κ₄ within bootstrap). **Reflective-vs-multi-cell DECISION RECORDED: reflective INVALID (stuck tracks; proton f 0.263 vs 0.40) → S5 uses true multi-cell; voxelise the deepest cells.** **Highland regression PASS** (slab reproduces S3 −3.07/−3.65/−3.31%). Sub-printable cells {0.2,0.03,0.01} regenerated; smoke tests clean. NO κ₄ campaign. `data/analysis/geom_consistency.{md,json}`, `VALIDATION.md §5`. |
| GATE 5 | S5 | **PARTIAL / BLOCKED** | Prediction side COMPLETE: both framings pre-registered first; W(p) incl. **W(100)=79.85 mrad** locked + applied identically to the line-integral prediction and (future) Geant4; Δκ₄_LI null built (cell-independent); break BOUNDED analytically at y_rms(p)=40/20/8.7/4.8 µm — sub-printable at all p (≥12× below FDM) → provisional **design-rule**; residual-threshold documented (max(20%,3σ_boot)). **Empirical side BLOCKED:** no lattice-loading Geant4 detector (homogeneous G4Box only; CADMesh never integrated) + compute unprovisioned ⇒ Δκ₄_G4, the measured break, the topology-contrast test, and the above-break agreement are NOT produced. Gate's empirical clauses cannot be satisfied this session; HEADLINE is provisional pending the detector build + campaign (`e0_break.md §5`). |
| GATE 3 | S3 | PASS | `mcs_sim` builds (Geant4 11.3.2, locked physics list confirmed) + emits per-track projected kink angles; `VALIDATION.md` width matches Highland within **−3.1 to −3.7%** at the headline 16 mm for every energy (step-converged ⇒ physical, not a step/cut artifact — the STOP condition is cleared); solid-slab κ₄ is the intrinsic floor only (no geometric tail, Var(t)=0) and is linear in t to R²≈0.987; empty-frame + solid-control baselines exist. **Caveat carried forward:** the κ_M(t) floor has a measured ~−18% second-order (D4) curvature (κ_M″<0) — Result 3's κ₄-subtraction must carry ½κ_M″·Var(t) explicitly in S6 (∝Var(t), so the N_eff⁻¹ exponent is unaffected). |

---

## Kill-criteria watch (pre-registered; see ROADMAP_SOURCE §12)

- [ ] If single-scattering vs WentzelVI disagree on Δκ₄ by ≫10% → pivot to Geant4-benchmark
  framing (Branch C).
- [ ] If print-realism shifts Δκ₄ ~ topology differences → drop topology-discrimination
  claim; narrow to f-scaling with measured f_eff.
- [~] **The one risk:** double null (prediction never breaks at feasible thinness AND is
  adequate everywhere) → fall back to design-rule headline (Branch B). **S5 analytic pricing:
  the break scale y_rms(p) is sub-printable at every momentum (≤40 µm), so the design-rule
  branch is favoured.** Note the S5 design REFRAMES this: sweeping to deliberately sub-printable
  cells always finds a break, so the real failure mode is the model-error STOP (line-integral
  fails even at LARGE cell ⇒ Result 2 wrong) — UNTESTED, pending the lattice campaign.
