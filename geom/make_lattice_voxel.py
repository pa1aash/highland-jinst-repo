"""make_lattice_voxel.py -- S5.5: voxelise an analytic lattice (rect/gyroid) into
the .raw/.meta format VoxelParam reads. Motivated by the S5.5 finding that abutted
void-padded unit-cell STL tiling is proton-navigation-fragile (~17% stuck tracks),
whereas the voxel grid (no coincident inter-cell surfaces) gives 0 stuck. The
proton campaign should therefore run on voxelised lattices.

Block = ncell^3 unit cells at `cell`, on an (ncell*res)^3 voxel grid.
Run inside g4highland:  python geom/make_lattice_voxel.py <topology> <cell_mm> [ncell] [res]
"""
from __future__ import annotations
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import topologies as topo  # noqa: E402

OUT = os.path.join(os.path.dirname(HERE), "data", "geom_stats", "voxel")
F = 0.40


def make(name, cell, ncell=4, res=64):
    os.makedirs(OUT, exist_ok=True)
    S = ncell * cell
    N = ncell * res
    voxel = S / N
    p, _ = topo.tune_analytic(name, cell, F, n=80, tol=8e-4)
    g = (np.arange(N) + 0.5) * voxel
    X, Y, Z = np.meshgrid(g, g, g, indexing="ij")
    chi = topo.chi_analytic(name, X, Y, Z, cell, p).astype(np.uint8)  # [ix,iy,iz]
    raw = np.ascontiguousarray(chi)                                   # C-order
    stem = os.path.join(OUT, f"{name}_f40_c{cell:g}_vox")
    raw.tofile(stem + ".raw")
    with open(stem + ".raw.meta", "w") as fh:
        fh.write(f"{N} {voxel:.6f} {cell:.6f}\n")
    print(f"{name} c{cell}: block={S}mm N={N} voxel={voxel:.4f}mm f_vox={chi.mean():.4f} "
          f"-> {os.path.relpath(stem,os.path.dirname(HERE))}.raw")
    return stem


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "rectilinear"
    cell = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
    ncell = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    res = int(sys.argv[4]) if len(sys.argv) > 4 else 64
    make(name, cell, ncell, res)
