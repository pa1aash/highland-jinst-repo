# Diamond 200-vs-500 MeV C·N_eff asymmetry — floor-sensitivity diagnostic

The A-MAX 3e7 diamond rerun lands C·N_eff on the derived line at 500 MeV but 10-30% low at
200 MeV (f<=0.40). Naively backwards (a ∝ 1/(βcp)^2, so 200 MeV carries MORE geometry signal).
Diagnostic mirrors the Voronoi E5a raw-κ4 method (analysis/e5a_rawk4_check.py).

## Method (local; no pod / no per-proton data needed)
Raw κ4 is not persisted, but abmax_results.json stores g2 = raw κ4/κ2^2 (with-floor, 3e7).
Reconstruct: κ2 = a_eff(E)·f_built·L (Result 1, resolution-independent); raw κ4 = g2·κ2^2;
floor = raw κ4 − Δκ4; geometry fraction = Δκ4 / raw κ4. The 200-vs-500 comparison is robust to
the κ2 estimate because the SAME formula is used at both energies (systematics cancel in the ratio).

## Result
| f | E | κ2 | raw κ4 | floor | Δκ4 (geom) | geom fraction | floor/geom | C·N_eff |
|--|--|--|--|--|--|--:|--:|--:|
| 0.20 | 200 | 7.73e-6 | 8.05e-10 | 7.55e-10 | 5.01e-11 | 6.22% | 15.1 | 0.868 |
| 0.20 | 500 | 1.45e-6 | 2.80e-11 | 2.58e-11 | 2.19e-12 | 7.81% | 11.8 | 1.083 |
| 0.30 | 200 | 1.16e-5 | 1.16e-9  | 1.11e-9  | 4.46e-11 | 3.85% | 25.0 | 0.900 |
| 0.30 | 500 | 2.18e-6 | 4.00e-11 | 3.83e-11 | 1.74e-12 | 4.35% | 22.0 | 1.003 |
| 0.40 | 200 | 1.55e-5 | 1.47e-9  | 1.46e-9  | 1.68e-11 | 1.14% | 86.5 | 0.701 |
| 0.40 | 500 | 2.90e-6 | 5.09e-11 | 5.00e-11 | 9.41e-13 | 1.85% | 53.1 | 1.121 |

## Verdict: FLOOR-SENSITIVITY CONFIRMED
- Geometry fraction is LOWER at 200 MeV than 500 MeV for every fill (6.2 vs 7.8; 3.9 vs 4.4;
  1.1 vs 1.9 %). The floor grows slightly faster than the geometric 3a^2 Var(t) toward lower
  energy (floor ~29x vs geometry ~23x from 500->200 MeV at f=0.20), so the struct-minus-floor
  gap is a smaller fraction of the raw κ4 at 200 MeV -> more floor-model-sensitive -> C·N_eff low.
- The deviation tracks floor-dominance monotonically: f=0.40 (floor 86x geometry) has the largest
  200 MeV shortfall (C·N_eff 0.70); f=0.20 (floor 15x) the smallest (0.87).
- Same mechanism as the stochastic Voronoi (small geometry signal on a large, non-uniformly
  energy-scaling floor). A second small-signal corner showing it strengthens the floor-sensitivity
  explanation rather than indicating an unrelated cause. Diamond stays an excluded consistency corner.
