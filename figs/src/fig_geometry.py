#!/usr/bin/env python3
"""Render the five campaign geometries as matched isometric voxel cutaways.

Each panel is a central 2.5 mm cube cropped directly from the *actual* f=0.40
campaign voxel block.  No despeckling, smoothing, morphology, or replacement
geometry is applied.  Marching cubes is used only to draw the binary solid/void
interface; the crop is padded by one void sample so solid cut faces close exactly
at the displayed bounding cube.  Surfaces, labels, and the cube are vector and
fully opaque in the PDF (no image soft masks).
"""
from __future__ import annotations

import os
import shutil
import subprocess
from itertools import product

import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from skimage.measure import marching_cubes

# mplot3d emits one path per triangle.  The direct PDF backend keeps those paths
# vector without routing a several-hundred-thousand-line intermediate PGF file
# through TeX's memory-limited macro parser.  Text still uses the same newtx TeX
# stack as the manuscript.
plt.switch_backend("pdf")
plt.rcParams.update({
    "text.usetex": True,
    "text.latex.preamble": (
        r"\usepackage[T1]{fontenc}"
        r"\usepackage{newtxtext,newtxmath}"
        r"\usepackage{siunitx}"
    ),
    "pdf.fonttype": 42,
})


VOX = os.path.join(fs.ROOT, "data", "geom_stats", "voxel")
TOPOS = ["rectilinear", "schwarzp", "gyroid", "diamond", "voronoi"]
CELL = 2.5

SOLID = np.asarray(to_rgb("#627284"))
BOUND = "#8d98a4"
BEAM = "#b23a48"


def load_cell_cube(name: str) -> tuple[np.ndarray, float]:
    """Return an aligned central nominal-cell crop from the campaign raw field."""
    stem = os.path.join(VOX, f"{name}_f40_c2.5_camp_vox")
    meta = stem + ".raw.meta"
    raw = stem + ".raw"
    if not os.path.exists(raw):
        raise FileNotFoundError(
            f"missing {raw}; regenerate it with "
            f"`python geom/make_campaign_voxels.py {name} 0.40`"
        )

    Nx, Ny, Nz, voxel, _ = open(meta).read().split()
    Nx, Ny, Nz = int(Nx), int(Ny), int(Nz)
    voxel = float(voxel)
    n = int(round(CELL / voxel))
    if not np.isclose(n * voxel, CELL, atol=2e-5):
        raise ValueError(f"{name}: cell/voxel is not integral ({CELL}/{voxel})")

    chi = np.fromfile(raw, dtype=np.uint8).reshape(Nx, Ny, Nz)
    nc = (Nx // n, Ny // n, Nz // n)
    # Pick the lower of the two central z cells for the 4-cell-deep campaign
    # block, and the unique central transverse cell of its 3x3 tiling.
    starts = tuple(((k - 1) // 2) * n for k in nc)
    x0, y0, z0 = starts
    cube = chi[x0:x0 + n, y0:y0 + n, z0:z0 + n]
    if cube.shape != (n, n, n):
        raise ValueError(f"{name}: incomplete central crop {cube.shape}, expected {(n,)*3}")
    return np.ascontiguousarray(cube), voxel


def surface_from_cube(cube: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Closed, opaque interface mesh for a binary cube, without filtering it."""
    n = cube.shape[0]
    # Padding closes material cut by the crop at the bounding cube.  With the
    # coordinate shift below, the binary transition lies exactly on 0 and 1.
    field = np.pad(cube.astype(np.float32), 1, mode="constant", constant_values=0)
    verts, faces, _, _ = marching_cubes(
        field, level=0.5, spacing=(1.0, 1.0, 1.0),
        # A two-voxel marching stride changes no source voxel and retains all
        # topological components, while keeping the vector PDF tractable for
        # pdfTeX/PGF.  At 16--24 samples per cell it remains finer than print.
        step_size=2, allow_degenerate=False,
    )
    verts = (verts - 0.5) / n

    triangles = verts[faces]
    normals = np.cross(triangles[:, 1] - triangles[:, 0],
                       triangles[:, 2] - triangles[:, 0])
    norm = np.linalg.norm(normals, axis=1)
    normals /= np.maximum(norm[:, None], 1e-12)
    light = np.asarray([-0.45, -0.65, 1.0])
    light /= np.linalg.norm(light)
    lit = np.clip(normals @ light, 0.0, 1.0)
    # A few broad tone levels give the form depth while avoiding thousands of
    # imperceptibly different PDF colours.  Triangle borders are painted in the
    # same tone below, covering viewer-dependent anti-alias hairlines.
    lit = np.round(lit * 4.0) / 4.0
    shade = 0.70 + 0.30 * lit
    colors = np.clip(SOLID[None, :] * shade[:, None], 0.0, 1.0)
    rgba = np.column_stack([colors, np.ones(colors.shape[0])])
    return verts, faces, rgba


def draw_cube_edges(ax, color=BOUND, lw=0.62):
    """Draw all 12 edges of the common 2.5 mm bounding cube."""
    for axis in range(3):
        others = [i for i in range(3) if i != axis]
        for fixed in product((0.0, 1.0), repeat=2):
            p0 = [0.0, 0.0, 0.0]
            p1 = [0.0, 0.0, 0.0]
            p0[axis], p1[axis] = 0.0, 1.0
            p0[others[0]] = p1[others[0]] = fixed[0]
            p0[others[1]] = p1[others[1]] = fixed[1]
            ax.plot([p0[0], p1[0]], [p0[1], p1[1]], [p0[2], p1[2]],
                    color=color, lw=lw, solid_capstyle="round", zorder=9)


def style_3d(ax):
    ax.set_proj_type("ortho")
    ax.view_init(elev=24, azim=-56)
    ax.set_xlim(-0.10, 1.10)
    ax.set_ylim(-0.10, 1.10)
    ax.set_zlim(-0.10, 1.10)
    ax.set_box_aspect((1, 1, 1), zoom=1.18)
    ax.set_axis_off()


fig = plt.figure(figsize=(fs.FULL, fs.FULL * 0.70), layout="none")
grid = fig.add_gridspec(2, 3)
axes = [fig.add_subplot(grid[i // 3, i % 3], projection="3d") for i in range(5)]

for i, (ax, name) in enumerate(zip(axes[:5], TOPOS)):
    cube, _ = load_cell_cube(name)
    verts, faces, colors = surface_from_cube(cube)
    mesh = Poly3DCollection(
        verts[faces], facecolors=colors, edgecolors=colors,
        linewidths=0.10, alpha=1.0, zsort="average",
    )
    mesh.set_rasterized(False)
    ax.add_collection3d(mesh)
    draw_cube_edges(ax)
    style_3d(ax)
    ax.text2D(0.50, 0.985, fs.TOPO_LABEL[name], transform=ax.transAxes,
              ha="center", va="top", fontsize=10.0, color=fs.HERO)
    ax.text2D(0.015, 0.985, rf"\textbf{{({chr(97 + i)})}}",
              transform=ax.transAxes, ha="left", va="top",
              fontsize=10.5, color=fs.HERO)

# Shared scale, phase key, and beam direction.  This small 2-D projection uses
# the same visible z orientation as the five orthographic panels, without adding
# a sixth mplot3d projection group to the publication PDF.
kx = fig.add_subplot(grid[1, 2])
kx.set_xlim(0, 1); kx.set_ylim(0, 1); kx.axis("off")
kx.text(0.50, 0.96, "shared scale and view", ha="center", va="top",
        fontsize=9.5, color=fs.HERO)
lower = np.asarray([[0.22, 0.34], [0.55, 0.23], [0.80, 0.36], [0.47, 0.47]])
upper = lower + np.asarray([0.0, 0.34])
for ring in (lower, upper):
    closed = np.vstack([ring, ring[0]])
    kx.plot(closed[:, 0], closed[:, 1], color="#a2aab3", lw=1.0)
for p, q in zip(lower, upper):
    kx.plot([p[0], q[0]], [p[1], q[1]], color="#a2aab3", lw=1.0)
kx.annotate("", xy=(0.52, 0.68), xytext=(0.52, 0.30),
            arrowprops=dict(arrowstyle="-|>", mutation_scale=13,
                            color=BEAM, lw=1.35))
kx.text(0.56, 0.57, r"beam $+z$", fontsize=9.2, color=BEAM,
        ha="left", va="center")
kx.text(0.50, 0.145, r"\SI{2.5}{mm} cube", ha="center", va="center",
        fontsize=8.8, color=fs.HERO)
kx.text(0.22, 0.065, r"\rule{2.3mm}{2.3mm}", ha="left", va="center",
        fontsize=9.0, color=SOLID)
kx.text(0.32, 0.065, "solid PLA", ha="left", va="center",
        fontsize=8.5, color=fs.HERO)
kx.text(0.62, 0.065, "void: open", ha="left", va="center",
        fontsize=8.5, color=fs.HERO)

fig.subplots_adjust(left=0.015, right=0.985, bottom=0.015, top=0.985,
                    wspace=-0.02, hspace=-0.08)

# Save through the direct PDF backend: vector surfaces, vector TeX labels, an
# explicit opaque page, and therefore no raster soft masks.  If Poppler is
# available, also make the review preview from that exact PDF (and exercise the
# renderer used by many journal/arXiv pipelines).
out = os.path.join(fs.FIGS, "fig_geometry.pdf")
fig.savefig(out, facecolor="white", transparent=False)
os.makedirs(fs.PREVIEW, exist_ok=True)
pdftoppm = shutil.which("pdftoppm")
if pdftoppm:
    subprocess.run([
        pdftoppm, "-png", "-r", "300", "-singlefile", out,
        os.path.join(fs.PREVIEW, "fig_geometry"),
    ], check=True)
print("wrote", out)
