# LIT_DELTA — Phase 4 reference verification + novelty rescan (2026-07-10)

Every reference verified to resolve (DOI or arXiv) before entering `paper/references.bib`;
no citation from memory. Novelty rescan re-run to check for direct precedent (a genuine
precedent → STOP + human sign-off; none found).

## References verified + added (BLOCK 7 of references.bib)

| key | ref | status | verified |
|---|---|---|---|
| `yu2024mst` | Yu et al., NIM A **1069** (2024) 169932, "big voxel + angle capping" MST reconstruction | published | title/vol/authors confirmed; DOI 10.1016/j.nima.2024.169932. **Authorship note:** first author is **Yu**, not "Kang" (work order's "Kang, Z." corrected — Kang is a co-author). |
| `yu2025momentum` | Yu, Pan et al., arXiv:2509.12800 (2025), muon momentum + kurtosis | **preprint** (no journal-ref as of 2026-07) | full text confirms it uses kurtosis $K=\mathbb{E}[\theta^4]/\mathbb{E}[\theta^2]^2$ (Eq. 11) as an image-quality metric, **minimised** via momentum correction ($K$ 36.2→9.45; monoenergetic floor $K=2$). |
| `strong2024` | Strong et al., Mach. Learn.: Sci. Technol. **5** (2024) 035002 (TomOpt) | published | DOI 10.1088/2632-2153/ad52e7 confirmed (IOPscience); arXiv:2309.14027. |
| `agostinelli2003` | Agostinelli et al., "Geant4—a simulation toolkit", NIM A **506** (2003) 250 | published | canonical; DOI 10.1016/S0168-9002(03)01368-8. **Notable prior gap: the foundational Geant4 cite was missing.** |
| `torquato2002` | Torquato, *Random Heterogeneous Materials*, Springer 2002 | book | S2 / chord-length statistics bridge; DOI 10.1007/978-1-4757-6355-3. |
| `barndorffnielsen1982` | Barndorff-Nielsen, Kent, Sørensen, Int. Stat. Rev. **50** (1982) 145 | published | canonical normal variance-mean mixture ref; DOI 10.2307/1402598 (the $\kappa_4=3\mathrm{Var}(v)$ lineage concession). |

- `kiedrowski2024` (arXiv:2412.19359, transit-length in binary Markovian media) re-checked:
  **still an unpublished preprint** (no journal-ref) → cited as context only, never load-bearing.
- `koch2024` already present (EPJC 85 (2025) 381 by DOI; arXiv:2412.04686).

## Citations wired (Phase 4)

- Intro related-work: `yu2024mst` (foil — angle-capping treats the geometry signal as noise),
  `yu2025momentum` (kurtosis distinction — same mechanics, momentum mixing, opposite role),
  `torquato2002` (microstructure-statistics bridge).
- Methods: `agostinelli2003` (Geant4). Theory: `barndorffnielsen1982` (scale-mixture concession).
  Conclusions/outlook: `strong2024` (differentiable microstructure→observable map).

## Novelty rescan — queries, top hits, verdict

| query | top hits | precedent? |
|---|---|---|
| "MCS" porous/lattice/foam kurtosis fourth cumulant geometry-induced | radiotherapy MCS (Gaussian core + single-scatter tail), heavy-ion charge fluctuations, emulsion momentum reco | **No** — none address geometry-induced angular kurtosis in porous media |
| homogenization criterion MCS charged particles N_eff effective cell | **all wave/acoustic/EM metamaterial homogenization** (phononic crystals, elastic/dielectric metamaterials) — a different transported quantity | **No** — no N_eff-type criterion for the MCS *angular distribution shape* |
| gyroid/TPMS Geant4 proton MCS angular distribution material budget | X-ray-optics soft-proton scattering, DATURA telescope, radiotherapy MCS-model comparisons | **No** — nothing combines TPMS/lattice geometry with a Geant4 MCS kurtosis law |
| muon tomography kurtosis | `yu2025momentum` (momentum-space kurtosis, opposite role) | **No** (distinguished, not precedent) |

**Verdict: the gap HOLDS.** No direct precedent for (a) a geometry-induced fourth-cumulant
law of the MCS angular distribution through porous/lattice media, or (b) an $N_\mathrm{eff}$-type
homogenisation-validity criterion for MCS *shape*. Closest adjacencies (wave-homogenisation
metamaterial theory; momentum-space muon kurtosis; Markovian transit-length) are cite-and-
distinguish, all handled. **No STOP triggered.** Primacy sentence remains GATED on the
`vu2021angular` full-text reading (unchanged from S7B).
