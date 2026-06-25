#!/usr/bin/env python3
"""fig_geometry.py -- fig 1: the five lattice/foam topologies (transverse voxel slices of the
as-built f=0.40 campaign geometry) + the porous-target concept (a proton pencil acquires a
geometry-dependent line-integral of material -> a scale-mixture kink-angle distribution).
Reads the campaign voxel fields in data/geom_stats/voxel/.
"""
from __future__ import annotations
import os
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt

VOX = os.path.join(fs.ROOT, "data", "geom_stats", "voxel")
topos = ["rectilinear", "schwarzp", "gyroid", "diamond", "voronoi"]


def slice_of(topo):
    stem = os.path.join(VOX, f"{topo}_f40_c2.5_camp_vox")
    Nx, Ny, Nz, vox, cell = open(stem + ".raw.meta").read().split()
    Nx, Ny, Nz = int(Nx), int(Ny), int(Nz)
    chi = np.fromfile(stem + ".raw", dtype=np.uint8).reshape(Nx, Ny, Nz)
    return chi[:, :, Nz // 2], float(vox)


fig, axes = plt.subplots(2, 3, figsize=(10.5, 7.0))
for ax, topo in zip(axes.flat[:5], topos):
    sl, vox = slice_of(topo)
    ext = sl.shape[0] * vox
    ax.imshow(sl.T, origin="lower", cmap="Greys", extent=[0, ext, 0, ext], interpolation="nearest")
    ax.set_title(topo, fontsize=10, color=fs.COLORS[topo], fontweight="bold")
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel("2.5 mm cell, $f=0.40$", fontsize=7.5)
    for s in ax.spines.values():
        s.set_edgecolor(fs.COLORS[topo]); s.set_linewidth(1.5)

# concept panel
cax = axes.flat[5]
cax.set_xlim(0, 1); cax.set_ylim(0, 1); cax.axis("off")
cax.add_patch(plt.Rectangle((0.32, 0.2), 0.28, 0.6, fill=True, color="0.85", ec="k"))
for yy in np.linspace(0.26, 0.74, 6):
    cax.add_patch(plt.Rectangle((0.34, yy - 0.018), 0.24, 0.036, color="0.55"))
cax.annotate("", xy=(0.32, 0.5), xytext=(0.08, 0.5),
             arrowprops=dict(arrowstyle="-|>", color="#d62728", lw=2.2))
cax.text(0.08, 0.58, "proton\n($\\geq$100 MeV)", fontsize=8, color="#d62728")
for dth, a in [(0.10, 0.9), (0.0, 1.0), (-0.10, 0.9), (0.18, 0.5), (-0.18, 0.5)]:
    cax.annotate("", xy=(0.92, 0.5 + dth), xytext=(0.60, 0.5),
                 arrowprops=dict(arrowstyle="-|>", color="#1f77b4", lw=1.0, alpha=a))
cax.text(0.74, 0.10, "kink angle\n$\\theta$ (scale mixture\nover line-integral $t$)",
         fontsize=8, color="#1f77b4", ha="center")
cax.text(0.46, 0.84, "porous target", fontsize=8.5, ha="center", style="italic")

fig.suptitle("Five two-phase topologies (PLA/void) and the porous-target scattering concept",
             fontsize=10.5)
fig.tight_layout(rect=(0, 0, 1, 0.96))
fs.save(fig, "fig_geometry")
