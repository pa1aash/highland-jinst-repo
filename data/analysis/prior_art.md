# prior_art.md — S7B novelty / prior-art audit

> **UPDATE (2026-07-16, Phase-1 fix pass):** the must-cite / must-distinguish items surfaced
> below have since been WIRED INTO the manuscript. In particular `koch2024` (ATLAS ITk material
> budget via positron MCS) is now present in `paper/references.bib` and cited in the
> Introduction, so the "NOT CITED, MUST-CITE" labels below are STALE. `docs/LIT_DELTA.md` is the
> current, authoritative reference-status record — read it, not the status flags in this file.
> Stolzenberg et al. 2017 was also added this phase; the only deliberately-unwired item is the
> optional Vu–Kiedrowski 2021 energy-straggling companion.

Surfacing pass (NOT a substitute for a field-expert search — see Limitations). Engines:
Consensus connector, web search, Crossref API, arXiv API. Goal: surface obvious prior art,
assemble the must-cite / must-distinguish set, and flag anything that PRE-EMPTS a core claim.

## Core claims being defended (from the abstract / STATE.md)
- **C1 — N_eff⁻¹ kurtosis law:** geometry imprints an excess 4th cumulant
  Δκ4 = 3a²Var(t) ∝ N_eff⁻¹, N_eff = f(1−f)L²/Var(t) (the *width* is geometry-blind; the
  *shape* is not). Energy-universal, Geant4-confirmed.
- **C2 — periodic-vs-stochastic cell-independence dichotomy:** periodic lattices have
  cell-independent (topology-fixed) N_eff; stochastic (voronoi) N_eff ∝ 1/cell.
- **C3 — homogeneous-shape validity boundary:** the kurtosis-recovery cell c_homog ~ µm is
  far finer than the line-integral break c_break, so printed lattices and detector foams
  (~100–500 µm) fail the homogeneous *kurtosis* at all practical momenta.

## VERDICT: no confirmed pre-emption — novelty holds (one residual risk flagged)
No source found derives the MCS-angular-kurtosis N_eff⁻¹ scaling, the periodic-vs-stochastic
dichotomy, or the homogeneous-shape foam boundary. The closest neighbour (Vu–Kiedrowski 2021
angular deflection in binary Markovian media) is the same *observable* but stochastic-only,
electron condensed-history, and — pending an unverified paywalled full text — at the
distribution/low-moment level. Classified RELATED-BUT-DISTINCT; full text owed (see Flag).

---

## Literature 1 — MCS / Highland / Molière through heterogeneous, granular, porous media
Queries: "MCS angular distribution in porous/composite media effective-medium validity";
"MCS porous heterogeneous effective density kurtosis non-Gaussian tail"; "proton MCS through
porous lattice effective number of cells excess kurtosis scaling".

- **Finding:** the "MCS in heterogeneous media" literature is overwhelmingly *wave* transport
  (acoustic/EM/light) in random media — Torquato et al. 2020 (PRX, nonlocal effective EM,
  10.1103/PhysRevX.10.021002), Maxwell-Garnett (Mallet 2005), poroelastic Biot. **Different
  physics** (homogenization concept only). → BACKGROUND.
- Charged-particle MCS hits are all **homogeneous-medium**: Verbeek 2021 (Med. Phys.,
  10.1002/mp.14860, experimental proton MCS angles in Al/brass/PMMA — width metrology);
  Bondarenco 2016 (PRD, soft/hard MCS component separation in an *amorphous* medium);
  Sigmund & Winterbon 1974 (NIM, small-angle MCS angular distributions). → BACKGROUND
  (non-Gaussian MCS shape is known, but homogeneous; no geometry/porosity N_eff law).
- **No N_eff-type effective-medium-validity scaling for MCS exists here. No pre-emption.**

## Literature 2 — effective-medium / homogenization BREAKDOWN for charged-particle transport
Queries: "homogenization breakdown effective-medium validity charged-particle radiation
transport stochastic binary media"; Crossref chase on Kiedrowski/Vu Markov-media cluster.

- **CLOSEST PRIOR ART — the Kiedrowski–Vu binary-Markovian-media line (University of Michigan):**
  - **Kiedrowski & Vu 2024, "Transit-Length Distribution for Particle Transport in Binary
    Markovian Mixed Media"** (arXiv:2412.19359). **ALREADY CITED** as `kiedrowski2024`.
    Verified from the abstract: establishes the telegraph↔Markov-mixture correspondence and
    the *transit-length* (chord/path-length) distribution + atomic-mix limit; **does NOT**
    compute the angular distribution, the kurtosis/N_eff scaling, periodic geometry, or a
    homogenization boundary. It is the **Var(t) INPUT** my N_eff law consumes. →
    RELATED-BUT-DISTINCT (already cited & distinguished; S1 STOP cleared — re-confirmed).
  - **Vu & Kiedrowski 2021, "Angular Deflection Distribution for Condensed History Electron
    Transport in Binary Markovian Media"**, Trans. Am. Nucl. Soc. **125**, 427 (2021),
    DOI 10.13182/t130-36565. **NOT CITED — MUST-CITE / MUST-DISTINGUISH (closest neighbour).**
    Computes the *angular-deflection* distribution (the same observable class) for charged
    particles in two-phase stochastic media. → see Flag below.
  - Vu & Kiedrowski 2021, "Energy Loss Straggling Distribution …", Trans. ANS 125,
    DOI 10.13182/t130-36566 — companion (energy analog). Cite as part of the line.
- **Scalar-transport homogenization-breakdown criteria (Levermore–Pomraning lineage):**
  Olson 2017 (reduced-order binary-stochastic radiation transport, *higher-order statistics*);
  Prinja 2021 (LP closure validity/breakdown, random chord lengths); Gao et al. 2024/2025
  (binary-stochastic radiative transfer, a **critical particle size l_p/L > 0.1** for
  inhomogeneous mixing; *Matter Radiat. Extremes* / *Phys. Rev. E*). These are the conceptual
  analog of c_break/c_homog **but for scalar radiative/neutron transport (opacity, reaction
  rates) — NOT the MCS angular-distribution shape.** The bib already carries this lineage
  (levermore1986, adams1989, larmier2018cls, larmier2018pbs). → RELATED-BUT-DISTINCT (different
  transported quantity); optionally add Olson 2017 or Gao 2024 to sharpen the "exists for scalar
  transport, not for MCS angle" distinction.
- **No pre-emption:** none of these derive the MCS *angular kurtosis* N_eff⁻¹ law, the
  periodic dichotomy (Markovian framework is stochastic-only), or the printed-lattice/foam
  shape boundary.

## Literature 3 — additively-manufactured detector components & their scattering
Queries: "3D-printed / additively-manufactured particle detector multiple scattering material
characterization proton".

- Hohlmann 2013, Weber 2025 / Kose 2024 (arXiv:2412.20267) — 3D-printed plastic scintillators
  (FDM/FIM, light yield, attenuation length). **ALREADY CITED** (hohlmann2013, weber2025,
  kose2024). → BACKGROUND / application motivation. None compute the MCS angular distribution
  through the printed structure. No pre-emption.

## Literature 4 — non-Gaussian / kurtosis / higher-moment MCS angular distribution
Queries: "fourth moment / kurtosis of MCS angular distribution scaling with number of
scatterers, CLT convergence"; "Gaussian scale mixture MCS path-length variance porosity excess
kurtosis effective cell count".

- The MCS non-Gaussian tail (single-scattering 1/θ⁴, CLT-failure) is textbook — PDG, Highland,
  Molière, Lynch–Dahl, Gottschalk 2010, Frühwirth 2001 (mixture models) — **all cited**, all
  homogeneous-medium. → BACKGROUND.
- **Width-based material-budget via MCS through detector structures** (the channel my Result 1
  calls geometry-blind): **Koch et al. 2024/25, "Measuring the ATLAS ITk pixel detector material
  via multiple scattering of positrons at the CERN PS"**, *Eur. Phys. J. C*,
  DOI 10.1140/epjc/s10052-025-14092-2 — **NOT CITED, MUST-CITE** (recent, direct: material
  budget from the RMS scattering angle of a *structured* module; stays at the 2nd moment).
  Adam 2024 = `cmstracker2024` (cited); Poley 2021, Jansen 2018, Arling 2022 (cited). →
  RELATED-BUT-DISTINCT — these REINFORCE C1 (the field images structure via the MCS *width*, not
  the shape/kurtosis).
- **Proton-CT non-Gaussian scattering:** pCT explicitly handles non-Gaussian WEPL/angle
  distributions (skew + positive kurtosis) and the most-likely-path through *heterogeneous*
  material; e.g. "Scattering proton CT" (Krah et al. 2020, *Phys. Med. Biol.* 65, 225015,
  PMID 32998114) uses the scattering signal itself. → RELATED-BUT-DISTINCT — the pCT kurtosis is
  **nuclear-tail-driven in continuous material**, not the porosity-induced N_eff scaling; worth a
  cite-and-distinguish so a referee sees we know the pCT scattering literature.

---

## Must-cite / must-distinguish set (NEW, not in references.bib)
1. **Vu & Kiedrowski 2021, angular deflection in binary Markovian media** — Trans. ANS 125, 427,
   DOI 10.13182/t130-36565. CLOSEST neighbour; cite + distinguish (electron condensed-history,
   stochastic-only, low-moment vs our proton-MCS N_eff⁻¹ kurtosis + periodic dichotomy + boundary).
   **Full text UNVERIFIED — residual pre-emption risk; obtain & read (Flag).**
2. **Koch et al. 2024/25, ATLAS ITk material budget via positron MCS** — EPJ C,
   DOI 10.1140/epjc/s10052-025-14092-2. The width-channel-through-structure foil for C1.
3. **Vu & Kiedrowski 2021, energy-loss straggling** — Trans. ANS 125, DOI 10.13182/t130-36566.
   Cite as part of the Kiedrowski–Vu line (energy analog of the angular paper).
4. *Optional, to sharpen the distinction:* one scalar-transport homogenization-breakdown ref —
   Olson 2017 (reduced-order binary-stochastic transport, higher-order statistics) or Gao et al.
   2024 (critical l_p/L for radiative transfer). Establishes that effective-medium-validity
   criteria exist for *scalar* stochastic transport but not for the MCS angle.
5. *Optional:* Krah et al. 2020 "Scattering proton CT" (10.1088/1361-6560/abbd18) — pCT scattering
   signal, to cite-and-distinguish the nuclear-tail vs geometry-induced kurtosis.

## Bib correction noted (do not edit manuscript this session)
`kiedrowski2024` lists the second author as **"Vu, Eric H."** — the correct name is
**Emily H. Vu** (arXiv:2412.19359; Trans. ANS 125). Fix in the S8 reference pass.

## Flag — the single residual pre-emption risk → CLOSED BY DECISION (2026-07-16)
The **Vu–Kiedrowski 2021 angular-deflection** paper computes the same observable class (angular
deflection in two-phase stochastic media). Its full text is a **paywalled 1-page ANS Transactions
summary** that this automated sweep could not read. The companion 2024 transit-length paper "stays
at the transit-length / 2nd-moment level," and the Markovian framework is stochastic-only (cannot
express the periodic cell-independence dichotomy), so the pre-emption risk to C1–C3 is judged
**LOW but NON-ZERO**. **Action owed in the field-expert pass:** obtain Trans. ANS 125 p.427 (or
Vu's Michigan thesis) and confirm it does NOT derive a 4th-moment / N_eff kurtosis scaling. If it
does, C1 must be repositioned (we would extend the electron-stochastic result to proton-MCS +
periodic lattices + the homogeneous-shape boundary, which remain ours regardless).

> **RESOLUTION (2026-07-16) — CLOSED BY DECISION, not by verification.** Access exhausted:
> the full text could not be obtained through arXiv, ANS's own listing, ResearchGate, Google
> Scholar, or the authors' Michigan pages (members-only Transactions proceeding). Rather than
> leave the item pending, the decision is to **assert no primacy** on the kurtosis-scaling
> result, permanently. The gated primacy placeholder in `01_introduction.tex` is removed; the
> related-work paragraph distinguishes the Kiedrowski–Vu line on structural grounds
> (Markovian-media = stochastic-only, cannot express the periodic-vs-stochastic dichotomy),
> which does not depend on the unread text. Residual unverified risk is scoped to whether that
> one paper's **stochastic-case** angular derivation alone overlaps the N_eff⁻¹ law; it does
> not touch the periodic dichotomy or the foam-shape boundary. Full rationale + referee-response
> posture: `DECISION_LOG.md`, entry 2026-07-16 (NOVELTY-VU). See also `MASTER_AUDIT.md`
> (CLOSED-BY-DECISION).

## Limitations (honest scope)
This is a **non-exhaustive, non-expert surfacing pass.** It cannot replace a field-expert search:
(i) the relevant communities publish in specialized venues poorly covered by general engines —
nuclear-engineering Markov-media transport (Trans. ANS, M&C/ANS proceedings), medical-physics
proton transport (Med. Phys., PMB), detector instrumentation (JINST, NIM A); (ii) several key
items (Vu 2021, ANS proceedings) are paywalled and unread; (iii) negative results ("no one has
done X") are inherently weak from keyword search. The audit surfaces the obvious prior art and the
must-distinguish set; a domain expert pass is still owed before submission.
