# CAMPAIGN_QC.md (S6 -- 200 MeV stage)

Per-config QC. **thin** = n_events < nevt-min OR deconvolved Delta_kappa4 bootstrap CI / |Delta_kappa4| >= 30% (unresolved). Flagged configs are NOT used in the collapse fit.

| tag | N | n_events | sigma_core[mrad] | gamma2 | dk4_geom | dk4 CI frac | stuck | thin? |
|--|--:|--:|--:|--:|--:|--:|--:|:--:|
| camp_rectilinear_f20_E200 | 5985572 | 3000000 | 1.52 | 17.744 | 3.105e-10 | 0.12 | 0 |  |
| camp_rectilinear_f30_E200 | 5978160 | 3000000 | 2.30 | 11.178 | 4.592e-10 | 0.11 | 0 |  |
| camp_rectilinear_f40_E200 | 5970912 | 3000000 | 2.92 | 7.964 | 5.117e-10 | 0.10 | 0 |  |
| camp_rectilinear_f50_E200 | 5963194 | 3000000 | 3.52 | 5.973 | 5.640e-10 | 0.10 | 0 |  |
| camp_gyroid_f20_E200 | 11970474 | 6000000 | 1.99 | 14.393 | 1.310e-10 | 0.19 | 0 |  |
| camp_gyroid_f30_E200 | 11955622 | 6000000 | 2.66 | 9.536 | 2.247e-10 | 0.14 | 0 |  |
| camp_gyroid_f40_E200 | 11942106 | 6000000 | 3.20 | 7.108 | 3.010e-10 | 0.12 | 0 |  |
| camp_gyroid_f50_E200 | 11926446 | 6000000 | 3.73 | 5.393 | 3.253e-10 | 0.12 | 0 |  |
| camp_schwarzp_f20_E200 | 5985680 | 3000000 | 1.26 | 16.863 | 3.010e-10 | 0.12 | 0 |  |
| camp_schwarzp_f30_E200 | 5978146 | 3000000 | 2.25 | 11.056 | 4.475e-10 | 0.10 | 0 |  |
| camp_schwarzp_f40_E200 | 5970954 | 3000000 | 2.96 | 7.815 | 5.310e-10 | 0.10 | 0 |  |
| camp_schwarzp_f50_E200 | 5963614 | 3000000 | 3.54 | 5.878 | 5.557e-10 | 0.11 | 0 |  |
| camp_diamond_f20_E200 | 1995128 | 1000000 | 2.19 | 13.884 | 8.739e-11 | 0.77 | 0 | YES |
| camp_diamond_f30_E200 | 1992620 | 1000000 | 2.89 | 8.704 | 5.225e-11 | 1.42 | 0 | YES |
| camp_diamond_f40_E200 | 1990314 | 1000000 | 3.45 | 6.398 | 9.938e-11 | 0.95 | 0 | YES |
| camp_diamond_f50_E200 | 1987986 | 1000000 | 3.95 | 4.729 | 1.237e-11 | 7.34 | 0 | YES |
| camp_voronoi_f20_E200 | 59843218 | 30000000 | 2.37 | 12.243 | 3.649e-11 | 0.33 | 0 | YES |
| camp_voronoi_f30_E200 | 59761512 | 30000000 | 3.03 | 7.895 | 6.047e-11 | 0.24 | 0 |  |
| camp_voronoi_f40_E200 | 59699236 | 30000000 | 3.42 | 6.246 | 1.262e-10 | 0.12 | 0 |  |
| camp_voronoi_f50_E200 | 59634774 | 30000000 | 3.83 | 5.026 | 1.314e-10 | 0.12 | 0 |  |

**5/20 configs flagged thin/unstable.**
