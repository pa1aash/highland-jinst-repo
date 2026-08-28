# Zenodo deposit metadata (DRAFT — prepared, NOT submitted)

Prepared in P3. The actual public deposit + DOI mint is authorized separately by the author.
When deposited, replace `[DOI --- fill in]` in `paper/sections/08_conclusions.tex:...` and in the
data-availability statement below with the minted DOI.

## Title
Multiple Coulomb Scattering in Lattice and Foam Detector Structures Beyond the
Homogeneous-Slab Approximation — simulation, analysis, and figure code + data products

## Upload type
Software (code + derived-data products; raw `.root` are regenerable, not deposited — the
`sim/`, `geom/`, `analysis/` code + recorded seeds reproduce them)

## Authors / ORCID / affiliation
| author | ORCID | affiliation |
|--|--|--|
| P. Gang (corresponding) | 0009-0006-7448-9488 | Indus International School, Pune, India |
| R. Mendiratta | 0009-0003-4426-2088 | Westview High School, San Diego, CA, USA |
| Palash Bharti | 0009-0000-8926-5520 | Jayshree Periwal International School, Jaipur, India |
| Dhruv Punjabi | 0009-0002-6678-6192 | Jayshree Periwal International School, Jaipur, India |

> All four authors now have complete ORCID + e-mail in `paper/main.tex` (applied 2026-07-16);
> the earlier missing-metadata flag is resolved. Dhruv Punjabi's e-mail is dpunjabi@jpischool.com.

## Version
`v1.0.0` — the P3-consolidated, submission-ready state (git tag to be created at deposit;
current HEAD is the P3 commit).

## License
- **Code:** MIT (`LICENSE`, verified real).
- **Data products:** CC BY 4.0 (`LICENSE-data`, verified real).

## Keywords
detector modelling and simulations; multiple Coulomb scattering; 3D-printed lattices; carbon
foam; Geant4; effective cell count; fourth cumulant

## Related identifiers
- arXiv preprint: `[arXiv:XXXX.XXXXX --- fill in after submission]`
- JINST article DOI: `[fill in on acceptance]`

## Draft data-availability statement (mirror of 08_conclusions.tex; DOI placeholder)
> The Geant4 application and physics-list configuration, the analytic and voxel geometry
> generators, the transport-aware ray-tracer, the cumulant-analysis and deconvolution pipeline,
> the AB-MAX high-statistics diamond/Voronoi drivers, and the recorded Voronoi and per-run seeds
> are available at [REPOSITORY URL / DOI --- fill in]. Every campaign configuration is
> reproducible from the recorded seeds; `run_smoke.sh` verifies the self-contained analysis
> products from a clean checkout.

## Deposit contents (what to upload)
sim/ geom/ analysis/ tools/ figs/src/ paper/ data/analysis/ data/geom_stats/*.md + *.json +
seed records, RUNLOG.csv, pod_abmax.py, environment.yml, run_smoke.sh, LICENSE, LICENSE-data,
README.md, docs/. EXCLUDE: raw `*.root` (regenerable), build artifacts, `overleaf_jinst/`.

`CAMPAIGN_LOG.tsv` was previously listed here but has never been committed to the repository
and is not present in the v1.0.0 deposit; it is gitignored at `data/runs/CAMPAIGN_LOG.tsv`.
Do not list it as deposit contents unless it is actually recovered and added.
