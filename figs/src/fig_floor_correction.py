#!/usr/bin/env python3
"""fig_floor_correction.py -- S6 Stage-2A: the floor-subtraction correction is
physically keyed. Delta = k_eff(2nd-order) - k_eff(all-order) vs the floor-bias-per-
unit-signal variable skew(tpla)/Var(tpla). A low-order floor expansion biases a small
kurtosis signal sitting on a large floor with a skewed path-length distribution; the
bias scales with the path skewness AND inversely with the signal (~Var(tpla)), so the
correction lands on the small-signal / skewed-foam configs and ~0 on the clean ones.
Reads data/analysis/e2_methods_lock.json.
"""
from __future__ import annotations
import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
J = json.load(open(os.path.join(ROOT, "data", "analysis", "e2_methods_lock.json")))
rows = J["per_config"]
colors = {"rectilinear": "#d62728", "schwarzp": "#2ca02c", "gyroid": "#1f77b4",
          "voronoi": "#ff7f0e"}

fig, ax = plt.subplots(1, 2, figsize=(10.5, 4.6))
for panel, (xkey, xlab) in enumerate([
        ("key_var", r"skew$(t_\mathrm{pla})\,/\,$Var$(t_\mathrm{pla})$  (floor-bias / signal)"),
        ("skew_tpla", r"skew$(t_\mathrm{pla})$  (path-length skewness alone)")]):
    for t, c in colors.items():
        xs = [r[xkey] for r in rows if r["topology"] == t]
        ys = [r["delta"] for r in rows if r["topology"] == t]
        ax[panel].scatter(xs, ys, c=c, s=55, label=t, edgecolor="k", linewidth=0.4, zorder=3)
    ax[panel].axhline(0, color="grey", lw=0.8, ls=":")
    rho = J["rho_delta_keyvar"] if xkey == "key_var" else J["rho_delta_skew"]
    ax[panel].set_xlabel(xlab)
    ax[panel].set_title(rf"$\rho$ = {rho:.2f}", fontsize=10)
    ax[panel].grid(alpha=0.25)
ax[0].set_ylabel(r"$\Delta = k_\mathrm{eff}^\mathrm{2nd-order} - k_\mathrm{eff}^\mathrm{all-order}$")
ax[0].legend(fontsize=8, title="topology")
fig.suptitle("Floor-subtraction correction is keyed to floor-bias/signal (left), "
             "not skewness alone (right)", fontsize=10)
fig.tight_layout()
out = os.path.join(ROOT, "figs", "fig_floor_correction.pdf")
fig.savefig(out)
print("wrote", out)
