"""fig_neff_collapse.py -- F4 N_eff collapse plot (S4 geometry/theory skeleton).

x-axis = N_eff_exact (the robust, all-cell-count form) for every
topology x infill x swept-cell-size point from data/geom_stats/summary.csv.
y-axis (skeleton) = the theory collapse target gamma2 * f / (3(1-f)) = 1/N_eff,
so the points lie on the slope -1 reference line by construction. In S6 the
y-values are REPLACED by the Geant4-measured deconvolved Delta_kappa4 /
(3 a^2 f(1-f) L^2); the collapse is confirmed if those land on the -1 line.

Run inside g4highland:  python figs/src/fig_neff_collapse.py
"""
from __future__ import annotations

import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt   # noqa: E402
import numpy as np                # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SUMMARY = os.path.join(ROOT, "data", "geom_stats", "summary.csv")
OUT = os.path.join(ROOT, "figs", "fig_neff_collapse.pdf")

COLORS = {"rectilinear": "#d62728", "gyroid": "#1f77b4", "schwarzp": "#2ca02c",
          "diamond": "#9467bd", "voronoi": "#ff7f0e"}
MARKERS = {0.20: "o", 0.30: "s", 0.40: "^", 0.50: "D"}


def load():
    rows = []
    with open(SUMMARY) as fh:
        for r in csv.DictReader(fh):
            ne = float(r["N_eff_exact"])
            rows.append((r["geometry"], round(float(r["f_designed"]), 2),
                         float(r["cell_size"]), ne))
    return rows


def main():
    rows = load()
    finite = [r for r in rows if np.isfinite(r[3]) and r[3] > 0]
    n_off = len(rows) - len(finite)

    fig, ax = plt.subplots(figsize=(6.4, 5.0))
    # theory -1 reference line
    xs = np.logspace(np.log10(min(r[3] for r in finite) * 0.7),
                     np.log10(max(r[3] for r in finite) * 1.4), 100)
    ax.plot(xs, 1.0 / xs, "k--", lw=1.3, zorder=1,
            label=r"theory: $\gamma_2 f/[3(1-f)] = N_{\mathrm{eff}}^{-1}$ (slope $-1$)")

    seen = set()
    for geom, f, cell, ne in finite:
        fkey = min(MARKERS, key=lambda k: abs(k - f))
        lab = geom if geom not in seen else None
        seen.add(geom)
        ax.scatter(ne, 1.0 / ne, c=COLORS.get(geom, "gray"),
                   marker=MARKERS[fkey], s=42, edgecolor="k", linewidth=0.4,
                   alpha=0.85, zorder=3, label=lab)

    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel(r"$N_{\mathrm{eff}}^{\rm exact} = f(1-f)L^2/\mathrm{Var}(t)$")
    ax.set_ylabel(r"collapse target  $\gamma_2\,f/[3(1-f)]$  "
                  r"(S6: $\to \Delta\kappa_4 / 3a^2 f(1-f)L^2$)")
    ax.set_title("F4 N$_{\\rm eff}$ collapse (S4 geometry skeleton; "
                 "Geant4 $\\Delta\\kappa_4$ added in S6)")

    # marker legend for infill
    from matplotlib.lines import Line2D
    fmark = [Line2D([0], [0], marker=MARKERS[k], color="w", markerfacecolor="gray",
                    markeredgecolor="k", markersize=7, label=f"f={k:.2f}")
             for k in sorted(MARKERS)]
    leg1 = ax.legend(loc="upper right", fontsize=8, framealpha=0.9)
    ax.add_artist(leg1)
    ax.legend(handles=fmark, loc="lower left", fontsize=8, title="infill",
              framealpha=0.9)
    note = (f"points: topology x infill x cell-size sweep ({len(finite)})\n"
            f"periodic lattices: N_eff cell-independent; voronoi (stochastic): "
            f"N_eff ~ 1/cell")
    if n_off:
        note += f"\n{n_off} diamond points off-scale (Var(t)->0, N_eff->inf)"
    ax.text(0.02, 0.97, note, transform=ax.transAxes, fontsize=7, va="top",
            ha="left", bbox=dict(boxstyle="round", fc="w", alpha=0.8))
    ax.grid(True, which="both", alpha=0.25)
    fig.tight_layout()
    fig.savefig(OUT)
    print(f"wrote {OUT}  ({len(finite)} points, {n_off} off-scale)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
