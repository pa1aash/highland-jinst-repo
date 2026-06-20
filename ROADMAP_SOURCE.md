# Multiple Coulomb scattering in porous / additively-manufactured low-mass structures
### A least-work, no-beam research plan for a NIM A or JINST paper

**Working title (descriptive):** *Multiple Coulomb scattering in porous and additively-manufactured low-mass structures: a Geant4 study and a closed-form criterion for the validity of the homogeneous (Highland) approximation.*

**Working title (punchy alternative):** *When is a porous low-mass detector structure "Highland-homogeneous"? Geometry-induced non-Gaussianity in multiple Coulomb scattering and a predictive criterion.*

---

## 0. Bottom line — what to actually do

Stop selling the result as "a new imaging channel" or "geometry encodes shape in kurtosis." Both invite the two objections that already bit you (it's circular; it's statistically hopeless). For an **instrumentation** venue with **no beam**, the publishable, low-effort, non-circular paper is a **design-rule paper**:

> **The result:** a *validated, quantitative boundary* — in the space of (infill fraction *f*, cell size, topology, beam momentum) — separating the regime where a porous / 3D-printed low-mass structure can be treated as ordinary homogeneous Highland material from the regime where its internal geometry makes the multiple-Coulomb-scattering (MCS) kink-angle distribution measurably non-Gaussian. The boundary is *predicted* in closed form by an effective-independent-cell count **N_eff** derived from the geometry's chord autocorrelation, and *tested* against full Geant4 transport. The empirical content is precisely **where the closed form breaks** (lateral diffusion smears the line-integral picture as cells shrink).

This converts every asset you already have (closed form, Geant4 campaign, nine printed targets, repo) at the highest rate, needs **no beam**, needs **no large new compute**, needs **no ML**, and lands in a venue that publishes exactly this kind of study. It is robust to the BL4S outcome: beam data, if it comes, slots into one section and upgrades the paper from "predicted and Geant4-validated" to "predicted, Geant4-validated, and measured."

Why this framing and not the others:

- **Not the abstract information-theory paper** (bottleneck theorem / identifiability no-go / Cramér–Rao / neural posteriors). That is a real and arguably better paper, but it belongs at *Physical Review E* or *Mach. Learn. Sci. Technol.*, it is **more** work (new theory + an SBI pipeline + a calibrated-inference study), and a transport-theory referee — not a NIM A referee — is its natural reader. If you want maximum least-work + NIM A/JINST, that paper is over-built for the target.
- **Not the medical / lateral-modulation-power paper.** Dead for you (no clinical beam, nuclear-halo confound).
- **Not the tomography demonstration.** Overclaims an imaging channel that concern #4 shows is statistically brutal; demote to one honest "what would a shape channel cost?" subsection (which is itself a clean result).

---

## 1. The precise claim (state it this way in the abstract)

For thin two-phase targets in the small-angle regime (t/X₀ ≲ 0.05), the projected MCS kink-angle distribution of a structured component depends on its geometry only through the distribution **p(t)** of beam-direction material line-integrals (a Gaussian *scale mixture* over traversed mass). From this:

1. **(Width invariance.)** The RMS kink angle of a lattice/foam target matches the Highland prediction for its *mean* areal density, independent of topology, to within a few percent. *(This is the part everyone already assumes; we quantify the residual.)*
2. **(Shape law + N_eff.)** The geometry-induced excess of the fourth cumulant follows the scale-mixture form, and its magnitude is governed by **N_eff = L / (2 ℓ_int)**, where ℓ_int is the directional integral correlation length of the material indicator field along the beam. This single definition reproduces the binary-lattice limit (N_eff → 1 for an extruded cell, recovering your (3+κ_M)/f − 3) **and** predicts the gyroid/TPMS suppression from its computable correlation function — *predicting* the departure from naïve 1/N rather than excusing it.
3. **(The break.)** Full Geant4 transport (lateral wandering, boundary crossings, the intrinsic thickness-dependent Molière tail κ_M(t)) obeys the line-integral prediction over a mapped region and **departs from it below a cell size set by the lateral-scattering scale** — we locate that boundary in (cell size, momentum) and give the homogeneous-approximation validity criterion as a usable formula.
4. **(Affordability, honest.)** Using the analytic mixture likelihood, we report the track count required to *measure* the geometry-induced shape at fixed areal density, and compare it to width-based imaging (which already needs ~10⁸ tracks for cm-scale objects). Expected verdict — *coarse-cell radiography plausible, voxelized tomography not* — is a clean quantitative negative and a contribution in its own right.

Each of the four sub-claims is independently falsifiable; the paper survives the loss of any one.

---

## 2. Literature review

Five communities touch this problem and **none of them occupies the specific gap.** The synthesis below is organized to make the gap inevitable by the end.

### 2.1 The angular distribution of MCS in homogeneous matter is solved — and treated as a nuisance

The shape of the projected scattering-angle distribution — a near-Gaussian core holding ~98% of the probability plus a slowly-falling large-angle tail — descends from the single-scattering Coulomb cross-section, formalized by Molière (1947) and Bethe and operationalized for instrumentation by the Highland (1975) width formula and the Lynch–Dahl (1991) 98%-central refinement now standard in the PDG. Modern treatments split the process into a near-Gaussian *soft* component and a Rutherford-tailed *hard* component. Where **mixtures of Gaussians** appear in this literature — Frühwirth & Liendl's mixture models, the Gaussian-sum filter used to carry MCS tails through Kalman track fits — the mixture is a *computational device fitted to the intrinsic process*: the mixing originates in the **cross-section**, and the target is implicitly homogeneous. **No work in this lineage treats the mixing distribution p(t) as a property of the target's internal geometry, and none provides a closed-form law linking geometry parameters (f, cell size, topology) to the cumulants of the angular distribution.** That linkage is the contribution; Frühwirth–Liendl (interaction-induced mixing) is the foil against which "geometry-induced mixing" is defined.

### 2.2 Beam-telescope scattering metrology and tomography — width, and only width

The DESY test-beam ecosystem has turned MCS into a quantitative imaging tool, and it is uniformly a **second-moment** tool. Jansen & Schütze (2018, *Appl. Phys. Lett.* 112, 144101) reconstruct the 3-D material-budget distribution of cm-scale objects from the **variance** of the deflection-angle distribution per pixel, fed through an inverse Radon transform, reaching ~50–180 µm edge resolution; the DATURA scattering studies (Jansen et al.), the EUTelescope passive-scatterer/GBL analysis, and the EUDAQ "material budget imaging" pipeline all map the **width** of the kink-angle distribution to x/X₀ via Highland. Two numbers from this body of work anchor our paper: the technique runs at DESY fluxes of order kHz/cm², and a single calibration wedge image consumed **~470 million tracks**. The distribution's *shape* is, throughout, at most a systematic to be suppressed by robust width estimators. **No one in this ecosystem has promoted shape to a signal channel carrying information that width cannot** — namely sub-resolution porosity/texture at fixed areal density. This is the narrow-but-real gap; our paper does not over-claim an imaging system on top of it, it delivers the design rule and the honest cost accounting.

### 2.3 Additively-manufactured and porous low-mass structures are already in the beam path

This is the instrumentation hook that makes the paper a NIM A/JINST paper rather than a probability note. Porous, low-density structures sit inside the active volume of essentially every modern tracker, where they are treated as **homogeneous averaged material budget**: carbon-foam local supports give the ATLAS IBL a per-track radiation length of ~1.88% X₀; ALICE ITS3 cools its sub-50 µm sensors on carbon-foam wedges chosen for low density; CBM STS, scintillating-fibre trackers, and HL-LHC upgrades all rely on foam/Rohacell/CFRP supports specified by material budget. In parallel, additive manufacturing is moving into the detectors themselves: Hohlmann's 2013 "grand challenge" white paper, the 3DET collaboration's 3D-printed segmented plastic scintillators with light yields comparable to cast/extruded material (Weber et al., *Commun. Eng.* 2025; Kose, NUFACT 2024), and CERN/ALICE printed mechanical prototypes. The community characterizes these parts by **averaged X/X₀, dose, and mechanics** — never by the *shape* of the scattering they induce — and **has no analytic criterion for when a given infill/cell-size/topology can safely be averaged into a homogeneous Highland slab for tracking.** That missing criterion is exactly our deliverable, and its audience is concrete and growing.

### 2.4 Geant4 condensed-history fidelity in boundary-dense media is a live issue — a required systematic *and* an opportunity

Tail fidelity in Geant4 MCS is configuration-dependent and actively studied. Against MuScat muon data, the WentzelVI multiple-scattering model (χ²/n ≈ 1.7) and the single-scattering model (χ²/n ≈ 1.4) reproduce the **tail** of the distribution markedly better than the default Urbán model; single scattering works "out of the box" while Urbán needs per-setup step-limit tuning (confirmed in soft-proton X-ray-optics and GATE/Geant4 160 MeV proton validations). Electron-backscattering validation shows strong, sometimes non-monotonic sensitivity to the chosen physics configuration across Geant4 versions. **Consequence one:** any kurtosis/shape claim must carry an MSC-model systematic. **Consequence two (the opportunity):** a lattice target forces frequent boundary crossings — precisely the regime where condensed-history algorithms are least validated — so a structured-target shape measurement *doubles as a transport benchmark*. Your repo's choice (FTFP_BERT + EmStandard_opt4 + WentzelVI + single scattering, tightened cuts, small max step) is the right starting point and you should foreground it; it is what lets a referee trust the tails.

### 2.5 The closest prior art is in stochastic-media transport — cite it before a referee finds it

The occupation-time mathematics underlying your p(t) is **not new to physics** — it is mature in neutron/radiative-transfer transport through **binary stochastic media**. The Levermore–Pomraning closure gives ensemble-averaged transport in binary Markov mixtures; Chord Length Sampling (Donovan & Danon; Larmier, Zoia et al.) is the associated Monte-Carlo machinery; and — uncomfortably close — Kiedrowski & Vu (arXiv:2412.19359, Dec 2024) derive the **transit-length distribution**, i.e. the distribution of distance a particle travels within one material of a binary Markov mixture. That is p(t) for the Markov case. **What survives, cleanly:** that community computes p(t) to obtain fluxes, transmission, and reaction rates; **it never maps p(t) onto the angular cumulants of charged-particle MCS, never connects to the Highland/beam-telescope metrology world (the two literatures do not cite each other), and has done no identifiability or information analysis of it.** Our paper is the bridge — and it inherits, for free, (i) closed-form p(t) cumulants for Markov media to benchmark periodic lattices against, and (ii) the field's validation standard: reference solutions are produced by **sampling explicit realizations, transporting per realization, and ensemble-averaging** ("quenched" disorder). That is exactly the quenched-vs-prediction protocol we prescribe, which is what removes the circularity objection. Cite Kiedrowski–Vu prominently in the introduction.

### 2.6 The photon analog frames the gap in one sentence

X-ray **dark-field imaging** is a clinically mature modality in which the small-angle-scattering (dark-field) signal reveals sub-resolution microstructure and porosity *below* the system's spatial resolution, with the classic von Nardroff relation tying angular broadening to the number of structures traversed; directional dark-field extends this to anisotropic microstructure. It is built **entirely on the second moment.** For charged particles the second moment is *already spent* on areal density (Highland), so any sub-resolution texture information is **forced into higher cumulants.** That single contrast — photons get texture from the 2nd moment, charged particles must pay in the 4th — is the cleanest available statement of why this problem is non-trivial and unoccupied.

### 2.7 The gap, in one sentence

> **Geometry-induced** (as opposed to cross-section-induced) non-Gaussianity in charged-particle MCS has **no predictive theory, no validation in boundary-dense media, and no instrumentation criterion** — even though the structures it describes (printed and foam low-mass supports) already sit in the beam path of every modern tracker.

Your proposal sits exactly on this gap. The job of this paper is to occupy it with the minimum rigor an instrumentation referee will accept.

---

## 3. Methodology (the least-work, non-circular version)

**Theory (the only genuinely new theory; do this with your mentor).**
1. Keep your closed form, but re-cast the analysis in **cumulant space**: fourth *cumulants* add under convolution, fourth *excess-kurtoses* do not. The measured kink is target ⊕ telescope ⊕ air, so subtract at the κ₄ level using the empty-frame and solid-control runs. (This fixes the "Δκ subtraction" your critique flagged; it is algebra, not new compute.)
2. Derive **N_eff = L/(2 ℓ_int)** from Var(t) = double integral of the indicator autocovariance along the beam, with ℓ_int the directional integral correlation length. Show it (i) reduces to N_eff = 1 for an extruded lattice (recovering your binary limit), (ii) predicts the gyroid suppression from its computable two-point function, (iii) reduces to the Markov benchmark for exponential chords (your free check against Kiedrowski–Vu). **This is the theoretical centerpiece** — say plainly it is transfer-level stereology, and cite the stochastic-media lineage for pedigree.
3. Add the intrinsic thickness-dependent baseline κ_M(t) to first order in t/X₀, so the geometric signal is correctly described as sitting on a non-zero, thickness-dependent floor.

**Estimation (drop raw sample kurtosis as the headline).** Report a triad so no single fragile statistic carries the claim: (a) bootstrap-CI'd fourth **cumulant**; (b) a robust **quantile-based** shape statistic; (c) a two-component Gaussian-mixture **MLE** with the resolution kernel fixed — its mixture weight directly estimates f, giving a closure test against the mass-measured f. The MLE is the most physical and the most referee-proof.

**Simulation (reuse, then push into the break).**
- *Re-analyze* the existing 5-geometry × 4-infill × 3-energy campaign with the cumulant deconvolution and bootstrap CIs above. No new runs for this part.
- *Targeted new runs* into the regime where the line-integral picture should fail: shrink cell size and/or lower momentum until lateral diffusion smears p(t). **This is where the result lives** — the divergence between the analytic prediction and full Geant4 is the empirical content. Reuse your existing physics list and geometry pipeline; this is a moderate, not massive, campaign.
- *Print-realism check (keep small):* voxelize the actual sliced g-code for one or two geometries (layer ridges, seams, measured line widths) and show how far real-print imperfection moves Δκ₄. Preempts the obvious experimental objection; can be one figure.
- *MSC-model systematic (keep minimal):* a one-setting single-scattering reference cross-check (one geometry, one energy, one infill) plus a step-limit/production-cut scan. **Flag:** pure single-scattering is your only genuinely expensive item (≈10–100× per event) — run it at *one* point as a systematic, do **not** grid it.

**Hardware metrology (cheap, in parallel).** Mass → effective f for all nine targets; strut/wall width via calibrated optical microscope at ≥10 sites per target; µCT on even one target if any partner can provide it. **Print and add the missing control:** a *solid* slab whose areal density equals the 40% lattice (≈4 mm solid PLA) — the cleanest same-t/X₀ comparator, and it costs pennies. **Add a LICENSE file to the repo** (your "anyone can carry it forward" claim is empty without it).

**Beam module (conditional, ~+2 months if BL4S lands).** Prioritize the lowest momentum (largest shape-to-resolution ratio); run order empty → solid → equal-mass control → rectilinear → gyroid → rest; analyze with straight upstream/downstream triplet fits (avoid GBL's internal Gaussian-MS assumption biasing the very tails you measure).

---

## 4. Minimal experiment list (ordered; E0 is the kill-switch and the result generator)

- **E0 — find the break (do first).** Take one matched pair tuned to equal f and equal ℓ_int (e.g. rectilinear vs gyroid) and sweep cell size / momentum in full Geant4 until the prediction and transport diverge. Outcome decides the paper's spine: if a clean break exists, the criterion (sub-claim 3) is the headline; if agreement is good everywhere feasible, the design rule "structure is safely averageable here" is the headline. **Both are publishable — you just need to know which by week 2.**
- **E1 — geometry statistics.** Ray-trace p(t), the two-point function S₂, and ℓ_int for all nine geometries (small extension of your existing ray-tracing script; CPU-days). Produces the **N_eff collapse plot** — all topologies on one curve — which is the money figure.
- **E2 — re-analysis.** Cumulant-deconvolved Δκ₄ with bootstrap CIs across the existing campaign; mixture-MLE f vs mass-measured f closure.
- **E3 — affordability.** From the analytic mixture likelihood, track count to detect the geometry-induced shape at fixed areal density; compare to the ~10⁸-track width-imaging scale. (Answers concern #4 as a result.)
- **E4 — print-realism.** One/two voxelized g-code geometries; Δκ₄ shift vs ideal STL.
- **E5 — MSC systematic.** One-setting single-scattering reference + step/cut scan. *(Flagged: only nontrivial compute.)*

---

## 5. Baselines

Highland single-Gaussian and Lynch–Dahl 98%-central (width baselines); **Frühwirth–Liendl interaction-induced mixture** fitted to the *solid* control (the baseline that proves your effect is geometric, not intrinsic); pure single-scattering Geant4 (transport ground truth, one point); the **equal-areal-density solid slab** (the experimental degeneracy-breaking baseline); width-channel track-cost numbers from the DESY/MBI literature as external anchors for E3.

## 6. Evaluation metrics

σ_meas/σ_Highland with a systematics budget; deconvolved Δκ₄ with bootstrap CIs per setting; slope and χ² of Δκ₄ vs the scale-mixture prediction; **fitted exponent of Δκ₄ vs N_eff (theory predicts −1) and the N_eff collapse across topologies**; mixture-weight-recovered f vs mass-measured f (closure); Anderson–Darling GoF of the mixture model vs a single Gaussian; inter-physics-list spread as the simulation systematic; location of the homogeneous-approximation validity boundary in (cell size, momentum).

## 7. Expected contributions

1. A closed-form, Geant4-validated extension of the Highland width picture to **structured low-mass targets**, with correct cumulant-level treatment of intrinsic tails and instrumental convolution.
2. The **N_eff correlation-length law** unifying binary lattices and continuous (TPMS) topologies on a single curve — the one piece of genuine theoretical depth, delivered with stochastic-media pedigree.
3. A **practical homogeneous-approximation validity criterion** for porous/printed detector components — a usable design rule the foam-support and 3DET communities currently lack.
4. A **quantitative benchmark of Geant4 MSC configurations in boundary-dense periodic media**, a regime where validation is thin.
5. An **open dataset + code release (with a license)** and, conditionally, a beam measurement. Two forward hooks carried in the discussion *with numbers but no claims*: the therapy-energy estimate of geometric vs nuclear-halo kurtosis, and the tracks-per-pixel cost of a shape channel in scattering tomography.

## 8. Paper outline

§1 Introduction — geometry-induced vs interaction-induced non-Gaussianity; the gap across three communities; the foam/printed-support motivation.
§2 Theory — scale-mixture cumulants; κ_M(t); N_eff from chord autocorrelation; convolution algebra.
§3 Targets and metrology.
§4 Simulation framework and physics-model systematics.
§5 Results — width invariance; scale-mixture shape law; N_eff collapse; topology discrimination; **the homogeneous-approximation break and the validity criterion**; print-realism degradation.
§6 Affordability of a shape channel (the honest cost accounting) / beam results if available.
§7 Discussion — applicability domain; AM and foam detector components; therapy and imaging outlooks; limits of the binary model.
§8 Conclusions.
*Figures:* your existing Figs. 4–7 survive almost intact; **add the N_eff collapse plot and the physics-list comparison.**

---

## 9. Venue — candid assessment

You said NIM A or JINST is fine. They are not equally likely for a **no-beam** paper, so submit in this order:

| Venue | Fit for this paper | No-beam odds (well-executed, mentor corresponding, post-revision) | With beam data | Notes |
|---|---|---|---|---|
| **JINST** | Excellent — tolerant of methods/simulation/feasibility; the tomography lineage lives near here | **~40–55%** | ~55–65% | **Recommended primary.** Lowest-friction home for sim+theory+criterion. |
| **NIM A** | Good *if* the instrumentation criterion is foregrounded; weaker if it reads as a probability note | **~30–45%** | ~55–70% | The stretch of the two. Lead with the foam/printed-support utility, not the math. |
| **EPJ Plus** | Good; broader scope, gentler bar | ~50–60% | ~60% | Reliable fallback. |
| BTTB workshop / IEEE NSS-MIC record | Good low-stakes milestone | ~80% | ~85% | Do this regardless; non-archival exposure for the team. |
| PRE / Mach. Learn. Sci. Technol. | Native home of the *information-theory* version, not this one | — | — | Only if you build the bigger paper instead. |

Estimates are subjective, ±15 points; treat them as planning numbers. **Post to arXiv (physics.ins-det) before journal submission in every branch** — for a student team the preprint plus the open repo is most of the reputational payoff even if the journal says no.

---

## 10. Where ML earns its place here — candidly, almost nowhere

You asked to be told outright if ML adds nothing. **For this least-work NIM A/JINST paper, ML is decoration — leave it out of the core.** Reasoning:

- The honest baseline for "a sample-efficient sufficient statistic" is **not raw moments**, it is the **analytic likelihood / score of the scale-mixture family**, which you can evaluate cheaply because you have the parametric forward model. A learned statistic will, in-domain, merely re-learn that score — so "ML beats kurtosis 10–100×" is true but **vacuous**, because the analytic likelihood beats kurtosis by the same factor for free. That is your E3, and it needs no neural net.
- ML would only earn a result under **misspecification** — when full Geant4 transport (lateral wandering, κ_M(t), print noise) breaks the analytic family and a learned statistic beats the analytic likelihood. That comparison is genuinely interesting, but it is the spine of the **bigger PRE/MLST paper**, not the least-work instrumentation paper, and it adds real work (training, calibration, domain-shift handling).
- **If** you later build that paper, the one structurally load-bearing ML use is a **classifier two-sample test** as the operational measure of an identifiability claim (AUC vs track count = a lower bound on distinguishability). Note it as future work; do not spend effort on it now.

One-sentence outlook in the discussion is the right dose: "a learned summary statistic or simulation-based inference could improve sample efficiency under model misspecification; we leave a calibrated study to future work."

---

## 11. Timeline (sim-first, least-work)

- **Weeks 1–2:** E0 (find the break) + theory hardening (cumulant deconvolution, N_eff derivation) with mentor. *Decision point: which sub-claim is the headline.*
- **Weeks 2–6:** E1 (geometry statistics + N_eff collapse), E2 (re-analysis), E3 (affordability); metrology + print the equal-mass control in parallel; add repo license.
- **Weeks 5–8:** E4 (print-realism), E5 (one-point SS systematic + step/cut scan).
- **Weeks 8–14:** write; arXiv preprint; submit to JINST.
- **+~8 weeks if BL4S lands:** beam module → §6; resubmit/upgrade.

Realistic time to first submission: **~3.5–4 months**, almost entirely on hardware you already have plus a modest cluster allocation.

---

## 12. Kill criteria / the single risk that sinks it

**Pre-register both branches before you start** so that whichever paper you end up writing, the outcome was a *test*, not a salvage:

- If the single-scattering reference disagrees with WentzelVI+SS on Δκ₄ by ≫10%, **pivot to a Geant4-benchmarking framing** (still publishable; emphasis shifts toward the transport-validation contribution).
- If print-realism shifts Δκ₄ by an amount comparable to the topology differences, **drop the topology-discrimination claim** and narrow to the f-scaling law with measured f_eff.

**The one risk that actually sinks the paper:** a *double null in the wrong place* — the line-integral prediction never measurably breaks at feasible thinness **and** is adequate everywhere, leaving "we confirmed our own closed form," i.e. the original circularity objection resurrected. You cannot fully eliminate this (it is honest scientific uncertainty), but you **price it out in two weeks by running E0 first**: if there is a clean break, the criterion is your headline; if there is not, the *design rule* ("structure of this scale is safely averageable — here is the proof and the bound") is the headline, and that is still a contribution the foam/printed-support community does not currently have. Either way you have a paper; E0 tells you which one, before you have spent anything.

---

## 13. Three actions this week (highest leverage)

1. **Run E0.** One matched pair, sweep cell size/momentum in full Geant4, find or bound the break. This single result chooses the paper.
2. **Switch the headline statistic** from sample kurtosis to deconvolved fourth **cumulants + mixture-MLE**, and write the **N_eff** derivation. These are the two changes that move you from "clever proposal" to "defensible paper."
3. **Print the equal-areal-density solid control** (~4 mm solid PLA) and **add a LICENSE** to the repo.

---

## References (key anchors; full list to be expanded in the manuscript)

**MCS theory & angular-distribution structure**
- G. Molière, *Z. Naturforsch.* A2, 133 (1947).
- V. Highland, "Some practical remarks on multiple scattering," *Nucl. Instrum. Methods* 129, 497 (1975).
- G. Lynch, O. Dahl, "Approximations to multiple Coulomb scattering," *Nucl. Instrum. Methods* B58, 6 (1991); PDG *Review of Particle Physics* (passage of particles through matter).
- R. Frühwirth, M. Liendl, "Mixture models of multiple scattering," *Comput. Phys. Commun.* (Gaussian-sum / mixture treatment of intrinsic MCS tails).

**Beam-telescope scattering metrology & tomography (width-based)**
- H. Jansen, P. Schütze, "Feasibility of track-based multiple scattering tomography," *Appl. Phys. Lett.* 112, 144101 (2018); arXiv:1709.01009.
- H. Jansen et al., "Scattering studies with the DATURA beam telescope," arXiv:1903.04169.
- EUTelescope: T. Bisanz et al., "A modular reconstruction framework for beam telescope data," arXiv:2011.10356 (passive-scatterer/GBL analysis).
- Y. Liu et al. (EUDAQ2) / material-budget-imaging pipeline, arXiv:1909.13725 (the ~470 M-track calibration scale).
- J.-H. Arling et al., "Material budget imaging with multi-GeV electrons" (DESY MBI).

**Additive manufacturing & porous low-mass structures in detectors**
- M. Hohlmann, "Printing out particle detectors with 3D-printers," arXiv:1309.0842 (2013).
- T. Weber et al. (3DET), "Additive manufacturing of a 3D-segmented plastic scintillator detector…," *Commun. Eng.* (2025); arXiv:2312.04672; arXiv:2412.20267.
- ATLAS IBL: "Production and integration of the ATLAS Insertable B-Layer," arXiv:1803.00844 (carbon-foam staves, 1.88% X₀).
- ALICE ITS3: "ALICE ITS3: the first truly cylindrical inner tracker," arXiv:2111.09689 (carbon-foam supports).
- Carbon-foam thermo-mechanical characterization for trackers: arXiv:2209.09561 (low-material-budget framing).

**Geant4 condensed-history MSC fidelity**
- V. Ivanchenko et al., "Geant4 models for simulation of multiple scattering" (WentzelVI/SS vs Urbán tail χ²/n).
- A. Lechner et al., soft-proton scattering validation, arXiv:1707.02221 (Urbán needs tuning; SS out of the box).
- GATE/Geant4 MCS evaluation, 160 MeV proton beam (*Nucl. Instrum. Methods* B, 2017).
- M. Batič et al., "Validation test of Geant4 electron backscattering," arXiv:1502.01507 (config sensitivity).

**Stochastic-media transport (closest prior art)**
- B. C. Kiedrowski, E. H. Vu, "Transit-length distribution for particle transport in binary Markovian mixed media," arXiv:2412.19359 (2024) — **the must-cite p(t) precedent.**
- C. Larmier, A. Zoia et al., "Monte Carlo chord-length sampling for d-dimensional Markov binary mixtures," arXiv:1708.00765; "Poisson-box sampling…," arXiv:1708.04260.
- Levermore–Pomraning closure and Chord Length Sampling lineage (Adams–Larsen–Pomraning; Donovan & Danon; Brantley).

**Photon analog**
- X-ray dark-field imaging (grating interferometry): von Nardroff small-angle-scattering relation; directional dark-field for anisotropic microstructure (sub-resolution texture from the 2nd moment).
