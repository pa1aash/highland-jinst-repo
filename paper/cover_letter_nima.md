# Cover letter — Nuclear Instruments and Methods in Physics Research A (fallback venue)

[Date]

To the Editors, Nuclear Instruments and Methods in Physics Research Section A

Dear Editors,

Please consider the enclosed manuscript, "Multiple Coulomb scattering in lattice and foam
detector structures beyond the homogeneous-slab approximation," for publication in NIM A.

## What the paper does

Low-mass detector structures are increasingly additively manufactured lattices or reticulated
carbon foams. Transport models and material-budget measurements treat such porous components
as uniform slabs of their mean areal density. We determine when that homogenisation is valid
for multiple Coulomb scattering and what it costs when it is not, using Geant4 (v11.3.2,
WentzelVI plus single Coulomb scattering) together with a validated analytic transport tool,
across five topologies, four fill fractions, and proton kinetic energies from 100 to 1000 MeV.

## Main results

1. The scattering width is geometry-blind: the second cumulant of a structured target equals
   that of its equal-mean-material solid to a few percent across all cases. Width-based
   material-budget measurements and homogeneous-slab transport are safe for the width.
2. The porosity imprints an excess fourth cumulant that obeys a single parameter-free law,
   scaling as the inverse effective cell count, confirmed by full Geant4 across topologies and
   energies.
3. Two cell-size validity boundaries turn the law into a design rule; the detector-foam and
   print pore band lies on the failing side at all practical momenta.
4. A homogeneous-slab track fit through a printed lattice pays a measured cost in large-angle
   kink outliers, track loss, and impact-parameter tail.
5. The fourth cumulant is a charged-particle analogue of X-ray dark-field contrast, a
   sub-resolution microstructure channel that we cost honestly with a Bayesian feasibility
   study.

## Method transparency

We highlight this because it matters for the reproducibility standards NIM A readers expect.
The result rests entirely on a closed-form scale-mixture theory and validated Geant4 transport.
There is no machine-learned surrogate or black-box estimator anywhere in the analysis. Every
step, from the line-integral variance to the effective cell count to the collapse fit, is
written out and interpretable. Every quantitative claim is stated with its evidence level by evidence strength,
traces to a named artifact with its random seed and code commit, and the headline fit
procedures were frozen before the simulation campaigns ran. All figures regenerate from pinned
data. A reader can reproduce any number in the paper from the released scripts.

## Fit and novelty

The work is within NIM A's scope for detector instrumentation and simulation methods. We are
not aware of a prior geometry-induced fourth-cumulant criterion for the validity of
homogenised multiple scattering. The closest adjacent work uses angular kurtosis as an
image-quality metric to be minimised via momentum correction (arXiv:2509.12800); here the same
cumulant mechanics run in the opposite direction, with the geometry imprinting the signal. We
address this distinction in the text.

The manuscript is original, is not under consideration elsewhere, and declares no competing
interests. This submission is a physics and instrumentation-methods study based on validated
simulation; it makes no experimental-data claim.

Thank you for your consideration.

Sincerely,

Palaash Gang, on behalf of the authors
[Institution]
[Corresponding-author email]
