#!/usr/bin/env python3
"""Result 2: the geometry-induced fourth cumulant follows the scale-mixture law.

Observed deconvolved Delta-kappa4 against the parameter-free prediction
3 a_eff^2 Var(t_pla), for every positive, QC-resolved campaign row at 200, 500 and
1000 MeV.  The line is y=x -- there is no fitted degree of freedom.

Through v4 this was panel (b) of fig_width_invariance, subordinate to a figure
whose title was about width.  It is the mechanism proof of the paper and is drawn
on its own axes here.
"""
from __future__ import annotations

import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

J2 = fs.load("e2_results_combined.json")
J1 = fs.load("e2_results_m3_1000.json")
rows = J2["rows"] + J1["rows"]
a_eff = {int(k): v for k, v in {**J2["a_eff_of_E"], **J1["a_eff_of_E"]}.items()}

TOPOS = ["rectilinear", "schwarzp", "gyroid", "diamond", "voronoi"]


def main():
    shape_rows = [
        r for r in rows
        if r.get("dk4", 0) > 0
        and not r.get("thin")
        and np.isfinite(r.get("tpla_var", np.nan))
        and r["tpla_var"] > 0
    ]

    fig, ax = plt.subplots(figsize=(fs.W078, fs.W078 * 0.92))

    predictions = np.array([
        3.0 * a_eff[int(r["E"])] ** 2 * r["tpla_var"] for r in shape_rows
    ])
    observed = np.array([r["dk4"] for r in shape_rows])
    lo_lim = min(predictions.min(), observed.min()) / 1.45
    hi_lim = max(predictions.max(), observed.max()) * 1.45

    # y = x, unfitted.  v4 wrote "$y=x$" on the line at a 36-degree rotation; the
    # caption states it, so the canvas does not repeat it.
    ax.plot([lo_lim, hi_lim], [lo_lim, hi_lim], color=fs.HERO,
            lw=1.3, zorder=1)

    for row, pred in zip(shape_rows, predictions):
        topo = row["topology"]
        color = fs.COLORS[topo]
        y = row["dk4"]
        ylo, yhi = row["dk4_lo"], row["dk4_hi"]
        ax.errorbar(
            pred, y,
            yerr=[[y - ylo], [yhi - y]],
            fmt=fs.MARKERS[topo], ms=fs.MS, mew=1.0, zorder=4,
            **fs.estyle(row["E"], color), **fs.ebar(color),
        )

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(lo_lim, hi_lim)
    ax.set_ylim(lo_lim, hi_lim)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel(
        r"scale-mixture prediction $3a_\mathrm{eff}^2\,\mathrm{Var}(t_\mathrm{pla})$ [rad$^4$]"
    )
    ax.set_ylabel(r"observed $\Delta\kappa_4$ [rad$^4$]")

    header = lambda label: Line2D([], [], marker="none", ls="none",
                                  label=rf"\textbf{{{label}}}")
    blank = Line2D([], [], marker="none", ls="none", label="")
    energy_h = [
        Line2D([], [], marker="o", ls="none", ms=5.6,
               label=rf"\SI{{{E}}}{{MeV}}", **fs.estyle(E, fs.HERO))
        for E in (200, 500, 1000)
    ]
    topo_h = [
        Line2D([], [], marker=fs.MARKERS[t], ls="none", ms=5.6,
               mfc="white", mec=fs.COLORS[t], mew=1.1,
               label=fs.TOPO_LABEL[t])
        for t in TOPOS
    ]
    # Matplotlib fills multi-column legends by column; six entries per column.
    handles = [header("Energy"), *energy_h, blank, blank,
               header("Topology"), *topo_h]
    ax.legend(
        handles=handles, ncol=2, loc="upper left", fontsize=8.5,
        columnspacing=1.2, handletextpad=0.45, labelspacing=0.28,
        borderaxespad=0.6,
    )

    fs.save(fig, "fig_scale_mixture")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
