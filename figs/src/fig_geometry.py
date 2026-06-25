#!/usr/bin/env python3
"""fig_geometry.py -- the five topologies (transverse slices of the as-built f=0.40 voxel
geometry) + a minimal scattering schematic. Uniform thin neutral frames, one consistent corner
label per panel (no clashing colour borders); raster slices at >=600 dpi. Reads the campaign
voxel fields.
"""
from __future__ import annotations
import os
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt

VOX = os.path.join(fs.ROOT, "data", "geom_stats", "voxel")
topos = ["rectilinear", "schwarzp", "gyroid", "diamond", "voronoi"]


def slice_of(t):
    stem = os.path.join(VOX, f"{t}_f40_c2.5_camp_vox")
    Nx, Ny, Nz, vox, _ = open(stem + ".raw.meta").read().split()
    Nx, Ny, Nz = int(Nx), int(Ny), int(Nz)
    chi = np.fromfile(stem + ".raw", dtype=np.uint8).reshape(Nx, Ny, Nz)
    return chi[:, :, Nz // 2]


fig, axes = plt.subplots(2, 3, figsize=(fs.DOUBLE, fs.DOUBLE * 0.66))
for ax, t in zip(axes.flat[:5], topos):
    ax.imshow(slice_of(t).T, origin="lower", cmap="Greys", interpolation="nearest",
              rasterized=True, vmin=0, vmax=1)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_edgecolor("#888888"); s.set_linewidth(0.7)
    ax.text(0.045, 0.955, fs.TOPO_LABEL[t], transform=ax.transAxes, ha="left", va="top",
            fontsize=7, color="#1a1a1a",
            bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="#cccccc", lw=0.4, alpha=0.9))

# --- schematic panel ---
cx = axes.flat[5]
cx.set_xlim(0, 1); cx.set_ylim(0, 1); cx.axis("off")
cx.add_patch(plt.Rectangle((0.34, 0.24), 0.26, 0.52, fc="#ededed", ec="#888888", lw=0.7))
for yy in np.linspace(0.30, 0.70, 6):
    cx.add_patch(plt.Rectangle((0.36, yy - 0.013), 0.22, 0.026, fc="#9a9a9a", ec="none"))
cx.annotate("", xy=(0.34, 0.5), xytext=(0.10, 0.5),
            arrowprops=dict(arrowstyle="-|>", color=fs.COLORS["rectilinear"], lw=1.4))
cx.text(0.10, 0.575, "proton", fontsize=6.6, color=fs.COLORS["rectilinear"])
for dth, a in [(0.0, 1.0), (0.085, 0.8), (-0.085, 0.8), (0.16, 0.45), (-0.16, 0.45)]:
    cx.annotate("", xy=(0.92, 0.5 + dth), xytext=(0.60, 0.5),
                arrowprops=dict(arrowstyle="-|>", color=fs.COLORS["gyroid"], lw=0.8, alpha=a))
cx.text(0.745, 0.205, r"kink $\theta$ (scale" + "\n" + r"mixture over $t$)", fontsize=6.4,
        color=fs.COLORS["gyroid"], ha="center", va="top")
cx.text(0.47, 0.80, "porous target", fontsize=6.6, ha="center", style="italic")

fs.save(fig, "fig_geometry")
