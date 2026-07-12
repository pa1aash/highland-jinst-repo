# User input needed before submission

The manuscript is content-complete in the official JINST format (jinstpub + JHEP.bst) and
builds clean. The items below are the only things I cannot fill autonomously.

## Required for submission

1. **Author list and affiliation** (`paper/main.tex`, author block; mirrored in
   `paper/main_nima.tex`). Currently `P. Gang` with `TBD institution / address / country`.
   Fill in the real institution and the full author list; confirm the corresponding e-mail
   (placeholder: palaashgang@gmail.com).

2. **Acknowledgements / funding text** (`paper/main.tex`, commented `\acknowledgments`
   block). Uncomment and add the text (funding agencies, computing resources, colleagues),
   or confirm the paper ships without one.

## Decisions to confirm (defaults already applied)

3. **Title.** Set per your "no colon" directive to:
   > Multiple Coulomb scattering in lattice and foam detector structures beyond the
   > homogeneous-slab approximation
   Confirm or adjust the wording.

4. **Keywords** (`paper/main.tex`). Selected from the official JINST keyword list:
   - Detector modelling and simulations I (interaction of radiation with matter, interaction
     of photons with matter, interaction of hadrons with matter, etc)
   - Particle tracking detectors
   - Detector design and construction technologies and materials
   Confirm, or swap against the official list (docs: jinst.sissa.it keywords page).

5. **Figure-data provenance (P7) — executed, for your awareness.** The 200+500 MeV headline
   campaign is being re-run fresh with deterministic seeds (measured cost ~35–65 core-h,
   well under the 200 CPU-h checkpoint, so no sign-off gate fired). Every figure input then
   regenerates from tracked artifacts; any number that lands outside its committed CI stops
   the pipeline and is flagged in DEVIATIONS.md. Nothing to decide unless a discrepancy is
   flagged.

6. **Code availability statement (optional, gated on your approval).** A commented draft
   sits in `paper/main.tex`:
   > "The simulation, analysis, and figure code supporting this study is available at
   > <repository URL>."
   Approve (and give the URL) or leave out.

## Optional (the paper reads fine without these)

7. **Novelty / primacy sentence** (`paper/sections/01_introduction.tex`, gated block).
   Still gated on your confirmation that Vu & Kiedrowski 2021 (Trans. ANS 125, 427) has been
   read and does not reach the fourth-moment / N_eff scaling. If you confirm, a safe
   sentence is:
   > "To our knowledge this is the first closed-form criterion for the validity of
   > homogenised multiple scattering based on the geometry-induced fourth cumulant."

8. **One-line contribution statement** (`01_introduction.tex`, end of Related work) in your
   own words, if you want one beyond the numbered contribution list.

9. **Printer-specific metrology** (`03_targets_metrology.tex`): the print-artifact
   magnitudes use literature-typical ranges; supply measured wall tolerance / microporosity
   only if you want them tied to a specific printer.

10. **Target facility / beam line** (`channel.tex`, statistical-cost subsection): the
    affordability argument is generic proton-CT-class; name a facility only if you want a
    concrete proposal.

11. **Outlook sentence** (`08_conclusions.tex`): add your own future-work direction if you
    have a specific one.

12. **Cover-letter placeholders** (`paper/cover_letter_jinst.md`, `cover_letter_nima.md`):
    [Date], [Institution], [Corresponding-author email].

## Added in refinement round (2026-07-11)
- DECISION NEEDED (referee-vs-constraint conflict): the blind referee asks for the
  proton-therapy porous-lung literature ("modulation power", WET-variance growth) as the
  longitudinal sibling of Var(t). Your standing constraint is zero medical-physics terms,
  so it was NOT added. Options: (a) keep scoped out (current state; defensible as a
  deliberate scope decision), or (b) approve a single carefully-worded citation.
- CONFIRM: new figure fig_pt (p(t) distributions) and the pending merge of the
  posterior figure into the affordability figure (post-campaign).
- Unchanged and still required before submission: affiliation(s) for BOTH authors (P. Gang, R. Mendiratta -- added 2026-07-11) + R. Mendiratta e-mail if it should appear,
  acknowledgements text; optional: code-availability statement, primacy sentence gate
  (vu2021angular full text), outlook sentence, contribution sentence.
