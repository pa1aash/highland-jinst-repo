# Cover letter — Journal of Instrumentation (JINST)

<!-- OUTSTANDING (S2): the title is quoted below in sentence case, but paper/main.tex sets it
     in Title Case as a recorded deliberate directive (main.tex:62). The JINST author manual
     sec. 2.1 asks for sentence case ("Only the first letter, acronyms and a persons' name are
     capitalized"). The two therefore disagree today. Decide once and make both sides match. -->
<!-- [Date] is the submission date and is left for the author to fill. -->

[Date]

To the Editors, Journal of Instrumentation

Dear Editors,

Please consider the enclosed manuscript, "Multiple Coulomb scattering in lattice and foam
detector structures beyond the homogeneous-slab approximation," for publication in JINST as
a research article. The manuscript is prepared with the official JINST class (jinstpub) and
keywords from the JINST list.

## What the paper does

Low-mass detector structures are increasingly made as 3D-printed lattices or reticulated
carbon foams: supports, cooling structures, and in some designs the active volume itself.
Transport codes and material-budget measurements almost always treat such a porous component
as a uniform slab of its mean areal density. We ask, in a controlled way, when that
homogenisation is valid for multiple Coulomb scattering, and what it costs when it is not.
The study is built from scratch on Geant4 (v11.3.2, WentzelVI plus single Coulomb
scattering) with a validated analytic transport tool, across five lattice and foam
topologies, four fill fractions, and proton kinetic energies from 100 to 1000 MeV.

## Main results

1. **The width is protected.** The scattering width is geometry-blind: after correcting
   for each target's realised mean path, all 52 configurations close within 1.9%.
   Width-based material-budget measurements and homogeneous-slab transport models are
   therefore safe for the width.

2. **The shape follows a universal microstructure law.** The porosity imprints an excess
   fourth cumulant that follows a single parameter-free law, scaling as the inverse of an
   effective cell count computable from the structure's chord statistics. Full Geant4
   confirms the measured-path law to the percent level in the pooled mean across topologies
   at 200 and 500 MeV (the pooled closure runs 3.1% low at 1000 MeV), and the
   $N_\mathrm{eff}^{-1}$ collapse itself holds across all three energies. The free
   straight-chord collapse exponent is $-0.916$; fixing the derived
   exponent at minus one gives unit closure, while the residual slope shift is carried by
   the stochastic high-fill targets.

3. **Two cell-size validity boundaries** turn the law into a design rule. Geant4 anchors
   the shape failure at printable and foam-scale cells; a threshold-defined transport
   extrapolation places recovery at or below the micron scale.

4. **A simulated reconstruction consequence.** A homogeneous-slab track fit through a
   printed lattice sees a real excess of large-angle kink outliers, a higher track-loss
   rate at standard quality cuts, and a broader impact-parameter tail, quantified in the
   Geant4 study.

5. **A costed contrast channel.** The fourth cumulant is a charged-particle analogue of
   X-ray dark-field contrast: it reads sub-resolution microstructure the width cannot see,
   at a stated and substantial statistical price that we quantify.

## Fit to JINST and novelty

The work is squarely within JINST's instrumentation scope: it concerns the material budget
and tracking behaviour of additively manufactured and foam detector structures, and it gives
designers a closed-form criterion for when the homogeneous approximation is safe. We
position the contribution against the closest adjacent work, which proposes angular kurtosis
as an indicator of reconstruction quality and observes it fall under a per-muon momentum
rescaling (arXiv:2509.12800); in our
setting the same cumulant mechanics run in the opposite direction, with the geometry
imprinting the signal rather than the beam degrading it. The manuscript discusses this
distinction explicitly.

## Rigour and reproducibility

The study uses no machine learning at any stage. Every load-bearing quantitative claim is
stated with its evidence level (full Geant4 confirmation, validated-transport prediction, or consistency
check; the manuscript collects them in one table), every number traces to a named artifact
with its random seed and code commit, and the fit procedures for the headline results were
frozen before the corresponding simulation campaigns were run. All figures regenerate from
tracked data, and the headline campaign was re-run fresh with deterministic seeds for this
submission.

The manuscript is original, is not under consideration elsewhere, and has no competing
interests to declare.

Thank you for your consideration.

Sincerely,

Palaash Gang, corresponding author, on behalf of the authors
Indus International School, Pune, India
palaash.gang@indusschoolpune.com
