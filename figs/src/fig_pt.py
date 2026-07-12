#!/usr/bin/env python3
"""fig_pt.py -- the line-integral distribution p(t), as clean small multiples.

Three stacked panels (rectilinear, gyroid, Voronoi at f = 0.40, 200 MeV), shared
t axis, linear density axis per panel. The continuum is a filled step density.
The discrete point masses -- the t = 0 void channel (all porous topologies) and
the t = L through-solid channel (rectilinear only) -- are drawn as lollipop
stems (stem + dot) so they read unmistakably as atoms, NOT as tall density bars;
their probabilities are printed beside them. The shared dashed line marks the
common mean <t> = fL: same mean everywhere (Result 1), very different spread and
hence N_eff (Result 2). All commentary lives in the caption.
Reads data/analysis/pt_hist.json (tools/make_pt_hist.py; seeded P7 runs).
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.transforms import blended_transform_factory

D = fs.load("pt_hist.json")
# canonical straight-chord N_eff (same source as Table 5 / the collapse), so the
# panel labels match the table (voronoi f=0.40 @200 MeV: 9.3, not the var_t-derived 9.4).
_E2 = fs.load("e2_results_combined.json")
NEFF = {r["topology"]: r["N_eff"] for r in _E2["rows"]
        if r["E"] == 200 and abs(r["f_designed"] - 0.40) < 1e-6}
bins = np.array(D["bins_mm"])
dw = bins[1] - bins[0]                     # native bin width (0.1 mm)
fL = D["f_designed"] * D["L_mm"]
L = D["L_mm"]

K = 2                                      # display rebin: 0.1 mm -> 0.2 mm
bins_d = bins[::K]
ctr = 0.5 * (bins_d[1:] + bins_d[:-1])

ORDER = ("rectilinear", "gyroid", "voronoi")
SOLID_ATOM = {"rectilinear"}              # only aligned struts give a t = L chord


def atom_prob(t):
    """The two point masses for topology t: (P(t=0) void, P(t=L) through-solid)."""
    d = D["topologies"][t]
    pv = d["p_void"]
    ps = np.array(d["density"])[-1] * dw if t in SOLID_ATOM else 0.0
    return pv, ps


# ONE probability -> spike-height map shared by every panel, so the spikes are
# drawn TO SCALE in their probabilities (P(t=0) rect 5x P(t=L); gyroid consistent).
# Height is set in axes fraction (independent of each panel's density ylim), so
# equal probability = equal pixel height across the three panels.
PMAX = max(p for t in ORDER for p in atom_prob(t) if p > 0.005)
KFRAC = 0.60 / PMAX                        # tallest spike (rect void) -> 0.60 of panel

fig, axes = plt.subplots(3, 1, sharex=True, figsize=(fs.W062, fs.W062 * 1.20))

for ax, t in zip(axes, ORDER):
    d = D["topologies"][t]
    col = fs.COLORS[t]
    dens = np.array(d["density"])
    p_void, p_solid = atom_prob(t)

    h = dens.reshape(-1, K).mean(axis=1)   # continuum density at 0.2 mm
    h_cont = h.copy()
    if p_void > 0.005:                     # atom, not density -> drop from continuum
        h_cont[0] = np.nan
    if p_solid > 0.005:
        h_cont[-1] = np.nan

    cont_max = np.nanmax(h_cont)
    top = cont_max * 1.62                  # headroom above the continuum for the spikes

    ax.fill_between(ctr, 0, np.nan_to_num(h_cont), step="mid",
                    color=col, alpha=0.20, lw=0, zorder=2)
    ax.step(ctr, h_cont, where="mid", color=col, lw=1.6, zorder=3)
    ax.axvline(fL, color=fs.MUTE, lw=0.9, ls=(0, (5, 4)), zorder=1)

    # ---- point masses as lollipops, HEIGHT = probability (shared KFRAC scale) ----
    # y in axes fraction (blended transform) so the spike encodes P directly and is
    # comparable across panels; the probability is also printed beside each spike.
    trans = blended_transform_factory(ax.transData, ax.transAxes)

    def lollipop(x, p, pos, ha, xlab):
        hf = p * KFRAC                     # spike top, in axes fraction
        ax.plot([x, x], [0, hf], transform=trans, color=col, lw=2.4,
                solid_capstyle="butt", zorder=4)
        ax.plot([x], [hf], transform=trans, marker="o", ms=5.2,
                mfc=col, mec=col, zorder=5)
        ax.text(xlab, hf + 0.035, rf"$P(t{{=}}{pos})={p:.2f}$", transform=trans,
                fontsize=9, color=col, ha=ha, va="bottom")

    if p_void > 0.005:
        lollipop(0.0, p_void, "0", "left", 0.35)
    if p_solid > 0.005:
        lollipop(L, p_solid, "L", "right", L - 0.35)

    # ---- per-topology identity + N_eff, top-right where the axes are empty ----
    neff = NEFF[t]
    ax.text(0.985, 0.99, fs.TOPO_LABEL[t], transform=ax.transAxes,
            fontsize=10.5, color=col, ha="right", va="top")
    ax.text(0.985, 0.855, rf"$N_\mathrm{{eff}}={neff:.1f}$", transform=ax.transAxes,
            fontsize=9, color=col, ha="right", va="top")

    ax.set_ylim(0, top)
    ax.set_xlim(-0.45, L + 0.45)
    ax.set_xticks([0, 2, 4, 6, 8, 10])
    ax.set_yticks([])                      # per-panel density scale carries no message
    fs.despine(ax, keep=("bottom",))

# shared mean label, parked above the top panel's peak (no bar reaches here)
axes[0].text(fL - 0.12, axes[0].get_ylim()[1] * 0.97, r"$\langle t\rangle = fL$",
             fontsize=9.5, color=fs.MUTE, ha="right", va="top")

# the stems carry explicit P(t=0)/P(t=L) labels (probability point masses) and the
# filled steps are the density (y-label), so no extra encoding note is needed.
axes[1].set_ylabel(r"line-integral density $p(t)$ \, [arb., per panel]")
axes[2].set_xlabel(r"material line-integral $t$ [mm]")

fs.save(fig, "fig_pt")
