# STATE — highland-jinst-repo

Live state across the 13-session build. `ROADMAP.md` holds the plan + checkboxes; this file
holds the session log, the numbers as they land, and the gate results. Update at the end of
every session.

**HEADLINE = UNSET** (set in S6 after E0 + E2; see ROADMAP "HEADLINE BRANCH").

---

## Session log

| S | Date | What happened |
|---|------|---------------|
| S0 | 2026-06-20 | Distilled `ROADMAP_SOURCE.md` → `ROADMAP.md` (4 sub-claims, E0–E5, BUILD + FIGURE manifests, venue=JINST/elsarticle, HEADLINE placeholder). Scaffolded `sim/ geom/ data/ analysis/ figs/ paper/`. Added MIT (code) + CC-BY-4.0 (data) licenses, README, .gitignore. `paper/` compiles a near-empty elsarticle PDF via `make pdf`. Committed + pushed. |
| S1 | 2026-06-20 | Verified `paper/references.bib` (33 refs, elsarticle-num, 6 thematic blocks): all arXiv IDs checked vs arXiv API, all DOIs/vols/pages vs Crossref — **0 fabricated, 0 unverified**. Kiedrowski–Vu (2412.19359) VERIFIED → STOP cleared. Caught 6 plan errors (Fioretti≠Lechner; Kim≠Batič; 1909.13725=EUDAQ2 not MBI→added Arling; Frühwirth=2001; Jansen res ~50µm not 50–180; 470M/kHz not from Jansen–Schütze). Extracted paraphrased cited-claim loci for the 4 load-bearing sources → `LIT_NOTES.md`. Gap stress-tested (30+ queries) + two-literatures-disjoint confirmed by direct reference-list reads: **gap HOLDS, no direct threat**; narrowed wording ("geometry- vs cross-section-induced", "kurtosis-based criterion") and added 4 cite-and-distinguish refs (su1996, gottschalk2010, poley2021, cmstracker2024). bibtex `\nocite{*}` test clean. Committed + pushed. |

---

## Headline numbers (fill as they land)

| Quantity | Symbol | Value | CI / systematic | Source (E#, session) |
|---|---|---|---|---|
| Highland-validation residual | (σ_meas/σ_Highland − 1) | — | — | S2 (fill) |
| Width invariance across topologies | max\|σ_meas/σ_Highland − 1\| | — | — | E2 / S6 |
| Δκ₄ vs N_eff fitted exponent | (theory = −1) | — | — | E2 / S6 |
| Mixture-MLE f vs mass f (closure) | f_MLE − f_mass | — | — | E2 / S6 |
| Break location | (cell size, momentum) | — | — | E0 / S6 |
| Shape-channel track count | N_tracks | — | — | E3 / S7 |
| Print-realism Δκ₄ shift | δ(Δκ₄) | — | — | E4 / S8 |
| MSC-model systematic spread | Δκ₄ spread | — | — | E5 / S9 |

---

## Gate results

| Gate | Session | Status | Notes |
|---|---|---|---|
| GATE 0 | S0 | PASS | roadmap+scaffold+license present; `cd paper && make pdf` compiles a 2-page elsarticle PDF (needed user-tree install of `elsarticle`+`siunitx` at `~/Library/texmf`); committed + pushed to origin |
| GATE 1 | S1 | PASS | 33/33 refs verified (0 UNVERIFIED); Kiedrowski–Vu confirmed; `LIT_NOTES.md` has paraphrased cited-claim loci for the 4 load-bearing sources; gap confirmed + narrowed in writing (§4b, 6 threats neutralized); references.bib passes bibtex `\nocite{*}` test (33 bibitems, 0 Warning--, 0 errors) and the real `make pdf` still exits 0 |

---

## Kill-criteria watch (pre-registered; see ROADMAP_SOURCE §12)

- [ ] If single-scattering vs WentzelVI disagree on Δκ₄ by ≫10% → pivot to Geant4-benchmark
  framing (Branch C).
- [ ] If print-realism shifts Δκ₄ ~ topology differences → drop topology-discrimination
  claim; narrow to f-scaling with measured f_eff.
- [ ] **The one risk:** double null (prediction never breaks at feasible thinness AND is
  adequate everywhere) → fall back to design-rule headline (Branch B). E0 (S4) prices this
  out in week 2.
