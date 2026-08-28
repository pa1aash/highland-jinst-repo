# AB-MAX run provenance (diamond high-statistics + Voronoi reseed)

Produced by `pod_abmax.py`. These runs are **not** in `RUNLOG.csv`: their driver log
(`data/runs/CAMPAIGN_LOG.tsv`) was never committed and is not recoverable, so per-run
wall-clock time and exit status are lost. Everything below is either recorded in a
committed artifact or exactly recomputable from committed code, and is listed so the
published rows have a provenance record.

Common to every run: `n_events = 30,000,000`, `threads = 32`, physics list `option4`
(WentzelVI + single Coulomb), cell 2.5 mm, depth 10 mm, 3x3 tiling.
Geant4 seeds are `sim/campaign.py:seed_for(tag)`, recomputable from the tag alone
(verified against the committed campaign sidecars).

## Diamond, rebuilt at DIAMOND_RES = 80

| tag | G4 seed | n_events | voxel grid | Delta_kappa4 | N_eff |
|---|--:|--:|---|--:|--:|
| `camp_diamond_f20_E200` | 1131988056 | 30,000,000 | 240 240 320 @ 0.031250 mm | 5.0083e-11 | 12.466 |
| `camp_diamond_f30_E200` | 59444928 | 30,000,000 | 240 240 320 @ 0.031250 mm | 4.4597e-11 | 19.072 |
| `camp_diamond_f40_E200` | 988499712 | 30,000,000 | 240 240 320 @ 0.031250 mm | 1.6816e-11 | 45.032 |
| `camp_diamond_f50_E200` | 13302999 | 30,000,000 | 240 240 320 @ 0.031250 mm | -5.4759e-12 | inf |
| `camp_diamond_f20_E500` | 1616842012 | 30,000,000 | 240 240 320 @ 0.031250 mm | 2.1864e-12 | 12.466 |
| `camp_diamond_f30_E500` | 675805972 | 30,000,000 | 240 240 320 @ 0.031250 mm | 1.7411e-12 | 19.072 |
| `camp_diamond_f40_E500` | 1280707670 | 30,000,000 | 240 240 320 @ 0.031250 mm | 9.4095e-13 | 45.032 |
| `camp_diamond_f50_E500` | 989388977 | 30,000,000 | 240 240 320 @ 0.031250 mm | -2.4349e-13 | inf |

## Voronoi reseeds (4 extra seeds per fill, res 32)

Field RNG seed is `6006 + round(100*f) + 1000*k`, recorded in
`data/geom_stats/voronoi_reseed_seeds.txt`.

| tag | field seed | G4 seed | n_events | Delta_kappa4 | N_eff | C*N_eff |
|---|--:|--:|--:|--:|--:|--:|
| `camp_voronoi_f20_E200_s1` | 7026 | 1539065305 | 30,000,000 | 3.9516e-11 | 16.826 | 0.9229 |
| `camp_voronoi_f20_E200_s2` | 8026 | 975375648 | 30,000,000 | 3.0700e-11 | 15.825 | 0.6744 |
| `camp_voronoi_f20_E200_s3` | 9026 | 1811468540 | 30,000,000 | 2.4167e-11 | 16.645 | 0.5584 |
| `camp_voronoi_f20_E200_s4` | 10026 | 1083045749 | 30,000,000 | 5.7992e-11 | 13.049 | 1.0504 |
| `camp_voronoi_f30_E200_s1` | 7036 | 318559696 | 30,000,000 | 7.1180e-11 | 11.260 | 0.8476 |
| `camp_voronoi_f30_E200_s2` | 8036 | 1755187117 | 30,000,000 | 8.0213e-11 | 13.555 | 1.1499 |
| `camp_voronoi_f30_E200_s3` | 9036 | 362923396 | 30,000,000 | 1.4915e-10 | 10.728 | 1.6923 |
| `camp_voronoi_f30_E200_s4` | 10036 | 1161993639 | 30,000,000 | 4.7820e-11 | 11.028 | 0.5577 |
| `camp_voronoi_f40_E200_s1` | 7046 | 1117523760 | 30,000,000 | 1.2550e-10 | 9.151 | 1.0627 |
| `camp_voronoi_f40_E200_s2` | 8046 | 851495452 | 30,000,000 | 7.3870e-11 | 9.276 | 0.6341 |
| `camp_voronoi_f40_E200_s3` | 9046 | 1915530666 | 30,000,000 | 1.2004e-10 | 9.787 | 1.0872 |
| `camp_voronoi_f40_E200_s4` | 10046 | 1360160834 | 30,000,000 | 8.6421e-11 | 12.102 | 0.9678 |
| `camp_voronoi_f50_E200_s1` | 7056 | 1172903394 | 30,000,000 | 1.3379e-10 | 8.055 | 0.9573 |
| `camp_voronoi_f50_E200_s2` | 8056 | 682662959 | 30,000,000 | 8.0010e-11 | 10.093 | 0.7174 |
| `camp_voronoi_f50_E200_s3` | 9056 | 1386274307 | 30,000,000 | 5.6459e-11 | 10.875 | 0.5455 |
| `camp_voronoi_f50_E200_s4` | 10056 | 762102690 | 30,000,000 | 1.5986e-10 | 6.935 | 0.9849 |
| `camp_voronoi_f20_E500_s1` | 7026 | 1482357981 | 30,000,000 | 1.3521e-12 | 16.826 | 0.9021 |
| `camp_voronoi_f20_E500_s2` | 8026 | 62030871 | 30,000,000 | 1.1695e-12 | 15.825 | 0.7339 |
| `camp_voronoi_f20_E500_s3` | 9026 | 2131820950 | 30,000,000 | 8.7243e-13 | 16.645 | 0.5758 |
| `camp_voronoi_f20_E500_s4` | 10026 | 95309565 | 30,000,000 | 2.1046e-12 | 13.049 | 1.0889 |
| `camp_voronoi_f30_E500_s1` | 7036 | 864342793 | 30,000,000 | 2.7867e-12 | 11.260 | 0.9479 |
| `camp_voronoi_f30_E500_s2` | 8036 | 265023733 | 30,000,000 | 3.0862e-12 | 13.555 | 1.2638 |
| `camp_voronoi_f30_E500_s3` | 9036 | 291464050 | 30,000,000 | 5.4175e-12 | 10.728 | 1.7559 |
| `camp_voronoi_f30_E500_s4` | 10036 | 292525092 | 30,000,000 | 2.0289e-12 | 11.028 | 0.6759 |
| `camp_voronoi_f40_E500_s1` | 7046 | 955959297 | 30,000,000 | 4.2972e-12 | 9.151 | 1.0395 |
| `camp_voronoi_f40_E500_s2` | 8046 | 1953270196 | 30,000,000 | 2.6675e-12 | 9.276 | 0.6541 |
| `camp_voronoi_f40_E500_s3` | 9046 | 787431214 | 30,000,000 | 3.8977e-12 | 9.787 | 1.0084 |
| `camp_voronoi_f40_E500_s4` | 10046 | 949003401 | 30,000,000 | 3.2775e-12 | 12.102 | 1.0485 |
| `camp_voronoi_f50_E500_s1` | 7056 | 2025971321 | 30,000,000 | 5.0902e-12 | 8.055 | 1.0405 |
| `camp_voronoi_f50_E500_s2` | 8056 | 1192755706 | 30,000,000 | 3.1630e-12 | 10.093 | 0.8102 |
| `camp_voronoi_f50_E500_s3` | 9056 | 1288496924 | 30,000,000 | 1.8996e-12 | 10.875 | 0.5242 |
| `camp_voronoi_f50_E500_s4` | 10056 | 1980699000 | 30,000,000 | 5.6267e-12 | 6.935 | 0.9903 |

32 Voronoi reseed runs + 8 diamond runs = 40 AB-MAX runs.

**Not recoverable:** per-run wall-clock time, exit status, and the git commit each run
was launched from. The core-hour total for these runs therefore cannot be substantiated
and is not quoted in the manuscript; see the acknowledgments note in `paper/main.tex`.
