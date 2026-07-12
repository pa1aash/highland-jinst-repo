# CT_REQUEST — micro-CT scan spec for the as-built (N1) study

N1 (as-built geometry from micro-CT) is a Phase-3 nice-to-have. A bounded open-data search
(2026-07-10) did not confirm a single directly-usable, openly-licensed micro-CT **raw voxel
volume** of a printed polymer lattice or reticulated carbon foam with a verified reuse
license and a field of view ≥ 4 unit cells. Per Ground Rule, the section is parked and this
file specifies the scan a human should commission (or the deeper hunt to run).

## What N1 needs (either a commissioned scan OR a confirmed open dataset)

- **Sample:** one printed lattice (gyroid or rectilinear, cell ≈ 2.5 mm, PLA) AND/OR one
  reticulated carbon foam coupon (pore ≈ 100–500 µm). The idealized-twin comparison needs a
  structure whose nominal (f, cell, topology) we can match.
- **Voxel size:** **10–20 µm** (≥ ~10 voxels across the smallest ligament/pore so the
  segmented indicator field resolves f and Var(t) to <1% — the same tolerance the synthetic
  voxelisation met).
- **Field of view:** **≥ 4 unit cells** in each transverse direction and ≥ L along the beam,
  so the chord autocovariance C(u) and N_eff are not truncation-biased.
- **Output:** reconstructed 3-D grayscale volume (TIFF stack or .raw + dimensions), plus the
  scan's voxel pitch. A reuse license (CC-BY or more permissive) with recorded DOI.

## What the pipeline does with it (already scaffolded)

1. Segment (Otsu or a documented fixed threshold; sensitivity check ±1 threshold step).
2. Compute f, S2, C(u), l_int, Var(t), N_eff from the real indicator field
   (`geom/raytrace.py` consumes a voxel field directly — same code path as `e2_analysis.py`
   `geom_asbuilt` for Voronoi).
3. Compare against the idealized twin (C(u), N_eff, γ2).
4. Run the transport tool + one Geant4 energy on the as-built voxel field
   (`mcs_sim /mcs/det/geom voxel`) → Figure F7 (as-built vs idealized).

## Candidate open-data leads (for a deeper hunt before commissioning)

- **TomoBank** (APS, tomobank.readthedocs.io; via Globus) — experimental + simulated CT;
  browse for foam / lattice volumes.
- **Materials Data Facility** (materialsdatafacility.org) — >500 datasets, x-ray-CT keyword;
  `foam_db` exists (elastomeric foam properties — likely not a raw lattice CT volume).
- **TPMS-scaffold micro-CT papers** (2022–2025, tissue-engineering; e.g. MDPI *Materials*
  15(20) 7084; several PMC entries) — some may deposit raw volumes in supplementary data;
  verify license + FOV per volume.
- **Zenodo** — search "gyroid lattice micro-CT" / "reticulated carbon foam tomography";
  one 3D-printed *optical*-tomography microphantom exists (record 7233563) but is not µCT.

Status: **parked**, CT_REQUEST filed (satisfies DoD "N1 done OR CT_REQUEST.md filed").
Revisit after M1–M5 if the as-built cross-check is wanted for F7.
