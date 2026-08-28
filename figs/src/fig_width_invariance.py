#!/usr/bin/env python3
"""Result 1: the projected-width law is topology-blind.

Single panel: the width-equivalent material fraction after normalising by each
run's realised mean PLA path.  This removes the nominal/as-built fill mismatch
and tests the actual width law; every campaign configuration closes within 1.9%.

The complementary shape law (observed Delta-kappa4 against the scale-mixture
prediction) was panel (b) here through v4.  It is the paper's mechanism proof and
now stands alone as fig_scale_mixture.py.
"""
from __future__ import annotations

import collections
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt

J2 = fs.load("e2_results_combined.json")
J1 = fs.load("e2_results_m3_1000.json")
rows = J2["rows"] + J1["rows"]

TOPOS = ["rectilinear", "schwarzp", "gyroid", "diamond", "voronoi"]
FILLS = [0.20, 0.30, 0.40, 0.50]


def corrected_width(row):
    """Width-equivalent fill divided by the realised mean path fraction."""
    return row["f_width"] / (row["tpla_mean"] / 10.0)


def main():
    width_rows = [
        r for r in rows
        if r.get("f_designed", 0) > 0
        and np.isfinite(r.get("f_width", np.nan))
        and np.isfinite(r.get("tpla_mean", np.nan))
        and r["tpla_mean"] > 0
    ]

    fig, ax = plt.subplots(figsize=(fs.FULL, fs.FULL * 0.40))

    S = 0.52
    FS_ = 1.82
    GGAP = 2.05
    GBASE = (len(FILLS) - 1) * FS_ + GGAP

    # v4 filled a grey band over 0.98--1.02, which covered four fifths of the
    # axes and made the panel read as mostly shading.  Two thin dashed rules
    # carry the same +/-2% reference at a fraction of the ink.
    ax.axhline(1.0, color=fs.HERO, lw=fs.LW_REF, zorder=1)
    for edge in (0.98, 1.02):
        ax.axhline(edge, color=fs.MUTE, lw=0.7, ls=(0, (4, 3)), zorder=1)

    clusters = collections.defaultdict(list)
    for row in width_rows:
        clusters[(row["topology"], round(row["f_designed"], 2))].append(row)

    for (topo, fill), group in clusters.items():
        ti, fi = TOPOS.index(topo), FILLS.index(fill)
        centre = ti * GBASE + fi * FS_
        group = sorted(group, key=lambda r: int(r["E"]))
        for k, row in enumerate(group):
            x = centre + (k - (len(group) - 1) / 2) * S
            ax.plot(
                x, corrected_width(row), fs.MARKERS[topo],
                ms=fs.MS, mew=1.0, zorder=4,
                **fs.estyle(row["E"], fs.COLORS[topo]),
            )

    # Topology group names sit ABOVE the frame, where the panel letter would be
    # on a multi-panel figure.  They are category labels for a grouped axis, not
    # annotation, so they stay -- but in body black, since the marker hue already
    # encodes topology and colouring the text twice-encodes it for no gain.
    for ti, topo in enumerate(TOPOS):
        if ti:
            ax.axvline(ti * GBASE - GGAP / 2, color=fs.FAINT, lw=0.6, zorder=0)
        ax.text(
            ti * GBASE + 1.5 * FS_, 1.012, fs.TOPO_LABEL[topo],
            transform=ax.get_xaxis_transform(),
            ha="center", va="bottom", fontsize=9, color=fs.HERO,
        )

    tick_x = [ti * GBASE + fi * FS_ for ti in range(len(TOPOS)) for fi in range(len(FILLS))]
    ax.set_xticks(tick_x)
    ax.set_xticklabels([f"{f:.1f}" for _ in TOPOS for f in FILLS], fontsize=8.5)
    ax.set_xlim(-1.05, (len(TOPOS) - 1) * GBASE + 3 * FS_ + 1.05)
    ax.set_ylim(0.976, 1.026)
    ax.set_yticks([0.98, 0.99, 1.00, 1.01, 1.02])
    ax.set_xlabel(r"designed fill fraction $f$")
    ax.set_ylabel(r"$f_\mathrm{width}/(\langle t_\mathrm{pla}\rangle/L)$")
    # The x axis is categorical (four discrete designed fills per topology);
    # auto minor ticks between the slots would be meaningless.
    fs.nominor(ax, "x")

    fs.save(fig, "fig_width_invariance")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
