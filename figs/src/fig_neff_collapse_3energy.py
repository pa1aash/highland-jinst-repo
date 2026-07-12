#!/usr/bin/env python3
"""fig_neff_collapse_3energy.py -- the N_eff^-1 collapse at three energies (money plot),
with a lower residual panel.

Top: C = dk4/[3 a_eff^2 f(1-f) L^2] against N_eff, colour = topology, marker fill =
energy (200 open / 500 half / 1000 full); the derived line C = N_eff^-1 is the hero,
the pooled OLS fit is recessed; diamond faint, excluded from the fit (in the legend).
Bottom: the same points as C*N_eff (log-x) with the pooled-fit CI band, so the
deviation from the law is visible point by point.
Reads e2_results_combined.json (200+500) + e2_results_m3_1000.json (1000).
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

L = 10.0
J2 = fs.load("e2_results_combined.json")
J1 = fs.load("e2_results_m3_1000.json")
rows = J2["rows"] + J1["rows"]
aE = {int(k): v for k, v in {**J2["a_eff_of_E"], **J1["a_eff_of_E"]}.items()}
fit = J2["exponent_fit"]

EGREY = "#3a3a3a"   # neutral swatch colour for the energy key (fill, not topology)


def Cval(r):
    return r["dk4"] / (3.0 * aE[r["E"]] ** 2 * r["f_built"] * (1 - r["f_built"]) * L ** 2)


fig, (ax, axr) = plt.subplots(2, 1, figsize=(fs.W078, fs.W078 * 1.04), sharex=True,
                              height_ratios=[2.6, 1.0])

pts = [r for r in rows if r["dk4"] > 0 and np.isfinite(r["N_eff"])]
EDODGE = {200: 0.95, 500: 1.0, 1000: 1.05}   # x-dodge (+/-5%); N_eff is energy-independent
for r in pts:
    C = Cval(r)
    Clo, Chi = r["dk4_lo"] / r["dk4"] * C, r["dk4_hi"] / r["dk4"] * C
    t = r["topology"]; col = fs.COLORS[t]
    # fit exclusions: diamond (consistency corner) AND thin-flagged points (Voronoi
    # f=0.20/0.30) -- disclosed in the caption. Drawn as faint markers with NO error
    # bars, so their wide CIs do not throw long whiskers across the collapse.
    is_x = t == "diamond" or bool(r.get("thin"))
    st = fs.estyle(r["E"], col)
    xd = r["N_eff"] * EDODGE[int(r["E"])]
    if t == "diamond":
        xd *= 0.88   # extra dodge so the faint diamond pair clears the Voronoi points
    R = C * r["N_eff"]
    if is_x:
        mk = dict(marker=fs.MARKERS[t], ms=3.8, mew=0.8, ls="", alpha=0.32,
                  zorder=2, **st)
        ax.plot(xd, C, **mk)
        axr.plot(xd, R, **mk)
    else:
        kw = dict(fmt=fs.MARKERS[t], ms=4.6, mew=0.9, zorder=4,
                  ecolor=col, elinewidth=0.8, capsize=1.7, capthick=0.7, **st)
        ax.errorbar(xd, C, yerr=[[max(C - Clo, 1e-30)], [max(Chi - C, 1e-30)]], **kw)
        axr.errorbar(xd, R,
                     yerr=[[max(R - Clo * r["N_eff"], 1e-30)],
                           [max(Chi * r["N_eff"] - R, 1e-30)]], **kw)

xs = np.array([r["N_eff"] for r in pts])
xx = np.logspace(np.log10(xs.min() * 0.8), np.log10(xs.max() * 1.25), 80)

# the DERIVED hero line (heaviest), with the pooled OLS fit clearly subordinate
# (thin, grey, dashed): the derived-dominant / fit-recessed hierarchy IS the argument.
ax.plot(xx, 1.0 / xx, "-", color=fs.HERO, lw=2.3, zorder=5)
ax.plot(xx, np.exp(fit["intercept"]) * xx ** fit["slope"], ls=fs.DASH_FIT,
        color=fs.MUTE, lw=fs.LW_FIT, zorder=3)
# direct curve labels (<= 3 series): one label per line -- the hero equation on the
# derived line (parameter-free is stated in the caption), the pooled fit on its dashes.
# lowercase avoids the rotated-serif capital-O reading as "Q".
ax.text(2.15, 0.60, r"$C=N_\mathrm{eff}^{-1}$",
        color=fs.HERO, fontsize=11, rotation=-26, rotation_mode="anchor",
        ha="left", va="bottom")
ax.text(7.4, 0.132, r"pooled fit", color=fs.MUTE, fontsize=8.5, rotation=-26,
        rotation_mode="anchor", ha="center", va="top")

ax.set_xscale("log"); ax.set_yscale("log")
ax.set_ylabel(r"$C=\Delta\kappa_4\,/\,[\,3a_\mathrm{eff}^2 f(1-f)L^2\,]$")
ax.set_xlim(1.7, 23); ax.set_ylim(0.022, 1.35)
# log-y mantissa ticks: a CONSISTENT 1-2-3-5 ladder, every drawn tick labelled
# (mixed labelled/unlabelled mantissas read as errors in review)
from matplotlib.ticker import FixedLocator, FixedFormatter  # noqa: E402
ax.yaxis.set_minor_locator(FixedLocator([0.5, 0.3, 0.2, 0.05, 0.03]))
ax.yaxis.set_minor_formatter(FixedFormatter(
    [r"$5{\times}10^{-1}$", r"$3{\times}10^{-1}$", r"$2{\times}10^{-1}$",
     r"$5{\times}10^{-2}$", r"$3{\times}10^{-2}$"]))
ax.tick_params(axis="y", which="minor", labelsize=7.5)
fs.despine(ax)

# ---- ONE combined legend (energy fill + topology), upper-right whitespace ----
hdr = lambda s: Line2D([], [], marker="none", ls="none", label=r"\textbf{%s}" % s)
en_h = [Line2D([], [], marker="o", ls="", ms=5.5, label=rf"\SI{{{E}}}{{MeV}}",
               **fs.estyle(E, EGREY)) for E in (200, 500, 1000)]
# topology swatches drawn as neutral OUTLINES (mfc=white): shape+colour carry the
# topology, leaving the open/half/solid fill channel exclusively to the energy key.
topo_h = [Line2D([], [], marker=fs.MARKERS[t], ls="", mfc="white",
                 mec=fs.COLORS[t], mew=1.1, ms=6, alpha=0.45 if t == "diamond" else 1.0,
                 label=fs.TOPO_LABEL[t] + (r" (excl.)" if t == "diamond" else ""))
          for t in ("rectilinear", "schwarzp", "gyroid", "voronoi", "diamond")]
handles = [hdr("Energy")] + en_h + [hdr("Topology")] + topo_h
ax.legend(handles=handles, loc="upper right", bbox_to_anchor=(1.0, 1.0),
          fontsize=8.5, labelspacing=0.34, handletextpad=0.5, borderaxespad=0.2)

# ---- residual panel: C*N_eff, pooled-fit CI band about the derived value 1 ----
band_lo = np.exp(fit["intercept"]) * xx ** (fit["slope_lo"] + 1.0)
band_hi = np.exp(fit["intercept"]) * xx ** (fit["slope_hi"] + 1.0)
axr.fill_between(xx, np.minimum(band_lo, band_hi), np.maximum(band_lo, band_hi),
                 facecolor=fs.FAINT, alpha=0.85, edgecolor=fs.MUTE, linewidth=0.5,
                 zorder=1)
axr.axhline(1.0, color=fs.HERO, lw=1.4, zorder=2)
axr.set_xscale("log")
axr.set_xticks([2, 3, 5, 10, 20])
axr.set_xticklabels(["2", "3", "5", "10", "20"])
axr.minorticks_off()
axr.set_xlabel(r"effective cell count $N_\mathrm{eff}=f(1-f)L^2/\mathrm{Var}(t)$")
axr.set_ylabel(r"$C\,N_\mathrm{eff}$")
axr.set_ylim(0.4, 1.5)
axr.set_yticks([0.5, 1.0, 1.5])
# annotate the band in the data-free gap between the gyroid and Voronoi clusters
axr.annotate("pooled-fit 95\\% CI", xy=(7.0, 1.06), xytext=(7.0, 1.40),
             fontsize=8.5, color=fs.MUTE, ha="center", va="bottom",
             arrowprops=dict(arrowstyle="-", color=fs.MUTE, lw=0.6, shrinkA=2, shrinkB=2))
fs.despine(axr)

fs.save(fig, "fig_neff_collapse_3energy")
