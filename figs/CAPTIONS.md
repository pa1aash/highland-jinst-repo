# figs/CAPTIONS.md — S8 draft captions (SUPERSEDED)

SUPERSEDED (2026-07-11): the authoritative captions now live in the manuscript sections
(`paper/sections/*.tex`), and the per-figure change history in `docs/FIGURE_CHANGELOG.md`.
Kept for the S8 record only.

---

**Fig. 1 — Geometry (`fig_geometry.pdf`).**
The five two-phase (PLA/void) topologies studied — rectilinear strut, Schwarz-P, gyroid, and
diamond triply-periodic minimal surfaces, and stochastic Voronoi foam — shown as transverse
slices of the as-built $f=0.40$ voxel geometry at the 2.5 mm campaign cell, plus the
porous-target scattering concept: a proton ($\gtrsim$100 MeV) acquires a geometry-dependent
distribution of beam-direction material line-integrals $t$, producing a Gaussian scale-mixture
kink-angle distribution.

**Fig. 2 — Engine + transport-tool validation (`fig_validation.pdf`).**
(A) Highland width validation: the tail-robust core width relative to the Highland $\theta_0$ at
the headline 16 mm solid slab is $-3.07/-3.65/-3.31\%$ at 200/500/1000 MeV — a few-percent,
step-converged physical offset (not a step/cut artifact). (B) The transport-aware ray-tracer
reproduces full Geant4 $\Delta\kappa_4$ at the validation cells (rectilinear and gyroid,
2.5/1.0/0.5 mm, 200 MeV) along $y=x$ (Geant4 bootstrap 95% CIs shown); the 0.2 mm rectilinear
**foam-scale** in-band point is marked distinctly — its floor-free break ratio is 0.854 vs the
transport prediction 0.868 ($\sim$1.5%), with $\gamma_2^\mathrm{G4}=1.97\gg0$.

**Fig. 3 — The scattering width is geometry-blind (`fig_width_invariance.pdf`, Result 1).**
$\kappa_2^\mathrm{struct}/\kappa_2^\mathrm{solid@fL}$ (equivalently $f_\mathrm{width}/f$) is
$1.00$ to a maximum deviation of $7.9\%$ across all five topologies, four infills, and both
energies — the distribution *width* carries no geometry information beyond the mean traversed
mass. This is the channel exploited by material-budget MCS imaging (e.g. ATLAS ITk, CMS); placed
adjacent to Fig. 4 it makes the width-blind / kurtosis-sensitive contrast immediate.

**Fig. 4 — The kurtosis collapse (`fig_neff_collapse_2energy.pdf`, Result 2 / SC2).**
The geometry-induced collapse variable $C=\Delta\kappa_4/[3a_\mathrm{eff}^2 f(1-f)L^2]$ vs the
as-built $N_\mathrm{eff}=f(1-f)L^2/\mathrm{Var}(t)$ for the 200+500 MeV campaign. Points fall on
the **derived** (parameter-free) line $C=N_\mathrm{eff}^{-1}$; the seeded-campaign OLS fit gives
slope $-0.916\,[-0.953,-0.880]$ (WLS $-0.924$, in agreement), with the parameter-free $-1$
recovered in closure (mean $C\,N_\mathrm{eff}=1.01$; law closes to $k_\mathrm{eff}=1.00\pm0.01$
on the measured path variance). Bootstrap $\Delta\kappa_4$ CIs ($\sim$10–30%) are drawn; the
periodic lattices have cell-independent (topology-fixed) $N_\mathrm{eff}\sim$2–5 while the
stochastic Voronoi spans high $N_\mathrm{eff}$, its $f=0.50$ pair pulled to $C\,N_\mathrm{eff}=
1.22/1.26$ (straight-chord idealisation); diamond and the four window-clipped thin Voronoi
points are faint, excluded from the slope.

**Fig. 5 — Validity-boundary map (`fig_boundary_map.pdf`).**
The line-integral boundary $c_\mathrm{break}(p)$ (Geant4-confirmed at 100 MeV to $\le$1.3%;
rectilinear 559→62 µm, gyroid 376→44 µm over 100→1000 MeV) and the far finer
homogeneous-*shape* boundary $c_\mathrm{homog}(p)\sim\mu$m (transport-derived; $\gamma_2\to0$)
vs proton energy. The detector-foam + 3D-print pore band (~100–500 µm) lies entirely on the
**failing** side of the kurtosis boundary at all practical momenta; the homogeneous shape
recovers only for $\sim\mu$m cells / tens of MeV. The shaded $c_\mathrm{homog}$ band shows the E5
MSC limitation — the transport scale-mixture closure degrades ($k_\mathrm{eff}$ 0.8→0.4 toward
fine cells under an alternative MSC), so the precise µm scale is not cleanly MSC-bounded.

**Fig. 6 — Homogeneous-shape boundary, $\gamma_2$(cell) (`fig_homog_boundary.pdf`, fig:boundary).**
Geometry excess kurtosis $\gamma_2=\Delta\kappa_4/\kappa_2^2$ vs cell size at 200 MeV for
rectilinear and gyroid (transport), with full-Geant4 anchors at the printable 2.5 mm cell and the
0.2 mm foam-scale cell. $\gamma_2$ sits near its geometry maximum across the foam+print band and
only falls to zero at $\sim\mu$m (transport-derived). The qualitative broad failure is
**MSC-robust**: the Geant4 foam-scale $\gamma_2$ is 1.97 (WentzelVI) vs 0.90 (Urban) — both far
from the homogeneous $\gamma_2=0$.

**Fig. 7 — All-order floor subtraction (`fig_floor_correction.pdf`, methods).**
(Left) the scale-mixture closure $k_\mathrm{eff}$ before (2nd-order baseline) and after the
all-order $\langle\kappa_M(t_\mathrm{pla})\rangle$ subtraction: the stochastic Voronoi is restored
from $\overline{k_\mathrm{eff}}\!=\!2.05$ to $0.96$ while the periodic lattices barely move.
(Right) the correction $\Delta$ is keyed to the floor-bias/signal variable
$\mathrm{skew}(t_\mathrm{pla})/\mathrm{Var}(t_\mathrm{pla})$ ($\rho=0.80$), not to skewness alone
($\rho=0.17$) — it lands on the small-signal/skewed-foam configs and $\sim$0 on the clean ones, so
it is physically motivated, not over-fitting.

**Fig. 8 — Systematics budget (`fig_systematics.pdf`).**
(A) E3 affordability: the deconvolved-$\Delta\kappa_4$ fractional CI scales as $1/\sqrt{N}$ from
the measured campaign CI; printable configs reach 10% in $<$10 s of beam at the verified
proton-CT 1-MHz flux [Johnson et al. 2017], and the shape channel costs $\sim$10$^3$–10$^4\times$
the width channel's protons. (B) E4 print-realism: per-artifact $\Delta\kappa_4$ shift —
dimensional tolerance dominates ($\pm$~10–18%, Geant4-confirmed on rectilinear at $-4.5/+9.2\%$);
the $N_\mathrm{eff}$ collapse coordinate shifts $\le$10%. (C) E5 MSC systematic: the PERIODIC-only
collapse exponent is $-1.00$ at both energies under both physics lists (Voronoi demoted to
qualitative-only), and the foam-scale $\gamma_2$ is 1.97→0.90 under WentzelVI→Urban (both $\gg$0).

**Fig. 9 (optional) — graphical abstract.** Deferred; assemble in S11 from Figs 3+4 (width-blind /
kurtosis-sensitive) + Fig 5 (foam on the failing side) if a graphical abstract is wanted.
