# Cover letter — Journal of Instrumentation (JINST)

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

1. **The width is protected.** The scattering width is geometry-blind: the second cumulant
   of a structured target equals that of its equal-mean-material solid to within a few
   percent across every topology, fill, and energy tested. Width-based material-budget
   measurements and homogeneous-slab transport models are therefore safe for the width.

2. **The shape follows a universal microstructure law.** The porosity imprints an excess
   fourth cumulant that follows a single parameter-free law, scaling as the inverse of an
   effective cell count computable from the structure's chord statistics. Full Geant4
   confirms the law across topologies and three energies, with a fitted exponent consistent
   with the derived value of minus one, robust to the multiple-scattering model and to
   orientation.

3. **Two cell-size validity boundaries** turn the law into a design rule; the detector-foam
   and 3D-print pore band sits orders of magnitude above the recovery boundary at every
   practical energy, so the shape failure covers it.

4. **A measured reconstruction cost.** A homogeneous-slab track fit through a printed
   lattice sees a real excess of large-angle kink outliers, a higher track-loss rate at
   standard quality cuts, and a broader impact-parameter tail, quantified at the measured
   magnitude.

5. **A costed contrast channel.** The fourth cumulant is a charged-particle analogue of
   X-ray dark-field contrast: it reads sub-resolution microstructure the width cannot see,
   at a stated and substantial statistical price that we quantify.

## Fit to JINST and novelty

The work is squarely within JINST's instrumentation scope: it concerns the material budget
and tracking behaviour of additively manufactured and foam detector structures, and it gives
designers a closed-form criterion for when the homogeneous approximation is safe. To our
knowledge there is no prior geometry-induced fourth-cumulant criterion for the validity of
homogenised multiple scattering. The closest adjacent work uses angular kurtosis as an
image-quality metric to be minimised through momentum correction (arXiv:2509.12800); in our
setting the same cumulant mechanics run in the opposite direction, with the geometry
imprinting the signal rather than the beam degrading it. The manuscript discusses this
distinction explicitly.

## Rigour and reproducibility

The study uses no machine learning at any stage. Every quantitative claim is stated with its
evidence level (full Geant4 confirmation, validated-transport prediction, or consistency
check; the manuscript collects them in one table), every number traces to a named artifact
with its random seed and code commit, and the fit procedures for the headline results were
frozen before the corresponding simulation campaigns were run. All figures regenerate from
tracked data, and the headline campaign was re-run fresh with deterministic seeds for this
submission.

The manuscript is original, is not under consideration elsewhere, and has no competing
interests to declare. We suggest reviewers with expertise in silicon tracking detectors,
Geant4 material modelling, and multiple-scattering tomography.

Thank you for your consideration.

Sincerely,

Palaash Gang, on behalf of the authors
[Institution]
[Corresponding-author email]
