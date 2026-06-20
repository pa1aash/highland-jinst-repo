# STATE — highland-jinst-repo

Live state across the 13-session build. `ROADMAP.md` holds the plan + checkboxes; this file
holds the session log, the numbers as they land, and the gate results. Update at the end of
every session.

**HEADLINE = UNSET** (set in S5 after E0; see ROADMAP "HEADLINE BRANCH").

---

## Session log

| S | Date | What happened |
|---|------|---------------|
| S0 | 2026-06-20 | Distilled `ROADMAP_SOURCE.md` → `ROADMAP.md` (4 sub-claims, E0–E5, BUILD + FIGURE manifests, venue=JINST/elsarticle, HEADLINE placeholder). Scaffolded `sim/ geom/ data/ analysis/ figs/ paper/`. Added MIT (code) + CC-BY-4.0 (data) licenses, README, .gitignore. `paper/` compiles a near-empty elsarticle PDF via `make pdf`. Committed + pushed. |
| S1 | 2026-06-20 | Verified `paper/references.bib` (33 refs, elsarticle-num, 6 thematic blocks): all arXiv IDs checked vs arXiv API, all DOIs/vols/pages vs Crossref — **0 fabricated, 0 unverified**. Kiedrowski–Vu (2412.19359) VERIFIED → STOP cleared. Caught 6 plan errors (Fioretti≠Lechner; Kim≠Batič; 1909.13725=EUDAQ2 not MBI→added Arling; Frühwirth=2001; Jansen res ~50µm not 50–180; 470M/kHz not from Jansen–Schütze). Extracted paraphrased cited-claim loci for the 4 load-bearing sources → `LIT_NOTES.md`. Gap stress-tested (30+ queries) + two-literatures-disjoint confirmed by direct reference-list reads: **gap HOLDS, no direct threat**; narrowed wording ("geometry- vs cross-section-induced", "kurtosis-based criterion") and added 4 cite-and-distinguish refs (su1996, gottschalk2010, poley2021, cmstracker2024). bibtex `\nocite{*}` test clean. Committed + pushed. |
| S2 | 2026-06-20 | **Theory typeset + verified + encoded (GATE 2 PASS).** Role: checked the supplied derivation, did not originate. `THEORY_CHECK.md`: per-equation independent verification — dims (§A), B1 scale-mixture κ₄=3Var(v), B2 floor κ_M=bt linearity + exact 2nd-order residual ½κ_M″Var(t), B3 law-of-total-cumulants κ₄=⟨κ_M⟩+3a²Var(t), B4 κ₄-additivity (γ₂ ratio not additive), B5 subtraction Δκ₄=3a²Var(t), B6 triangular-weight Var(t) identity, B7 N_eff shape law, B8 many-cell N_eff=L/2ℓ_int, B9 extruded N_eff=1 EXACT + verified factor-of-2 note (ℓ_int=L ⇒ asymptote=½ out of regime), B10 telegraph finite-L Var(t) + both limits + λc=ΛsΛv/(Λs+Λv), B11 TPMS suppression chain. **All PASS; 0 invented steps; 0 `\needswork` blockers.** 4 deferred items logged (D1 Highland-log a(t)→S3 residual; D2 Kiedrowski–Vu numerical match→E1/S4; D3 TPMS S₂ oscillation premise→S4; D4 2nd-order floor residual). Typeset → `paper/sections/theory.tex` (notation block, every symbol defined once, Results 1/2/3 boxed; wired via `02_theory.tex`→`\input`); `make pdf` exits 0, 8 pp, 0 undefined refs / 0 overfull. Encoded → `analysis/lib/theory.py` + `test_theory.py` (**21/21 pass**: extruded N_eff=1 & γ₂=3(1-f)/f; Markov L≫λc→L/2λc; L≪λc→1; γ₂-vs-N_eff & Δκ₄-vs-N_eff log-log slope=−1). Committed + pushed. |

---

## Headline numbers (fill as they land)

| Quantity | Symbol | Value | CI / systematic | Source (E#, session) |
|---|---|---|---|---|
| Highland-validation residual | (σ_meas/σ_Highland − 1) | — | — | S3 (fill) |
| Width invariance across topologies | max\|σ_meas/σ_Highland − 1\| | — | — | E2 / S6 |
| Δκ₄ vs N_eff fitted exponent | (theory = −1) | — | — | E2 / S6 |
| Mixture-MLE f vs mass f (closure) | f_MLE − f_mass | — | — | E2 / S6 |
| Break location | (cell size, momentum) | — | — | E0 / S5 |
| Shape-channel track count | N_tracks | — | — | E3 / S7 |
| Print-realism Δκ₄ shift | δ(Δκ₄) | — | — | E4 / S8 |
| MSC-model systematic spread | Δκ₄ spread | — | — | E5 / S9 |

---

## Gate results

| Gate | Session | Status | Notes |
|---|---|---|---|
| GATE 0 | S0 | PASS | roadmap+scaffold+license present; `cd paper && make pdf` compiles a 2-page elsarticle PDF (needed user-tree install of `elsarticle`+`siunitx` at `~/Library/texmf`); committed + pushed to origin |
| GATE 1 | S1 | PASS | 33/33 refs verified (0 UNVERIFIED); Kiedrowski–Vu confirmed; `LIT_NOTES.md` has paraphrased cited-claim loci for the 4 load-bearing sources; gap confirmed + narrowed in writing (§4b, 6 threats neutralized); references.bib passes bibtex `\nocite{*}` test (33 bibitems, 0 Warning--, 0 errors) and the real `make pdf` still exits 0 |
| GATE 2 | S2 | PASS | every equation PASS in `THEORY_CHECK.md` (§A dims, §B1–B11, §C results) — **0 `\needswork` blockers, 0 invented steps**; `theory.tex` compiles inside `make pdf` (8 pp, 0 undefined refs, 0 overfull), all symbols defined once in the notation block; `theory.py` passes the limit-tests via `test_theory.py` (**21/21**): N_eff→1 reproduces bare-shape 3(1−f)/f, telegraph reproduces Var(t) + both limits (L≫λc→L/2λc, L≪λc→1), γ₂-vs-N_eff slope = −1. Deferred (non-blocking) cross-checks D1–D4 logged in `THEORY_CHECK.md §D`. |

---

## Kill-criteria watch (pre-registered; see ROADMAP_SOURCE §12)

- [ ] If single-scattering vs WentzelVI disagree on Δκ₄ by ≫10% → pivot to Geant4-benchmark
  framing (Branch C).
- [ ] If print-realism shifts Δκ₄ ~ topology differences → drop topology-discrimination
  claim; narrow to f-scaling with measured f_eff.
- [ ] **The one risk:** double null (prediction never breaks at feasible thinness AND is
  adequate everywhere) → fall back to design-rule headline (Branch B). E0 (S5) prices this
  out in week 2.
