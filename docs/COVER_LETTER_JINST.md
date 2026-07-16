# Cover letter — JINST (primary venue)

**To:** The Editors, *Journal of Instrumentation* (JINST)
**Re:** Submission of "Multiple Coulomb Scattering in Lattice and Foam Detector Structures
Beyond the Homogeneous-Slab Approximation"
**Corresponding author:** P. Gang (palaash.gang@indusschoolpune.com)

Dear Editors,

We submit the enclosed manuscript for consideration as a research article in JINST, under the
topic *Detector modelling and simulations*.

**What the paper reports.** Low-mass detector structures — 3D-printed lattices and reticulated
carbon foams — are routinely modelled, for multiple-Coulomb-scattering (MCS) purposes, as
homogeneous slabs of matched areal density. Using a validated Geant4 11.3.2 transport campaign,
we show this approximation is only *half* valid, and we make the split quantitative:

- **The width is protected.** In the thin-target small-angle regime the projected kink-angle
  distribution is a Gaussian scale mixture over the material line integral, so its width depends
  only on the mean traversed mass and is independent of topology — confirmed to 1.9% after
  correcting for the realised mean path. Width-based material-budget methods (e.g. radiation-length
  imaging with high-resolution telescopes) are therefore geometry-safe on structured modules.
- **The shape is not.** Porosity imprints an excess fourth cumulant, Δκ4 = 3a²Var(t), whose
  functional form Geant4 confirms to 1% and which follows a parameter-free N_eff⁻¹ scaling in the
  effective cell count set by the structure's chord autocovariance (periodic-family pooled
  exponent −0.93). A threshold-defined transport extrapolation places Gaussian-shape recovery at or
  below micron-scale cells, so practical printed and foam structures carry an excess kurtosis
  γ₂ ≈ 1–2.2 at all practical proton momenta. A homogeneous-model track fit keeps the width but, for
  a representative six-plane telescope, gains a 1.3–1.7× excess of large-angle kinks and up to 2.35×
  the track loss.

**Why JINST.** The result is a detector-modelling correction with direct consequences for how
structured low-mass modules are simulated and for how track-reconstruction and material-budget
tooling should treat them — squarely within JINST's detector modelling and simulations scope, and
adjacent to radiation-length-imaging measurements already published in this journal and in NIM A.

**On evidence and honesty.** Every quantitative claim in the manuscript is explicitly tiered as
(i) confirmed directly in Geant4, (ii) predicted by the transport tool validated against Geant4, or
(iii) shown as a consistency check only; Table 1 (tab:tiers) collects the claims and their evidence,
and a machine-checked claims ledger backs every number. All results are established in transport
**simulation**: we present this as a validated-simulation methods study, not an experimental
measurement. The fourth-cumulant channel is proposed and costed here — including the proton budget
for a target precision — but is explicitly *not yet measured in a beam*, and we state so in the
abstract, the discussion, and the conclusions. We do not claim priority for the underlying scaling;
the manuscript situates the work carefully alongside the binary-stochastic-media transport and
muon/positron scattering-tomography literatures rather than asserting a "first."

**Originality and concurrent submission.** This manuscript is original, has not been published
elsewhere, and is not under consideration at any other journal. A preprint will be posted to arXiv
concurrently. All authors have approved the submission.

**Data and reproducibility.** The simulation application, geometry generators, transport ray-tracer,
and analysis/deconvolution pipeline, together with the recorded random seeds, reproduce every
figure and table; a single-command smoke test (`run_smoke.sh`) verifies the self-contained analysis
products from a clean checkout. A code/data deposit with a citable DOI accompanies the published
version.

We suggest, as possible referees, researchers whose published work is closest to the manuscript
(drawn from our cited references; please confirm the absence of conflicts and current contact
details):

- **U. Stolzenberg** or **A. Frey / B. Schwenker** (U. Göttingen) — radiation-length imaging with
  high-resolution telescopes; closest to our width-channel result.
- **B. C. Kiedrowski** (U. Michigan) — charged-particle transport in binary stochastic (Markovian)
  media and chord/transit-length statistics; closest adjacent theory.
- **H. Jansen** or **P. Schütze** (DESY) — track-based multiple-scattering tomography.
- **S. F. Koch** or **B. Moser** — measurement of detector material via multiple scattering in the
  ATLAS ITk.

We would be glad to respond to any questions. Thank you for considering our work.

Sincerely,
P. Gang, on behalf of all authors
