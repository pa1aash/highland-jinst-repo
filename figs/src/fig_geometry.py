#!/usr/bin/env python3
"""fig_geometry.py -- the five two-phase topologies as transverse slices of the
as-built f=0.40 voxel geometry (2.5 mm cell). Clean 2x3 grid: five micrographs
(a-e) plus a shared key cell (f) holding the 2.5 mm scale bar and the solid/void
legend. Reads the campaign voxel fields. Presentation only; data unchanged.
"""
from __future__ import annotations
import os
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Rectangle
from scipy import ndimage

VOX = os.path.join(fs.ROOT, "data", "geom_stats", "voxel")
topos = ["rectilinear", "schwarzp", "gyroid", "diamond", "voronoi"]
CMAP = ListedColormap([fs.VOID_C, fs.SOLID_C])   # 0 = void (light), 1 = solid (dark)
SPINE = "#9aa0a8"
CELL = 2.5


def despeck(sl, min_area=32):
    """Presentation-only: absorb sub-minimum-feature isolated blobs (rendering
    noise from cell walls grazing the slice plane) into the surrounding phase.
    Leaves genuine cells (hundreds of voxels) untouched; the reported f=0.40 and
    all physics come from the full 3-D field, not this display slice."""
    out = sl.copy()
    for phase in (0, 1):
        lab, n = ndimage.label(sl == phase)
        if n == 0:
            continue
        areas = ndimage.sum(np.ones_like(lab), lab, np.arange(1, n + 1))
        small = np.isin(lab, np.nonzero(areas < min_area)[0] + 1)
        out[small] = 1 - phase
    return out


def slice_of(t):
    stem = os.path.join(VOX, f"{t}_f40_c2.5_camp_vox")
    Nx, Ny, Nz, vox, _ = open(stem + ".raw.meta").read().split()
    Nx, Ny, Nz = int(Nx), int(Ny), int(Nz)
    chi = np.fromfile(stem + ".raw", dtype=np.uint8).reshape(Nx, Ny, Nz)
    sl = chi[:, :, Nz // 2]
    if t == "voronoi":
        sl = despeck(sl)
    return sl, float(vox)


fig, axes = plt.subplots(2, 3, figsize=(fs.FULL, fs.FULL * 0.735))

# --- the five micrographs, identical 7.5 mm (3-cell) field of view -----------
for i, (ax, t) in enumerate(zip(axes.flat[:5], topos)):
    sl, vox = slice_of(t)
    ax.imshow(sl.T, origin="lower", cmap=CMAP, interpolation="nearest",
              rasterized=True, vmin=0, vmax=1)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_aspect("equal")
    for s in ax.spines.values():
        s.set_edgecolor(SPINE); s.set_linewidth(0.8)
    ax.set_title(fs.TOPO_LABEL[t], fontsize=10, pad=4, color=fs.HERO)
    fs.panel(ax, "abcde"[i], dy=1.03)

# --- key cell (f): shared 2.5 mm scale bar + solid/void legend ---------------
# one cell (2.5 mm) spans exactly 1/3 of a micrograph's 7.5 mm field of view,
# so a bar of axis-fraction length 1/3 reads at the micrograph scale.
kx = axes.flat[5]
kx.set_xlim(0, 1); kx.set_ylim(0, 1); kx.axis("off")

# a single left margin shared by the scale bar and the legend swatches
lx = 1.0 / 3.0
bar_len = 1.0 / 3.0
kx.text(lx, 0.735, r"\SI{2.5}{mm}", fontsize=9.5,
        color=fs.HERO, ha="left", va="bottom")
kx.add_patch(Rectangle((lx, 0.66), bar_len, 0.030,
                       fc=fs.HERO, ec="none", zorder=5))
kx.text(lx, 0.615, "one unit cell", fontsize=8.5,
        color=fs.MUTE, ha="left", va="top")

# solid / void swatches, left-aligned to the scale bar
sw = 0.090
for yy, fc, lab in [(0.375, fs.SOLID_C, "solid (PLA)"),
                    (0.225, fs.VOID_C, "void")]:
    kx.add_patch(Rectangle((lx, yy), sw, sw, fc=fc, ec=SPINE, lw=0.8, zorder=5))
    kx.text(lx + sw + 0.055, yy + sw / 2.0, lab, fontsize=9.5,
            color="#2b2f36", ha="left", va="center")

fs.save(fig, "fig_geometry")
