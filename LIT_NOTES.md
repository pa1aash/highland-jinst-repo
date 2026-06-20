# LIT_NOTES — literature verification + gap check (S1, 2026-06-20)

Backs §1–§2 of the manuscript. Every reference in `paper/references.bib` was
resolved to a real record (arXiv IDs against the arXiv API; DOIs/volumes/pages
against Crossref). **No identifier is fabricated.** Where a source disagrees with
the plan (`ROADMAP_SOURCE.md`), the source wins and the correction is logged here.

Paraphrase only below — no source is quoted beyond a few words.

---

## 1. Verification status — 33/33 VERIFIED, 0 UNVERIFIED

29 from the plan's anchor list (incl. moliere1948, added for accuracy) + 4
threat-rebuttal refs surfaced by the adversarial gap search (su1996,
gottschalk2010, poley2021, cmstracker2024; see §4b). The critical must-cite
**Kiedrowski & Vu (arXiv:2412.19359) is VERIFIED** — GATE 1 STOP condition cleared.

| key | ref (short) | id verified | how |
|---|---|---|---|
| moliere1947 | Molière, ZNA A2 133 (1947) | DOI 10.1515/zna-1947-0302 | Crossref |
| moliere1948 | Molière, ZNA A3 78 (1948) — MCS part II | DOI 10.1515/zna-1948-0203 | Crossref (added S1; the field cites part II for MCS) |
| highland1975 | Highland, NIM 129 497 (1975) | DOI 10.1016/0029-554X(75)90743-0 | Crossref (vol/page exact) |
| lynchdahl1991 | Lynch & Dahl, NIM B58 6 (1991) | DOI 10.1016/0168-583X(91)95671-Y | Crossref (vol/page exact) |
| pdg2024 | PDG (Navas et al.), PRD 110 030001 (2024) | DOI 10.1103/PhysRevD.110.030001 | Crossref |
| fruhwirth2001 | Frühwirth & Liendl, CPC 141 230 (2001) | DOI 10.1016/S0010-4655(01)00403-9 | Crossref |
| jansen2018 | Jansen & Schütze, APL 112 144101 (2018) | DOI 10.1063/1.5005503 / arXiv:1709.01009 | both |
| jansen2018datura | Jansen et al., DATURA, SPP 212 243 (2018) | DOI 10.1007/978-981-13-1313-4_47 / arXiv:1903.04169 | both |
| bisanz2020 | Bisanz et al., EUTelescope, JINST 15 P09020 | DOI 10.1088/1748-0221/15/09/P09020 / arXiv:2011.10356 | both |
| ahlburg2020 | Ahlburg et al., EUDAQ, JINST 15 P01038 | DOI 10.1088/1748-0221/15/01/P01038 / arXiv:1909.13725 | both |
| arling2022 | Arling et al., MBI multi-GeV e⁻, JPCS 2374 012007 | DOI 10.1088/1742-6596/2374/1/012007 | Crossref |
| hohlmann2013 | Hohlmann, arXiv:1309.0842 (2013) | arXiv:1309.0842 | arXiv API (no journal DOI) |
| weber2025 | Weber et al., 3DET, Commun. Eng. 4 41 (2025) | DOI 10.1038/s44172-025-00371-z / arXiv:2312.04672 | both |
| kose2024 | Kose, arXiv:2412.20267 (2024, NUFACT) | arXiv:2412.20267 | arXiv API |
| atlasibl2018 | ATLAS IBL, JINST 13 T05008 (2018) | DOI 10.1088/1748-0221/13/05/T05008 / arXiv:1803.00844 | both |
| its3_2022 | Colella (ALICE), ITS3, JINST 17 C09018 (2022) | DOI 10.1088/1748-0221/17/09/C09018 / arXiv:2111.09689 | both |
| feher2022 | Fehér et al., carbon foams, arXiv:2209.09561 | arXiv:2209.09561 | arXiv API (preprint) |
| ivanchenko2010 | Ivanchenko et al., Geant4 MSC, JPCS 219 032045 | DOI 10.1088/1742-6596/219/3/032045 | Crossref |
| fioretti2017 | Fioretti et al., soft-proton, Exp. Astron. 44 413 | DOI 10.1007/s10686-017-9559-9 / arXiv:1707.02221 | both |
| fuchs2017 | Fuchs et al., GATE/Geant4 160 MeV p, NIM B410 122 | DOI 10.1016/j.nimb.2017.08.006 | Crossref |
| kim2015 | Kim et al., e⁻ backscatter, IEEE TNS 62 451 (2015) | DOI 10.1109/TNS.2015.2401055 / arXiv:1502.01507 | both |
| kiedrowski2024 | **Kiedrowski & Vu, transit-length, arXiv:2412.19359** | arXiv:2412.19359 | arXiv API ✅ critical |
| larmier2018cls | Larmier et al., CLS, JQSRT 204 256 (2018) | DOI 10.1016/j.jqsrt.2017.09.014 / arXiv:1708.00765 | both |
| larmier2018pbs | Larmier et al., Poisson-box, JQSRT 206 70 (2018) | DOI 10.1016/j.jqsrt.2017.10.020 / arXiv:1708.04260 | both |
| adams1989 | Adams, Larsen, Pomraning, JQSRT 42 253 (1989) | DOI 10.1016/0022-4073(89)90072-1 | Crossref |
| levermore1986 | Levermore et al., random-medium transport, JMP 27 2526 | DOI 10.1063/1.527320 | Crossref |
| vonnardroff1926 | von Nardroff, Phys. Rev. 28 240 (1926) | DOI 10.1103/PhysRev.28.240 | Crossref |
| pfeiffer2008 | Pfeiffer et al., dark-field, Nat. Mater. 7 134 (2008) | DOI 10.1038/nmat2096 | Crossref |
| wang2015 | Wang et al., directional dark-field, PRL 114 103901 | DOI 10.1103/PhysRevLett.114.103901 | Crossref |
| su1996 | Su & Pomraning, Fermi-Eyges stochastic, Ann.Nucl.En. 23 1153 | DOI 10.1016/0306-4549(96)00009-6 | Crossref (GT-1) |
| gottschalk2010 | Gottschalk, scattering power, Med.Phys. 37 352 (2010) | DOI 10.1118/1.3264177 | Crossref (GT-2) |
| poley2021 | Poley et al., MBI, JINST 16 P01010 (2021) | DOI 10.1088/1748-0221/16/01/P01010 / arXiv:2105.10128 | both (GT-5) |
| cmstracker2024 | CMS Tracker, radiation length via e⁺ MCS, JINST 19 P10023 | DOI 10.1088/1748-0221/19/10/P10023 / arXiv:2407.13721 | both (GT-5) |

bibtex test: `\nocite{*}` against `elsarticle-num` → 33 entries, 33 bibitems, 0
`Warning--` lines, 0 errors, renders. `make pdf` of the real paper still exits 0.

---

## 2. Corrections to the plan (source overrides ROADMAP_SOURCE)

These are wrong or imprecise in `ROADMAP_SOURCE.md`; the manuscript must use the
corrected forms.

1. **arXiv:1707.02221 is Fioretti et al.**, "Geant4 simulations of soft proton
   scattering in X-ray optics" (Exp. Astron. 44, 413). The plan attributed it to
   **"Lechner."** → cite **fioretti2017**.
2. **arXiv:1502.01507 is Kim et al.** (S.H. Kim, M.G. Pia, …), IEEE TNS 62, 451.
   The plan attributed it to **"Batič."** → cite **kim2015**.
3. **arXiv:1909.13725 is the EUDAQ2 framework paper** (Ahlburg et al.), not a
   dedicated material-budget-imaging study. The DESY **MBI** paper is **Arling
   et al. 2022** (arling2022). Cite both for their right roles.
4. **Frühwirth & Liendl is 2001** (CPC 141, 230–246), not ~2008.
5. **Jansen & Schütze edge resolution is ~50 µm (46–55 µm across 3 positions),
   NOT "50–180 µm."** The "180" in the plan is the number of projection angles
   (0–179°), not microns. (locus: §V, Eq. 4.)
6. **The "~470 M-track / kHz·cm⁻² calibration" figure is NOT in Jansen–Schütze.**
   That paper reports **280 million *simulated* electron tracks** for the whole
   tomographic reconstruction (it is simulation-based; no measured-beam
   calibration, no kHz/cm² flux stated; beam 1.6 GeV/c). (locus: §VI.) The
   ~470 M-track number and the kHz/cm² flux remain **UNVERIFIED to a specific
   source** — treat as folklore until pinned to Arling MBI or an EUDAQ2/MBI
   paper. Do not attribute the 470 M figure to Jansen–Schütze. **[S2+ TODO:
   verify or drop the 470 M number against arling2022.]**

---

## 3. Load-bearing source claims — paraphrased, with loci

### Kiedrowski & Vu 2024 (kiedrowski2024) — the must-cite p(t) precedent
- **Claim leaned on:** they derive the *transit-length distribution* — the pdf of
  the distance a particle travels within one phase of a binary **Markovian**
  (exponential-chord) mixture along a straight path, conditioned on the starting
  material. This is exactly the line-integral / chord distribution p(t) for the
  Markov case, the free benchmark for our exponential-chord limit.
- **Method:** maps to coupled PDEs in (total path, path-in-one-material) that are
  the telegrapher's equations (Kac process); closed-form via modified Bessel
  functions; Monte-Carlo validated. **Locus:** §2 "Transit-Length Distribution";
  exact results Eqs. (22a),(22b); asymptotics §2.2.
- **Foil framing (state carefully):** they apply p(t) only to **transmission and
  stopping power** (CSDA), and **explicitly neglect angular deflection and energy
  straggling, deferring them to companion conference papers**. So: they never
  form the **angular MCS cumulants** from p(t). Phrase as "derive the
  transit-length distribution but apply it to transmission/stopping, never to MCS
  angular cumulants" — do **not** say they are unaware of the angular problem.

### Jansen & Schütze 2018 (jansen2018) — width-only metrology foil
- **Claim leaned on:** reconstructs the 3-D material-budget of a cm-scale object
  from the **variance (2nd moment / width) of the per-pixel kink-angle
  distribution**, via filtered back-projection (inverse Radon) over 180
  projection angles. Genuinely **width-only**: fits Highland Θ₀² per voxel;
  **shape/higher moments are not used as signal.** **Locus:** abstract + §IV.
- **Numbers (corrected):** ~50 µm edge resolution (46.2, 54.5, 52.3 µm at three
  positions; §V, Eq. 4); ~5 µm argued possible at higher statistics; **280 M
  simulated e⁻** total, 1.6 GeV/c (§VI). See Correction 5–6 above.

### Frühwirth & Liendl 2001 (fruhwirth2001) — interaction-induced-mixing foil
- **Claim leaned on:** models the projected MCS angle as a **two-component
  Gaussian mixture (core + heavier tail)**, smoothly parameterized over target
  thickness, compatible with Molière/Highland. The mixing is **cross-section /
  process-induced** (large-momentum-transfer single scatters) for a **single,
  homogeneous** target — a computational device for fast sim + non-Gaussian track
  fitting (Gaussian-sum filter). **This is our foil:** "interaction-induced
  mixing" (one homogeneous scatterer) vs our "geometry-induced mixing" (mixing
  across material phases p(t)). **Locus:** abstract + model-definition sections.

### Ivanchenko et al. 2010 (ivanchenko2010) — physics-list justification
- **Claim leaned on:** vs **MuScat** muon data, **WentzelVI** MSC and
  **single-scattering** reproduce the distribution **tail** better than the
  default **Urbán** model. **Use the Fig. 4 / §6 polyethylene tail numbers:**
  χ²/n = **1.69** (WentzelVI), **1.40** (single scattering), **2.14** (Urbán).
  **Do NOT conflate** with the §5 10-target averages (1.72 / 3.01 / 2.32 — same
  ordering, different sample). **Locus:** Fig. 4 caption, §6. This backs our
  locked physics list (WentzelVI + single scattering for tail fidelity).

---

## 4. Gap check

**The claim:** geometry-induced (not cross-section-induced) non-Gaussianity in
charged-particle MCS has no predictive theory, no validation in boundary-dense
media, and no instrumentation criterion — specifically, no prior work (a) maps
p(t) onto the **angular cumulants** of charged-particle MCS, nor (b) bridges
Highland/beam-telescope metrology to stochastic-media transit-length theory.

### 4a. Two-literatures-disjoint check — CONFIRMED
Full reference lists read directly from the primary PDFs:
- **kiedrowski2024**, **larmier2018cls**, **larmier2018pbs** (stochastic-media):
  cite Levermore, Pomraning, Adams-Larsen-Pomraning, Brantley, Donovan-Danon,
  Torquato, Sanchez, Kac, … — **zero** Highland / Lynch-Dahl / Jansen-Schütze /
  beam-telescope / MCS-metrology references in any of them.
- **jansen2018** (beam-telescope): cites Cormack/Hounsfield (CT), Radon, Molière
  1948, Bethe 1953, **Highland 1975 [25]**, Geant4, DESY telescopes — **zero**
  stochastic-media / chord-length / Levermore-Pomraning / transit-length / binary
  Markov references.
→ The two literatures **do not cite each other** in either direction. The bridge
is genuinely unoccupied; this supports the gap as stated.

### 4b. Gap threats (adversarial search) — VERDICT: gap HOLDS, narrow the wording

A 30+-query adversarial sweep (Semantic Scholar, arXiv, Google Scholar, INSPIRE)
found **no DIRECT THREAT**: no paper maps p(t) onto the **angular cumulants /
kurtosis** of charged-particle MCS, and none bridges Highland/beam-telescope
metrology to stochastic-media transit-length theory for angular statistics. The
partial threats below are real and must be **cited-and-distinguished** in §1–§2 —
each fails the claim in a specific, nameable way. Added to `references.bib` for
exactly this purpose: `su1996`, `gottschalk2010`, `poley2021`, `cmstracker2024`.

| ID | Threat | What it actually does | Why it doesn't close the gap | How to narrow |
|---|---|---|---|---|
| **GT-1** | **Su & Pomraning 1996** (`su1996`), Fermi-Eyges in a binary stochastic medium | Carries charged-particle pencil-beam transport INTO a binary stochastic medium — the closest existing bridge | Stays at the **2nd moment** (Fermi-Eyges Gaussian closure); never forms the 4th cumulant | Position our contribution as going past the variance to the **4th cumulant tied to the shape of p(t)**, not just Var(t) |
| **GT-2** | **Gottschalk 2010** (`gottschalk2010`); heterogeneous scattering power | Integrates local scattering power over position for σ_θ in heterogeneous slabs | Explicitly Gaussian — "Fermi-Eyges can never predict a non-Gaussian distribution" | Cite as proof the heterogeneous-MCS community is width-only by construction |
| **GT-3** | **Kiedrowski & Vu 2024** (`kiedrowski2024`); Larsen-Vasques non-classical transport | Derive p(t)/transit-length for neutral + charged particles | Apply it to **transmission / stopping (range)**, never angular deflection cumulants | State plainly: first to route the transit-length framework through the **angular** cumulant calc |
| **GT-4** | Compound-Poisson-process MCS (Goudsmit-Saunderson / Lewis lineage) | MCS as a compound Poisson process → cumulant generating function exists | **Homogeneous** media, fixed cross-section; no geometry-induced p(t) mixing | The cumulant machinery and the geometry-mixing live in separate domains; we connect them |
| **GT-5** | Beam-telescope MBI, incl. recent (`poley2021` 2021, `cmstracker2024` 2024, DATURA, Arling) | Position-resolved material budget from the **width** of the kink-angle distribution | Width-only; non-Gaussian tails attributed to cross-section (Molière), not geometry; no kurtosis criterion | Say "no instrumentation criterion **based on angular kurtosis**" (not just "no criterion") — MBI is an instrument, but a 2nd-moment one, current as of 2024 |
| **GT-6** | Proton-CT WEPL kurtosis observations | Note empirically that angle/WEPL distributions have positive kurtosis | Attribute kurtosis to **momentum spread + Molière tails**, no geometry→cumulant theory | Distinguish **geometry-induced** (scales with correlation length ℓ_int) from **cross-section-induced** (Rutherford tail) non-Gaussianity |

**Net narrowing of the claim (use this exact scoping in §1):** *geometry-induced*
(distinct from cross-section-induced) non-Gaussianity in charged-particle MCS has
no predictive theory at the level of **angular cumulants beyond the variance**, no
validation in boundary-dense media, and no instrumentation criterion **based on
angular kurtosis**. The two key qualifiers — "geometry-induced vs cross-section-
induced" and "beyond the 2nd moment / kurtosis-based" — neutralize every partial
threat above.

*(Process note: the stress-test agent mis-stated Su & Pomraning's venue as
Radiat. Phys. Chem.; Crossref shows Ann. Nucl. Energy 23, 1153 (1996). All four
added refs were re-verified independently — agent-reported identifiers were not
trusted.)*

### 4c. Photon-analog contrast (supports the gap)
X-ray **dark-field** imaging (pfeiffer2008; directional: wang2015; classic
small-angle relation: vonnardroff1926) extracts sub-resolution microstructure
**from the 2nd moment**. For charged particles the 2nd moment is already spent on
areal density (Highland), so sub-resolution texture is forced into the **4th
cumulant** — the cleanest one-line statement of why the problem is non-trivial
and unoccupied.
