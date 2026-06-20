# CADMESH_CHECK.md — pre-S4 STL-loader dependency gate

**Verdict: PASS** (with one constraint that shapes the S4 generator — see below).

CADMesh **builds, links, and round-trips** an STL into a `G4TessellatedSolid`
against Geant4 11.3.2 in the `g4highland` env.

## What was verified

| Check | Result |
|---|---|
| CADMesh obtainable | v2.0.3 from github.com/christopherpoole/CADMesh (MIT); **vendored** as a single header `sim/external/cadmesh/CADMesh.hh` |
| Dependencies | **header-only; no ASSIMP, no tetgen** (both behind undefined macros `USE_CADMESH_ASSIMP_READER` / `USE_CADMESH_TETGEN`); STL via the built-in reader (`CADMESH_DEFAULT_READER = BuiltIn`) |
| Compile | ✅ `cadmesh_test.cc` compiles (clang 18, C++17) |
| Link | ✅ links against `${Geant4_LIBRARIES}` (11.3.2), no missing symbols |
| Load → `G4TessellatedSolid` | ✅ `TessellatedMesh::FromSTL(...)->GetTessellatedSolid()`; **12 facets** for the cube |
| Sane volume | ✅ `GetCubicVolume() = 1000 mm³`, exactly the analytic (10 mm)³ |
| 100 primaries, navigation | ✅ 200 MeV protons (±4 mm spread onto a ±5 mm cube) → BeamOn(100) completes, **0 navigation errors / exceptions / stuck / looping tracks**, exit 0 |

## Constraint for S4 (important)

CADMesh's built-in reader is **ASCII-STL only**. A **binary** STL aborts with:

> `G4Exception : LexerError … STL files start with 'solid'. Make sure you are
> using an ASCII STL file.`

Binary STL would require linking ASSIMP (an extra dependency we are deliberately
avoiding). **Action for S4:** the geometry generator must emit **ASCII** STL
(slicers/CAD default to binary — convert or export ASCII). The shared ASCII-STL
writer is `sim/tests/cadmesh/make_cube_stl.py` (reuse its `write_*` pattern).
Also keep outward-facing CCW facet normals and watertight meshes so
`SetSolidClosed(true)` (done inside CADMesh) yields valid navigation.

## Reproduce

```sh
conda activate g4highland
python sim/tests/cadmesh/make_cube_stl.py /tmp/cube_ascii.stl 10
cmake -S sim/tests/cadmesh -B /tmp/cmtest && cmake --build /tmp/cmtest
/tmp/cmtest/cadmesh_test /tmp/cube_ascii.stl     # -> facets=12, volume=1000 mm3, 100 primaries
```
