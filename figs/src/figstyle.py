"""figstyle.py -- shared publication style for the S8 figure set.

Matches the existing repo figures (matplotlib Agg, mathtext, consistent topology
colours, error bars + disclosures visible). Import COLORS / set_style() / data path.
"""
from __future__ import annotations
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
AOUT = os.path.join(ROOT, "data", "analysis")
FIGS = os.path.join(ROOT, "figs")

# topology colours (consistent with fig_neff_collapse_2energy.py)
COLORS = {"rectilinear": "#d62728", "schwarzp": "#2ca02c", "gyroid": "#1f77b4",
          "diamond": "#9467bd", "voronoi": "#ff7f0e"}
# physics-list colours for the MSC systematic
PHYS = {"WentzelVI": "#1f77b4", "Urban": "#d62728"}
FOAM_BAND = (0.10, 0.50)      # mm, ~100-500 um detector-foam + print pore band


def set_style():
    plt.rcParams.update({
        "font.size": 10, "axes.titlesize": 10, "axes.labelsize": 10,
        "legend.fontsize": 8, "xtick.labelsize": 9, "ytick.labelsize": 9,
        "axes.grid": True, "grid.alpha": 0.22, "figure.dpi": 130,
        "axes.axisbelow": True, "legend.framealpha": 0.9,
    })


def load(name):
    return json.load(open(os.path.join(AOUT, name)))


def save(fig, stem):
    out = os.path.join(FIGS, stem + ".pdf")
    fig.savefig(out, bbox_inches="tight")
    print("wrote", out)
    return out
