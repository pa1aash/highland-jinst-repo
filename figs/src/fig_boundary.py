#!/usr/bin/env python3
"""fig_boundary.py -- the validity boundaries on a common cell-size axis.

Both panels put cell size on the (log) vertical axis, but each panel keeps its
own data-driven range: panel (a)'s transport sweep floors at 5 um, while panel
(b)'s c_homog reaches sub-0.01 um, so a single shared/aligned scale would leave
one panel mostly empty. The axes are therefore INDEPENDENT (not aligned) -- each
is labelled "cell size" because that is the quantity it shows, not to imply a
common scale. Horizontal axes differ (kurtosis vs energy) and are labelled
accordingly.

(a) gamma2 profile (evidence): x = excess kurtosis gamma2 (linear), y = cell.
    Transport curves (rectilinear, gyroid; 200 MeV) over the measured sweep
    5 um - 2.5 mm, with full-Geant4 anchors (open markers, WentzelVI) at the
    2.5 mm printable cell (both topologies) and the 0.2 mm foam-scale cell
    (rectilinear). A single method legend fixes line=transport, open=Geant4.
(b) boundary map (message): x = proton kinetic energy, y = cell.
    c_break lines (both topologies), 100 MeV Geant4-confirmed onsets (open
    markers), and the transport-derived rectilinear c_homog band. A single dark
    double arrow carries the payoff: the pore band sits >= 2 decades above
    c_homog at every energy.

Reads homog_boundary.json, e5_msc_systematic.json (foam anchor), e0_break.json.
Geant4 gamma2 at the 2.5 mm cell (200 MeV): rectilinear 2.22, gyroid 1.28
  % SOURCE: data/analysis/homog_boundary.md, C1 table.
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.legend_handler import HandlerTuple

H = fs.load("homog_boundary.json")
E5 = fs.load("e5_msc_systematic.json")
B = fs.load("e0_break.json")

fig, (axA, axB) = plt.subplots(1, 2, figsize=(fs.FULL, fs.FULL * 0.54),
                               gridspec_kw={"width_ratios": [1.0, 1.5]})
FOAM_UM = (fs.FOAM_BAND[0] * 1e3, fs.FOAM_BAND[1] * 1e3)   # 100-500 um

# both panels: log cell-size axis in micrometres, each spanning its own data
# (no half-empty axis). The foam band is the same 100-500 um strip in both.
axA.set_yscale("log")
axA.set_ylim(3.6, 5200)
axA.set_ylabel(r"cell size [\si{\micro\metre}]")
axB.set_yscale("log")
axB.set_ylim(1.3e-3, 1.6e3)
axB.set_ylabel(r"cell size [\si{\micro\metre}]")

for ax in (axA, axB):
    ax.axhspan(*FOAM_UM, color=fs.FOAM, alpha=0.32, lw=0, zorder=0)

# ---------- (a) gamma2 profile: x = gamma2, y = cell ----------
for t in ("rectilinear", "gyroid"):
    cur = H["gamma2_curves"][t]["200"]
    cells = np.array(sorted(float(k) for k in cur))
    cells = cells[cells <= 2.5]          # end curves at the Geant4 anchor cell
    axA.plot([cur[f"{x:g}"] for x in cells], cells * 1e3, "-",
             color=fs.COLORS[t], lw=1.7, zorder=3)

# Geant4 anchors, all 200 MeV -> open markers, WentzelVI solid edge
g4_25 = {"rectilinear": 2.22, "gyroid": 1.28}
for t, g in g4_25.items():
    fs.phys_scatter(axA, [g], [2500], fs.COLORS[t], "WentzelVI",
                    marker=fs.MARKERS[t], size=38, zorder=5, filled=False)
g_w = E5["foam"]["locked_gamma2_g4"]     # 1.965, 0.2 mm rectilinear
fs.phys_scatter(axA, [g_w], [200], fs.COLORS["rectilinear"], "WentzelVI",
                marker=fs.MARKERS["rectilinear"], size=38, zorder=5, filled=False)

# direct topology labels over the curve tops
axA.text(2.18, 3500, "rectilinear", fontsize=9.5, color=fs.COLORS["rectilinear"],
         ha="center", va="bottom")
axA.text(1.19, 3500, "gyroid", fontsize=9.5, color=fs.COLORS["gyroid"],
         ha="center", va="bottom")

# one method legend (the figure's only legend): line = transport, open = Geant4.
# both Geant4 marker shapes are shown (circle = rectilinear, triangle = gyroid,
# in their topology colours) so the open triangle is defined, not just the circle.
g4_rect = Line2D([0], [0], color="none", marker=fs.MARKERS["rectilinear"],
                 mfc="white", mec=fs.COLORS["rectilinear"], mew=1.1, ms=6.5)
g4_gyr = Line2D([0], [0], color="none", marker=fs.MARKERS["gyroid"],
                mfc="white", mec=fs.COLORS["gyroid"], mew=1.1, ms=6.5)
proxies = [Line2D([0], [0], color="#4d4d4d", lw=1.7), (g4_rect, g4_gyr)]
leg = axA.legend(proxies, ["transport", "Geant4"], title=r"\SI{200}{MeV}",
                 loc="upper left", bbox_to_anchor=(0.015, 0.985),
                 fontsize=9, title_fontsize=9, handlelength=1.5,
                 labelspacing=0.5, handletextpad=0.6, borderaxespad=0.0,
                 handler_map={tuple: HandlerTuple(ndivide=None, pad=0.7)})
leg.get_title().set_ha("left")

# homogeneous prediction: gamma2 = 0 is the reference the curves are measured from
axA.axvline(0.0, color=fs.MUTE, ls=(0, (4, 2)), lw=0.9, zorder=1)
axA.text(-0.10, 25, "homogeneous", fontsize=8.5, color=fs.MUTE,
         rotation=90, ha="center", va="center", zorder=6)

axA.set_xlim(-0.22, 2.55)
axA.set_xticks([0, 1, 2])
axA.set_xticks([0.5, 1.5, 2.5], minor=True)   # finer reference for the boundary
axA.set_xlabel(r"excess kurtosis $\gamma_2=\Delta\kappa_4/\kappa_2^2$")
fs.despine(axA); fs.panel(axA, "a")

# ---------- (b) boundary map: x = energy, y = cell ----------
Pm = np.array(B["momenta_MeV"], float)
cb = {t: np.array([B["cell_break_mm"][t][str(int(p))] for p in Pm]) * 1e3
      for t in ("rectilinear", "gyroid")}
ch_lo = np.array([H["cell_homog"]["rectilinear"][str(int(p))]["0.1"] for p in Pm]) * 1e3
ch_hi = np.array([H["cell_homog"]["rectilinear"][str(int(p))]["1.0"] for p in Pm]) * 1e3

# foam / print pore band label (placed where c_break has dropped below it)
axB.text(640, 224, "foam / print pores", fontsize=9, color=fs.FOAM_EDGE,
         va="center", ha="center", zorder=7)

# c_break lines + 100 MeV Geant4 onsets (open markers)
for t in ("rectilinear", "gyroid"):
    axB.plot(Pm, cb[t], "-", color=fs.COLORS[t], lw=1.8, zorder=4)
    fs.phys_scatter(axB, [100], [cb[t][0]], fs.COLORS[t], "WentzelVI",
                    marker=fs.MARKERS[t], size=34, zorder=6, filled=False)
# leader binds the label to the open-marker pair (G6: no floating attribution)
axB.annotate(r"Geant4, \SI{100}{MeV}", xy=(102, 660), xytext=(108, 880),
             fontsize=9, color=fs.MUTE, ha="left", va="bottom",
             arrowprops=dict(arrowstyle="-", color=fs.MUTE, lw=0.6,
                             shrinkA=1, shrinkB=1))
# name the pair once, and identify each line by topology (colours reused from
# panel a) so panel (b) is self-contained without importing (a)'s key
axB.text(1040, 57, r"$c_\mathrm{break}$", fontsize=10, color="#3a3a3a",
         ha="left", va="center")
axB.text(255, 300, "rectilinear", fontsize=8.5, color=fs.COLORS["rectilinear"],
         ha="center", va="bottom", zorder=7)
axB.text(255, 132, "gyroid", fontsize=8.5, color=fs.COLORS["gyroid"],
         ha="center", va="top", zorder=7)

# c_homog: rectilinear threshold band, neutral grey (no invented centre line)
axB.fill_between(Pm, ch_lo, ch_hi, color=fs.FAINT, alpha=0.72, lw=0, zorder=2)
axB.plot(Pm, ch_hi, "-", color=fs.MUTE, lw=0.9, zorder=3)
axB.text(104, 0.12, r"$c_\mathrm{homog}$", fontsize=10, color=fs.MUTE,
         ha="left", va="center")

# the payoff: the >= 2-decade gap between the pore band and c_homog (dark = hero)
axB.annotate("", xy=(340, 1.0), xytext=(340, FOAM_UM[0]),
             arrowprops=dict(arrowstyle="<->", color=fs.HERO, lw=1.1,
                             shrinkA=0, shrinkB=0))
axB.text(372, 9.5, r"$\geq 10^{2}\times$", fontsize=10.5, color=fs.HERO,
         ha="left", va="center")

axB.set_xscale("log")
axB.set_xlim(92, 1300)
axB.set_xticks([100, 200, 500, 1000])
axB.set_xticklabels(["100", "200", "500", "1000"])
from matplotlib.ticker import NullLocator  # noqa: E402
axB.xaxis.set_minor_locator(NullLocator())   # drop x minors; keep y log minors
axB.set_xlabel(r"proton kinetic energy $E$ [\si{MeV}]")
fs.despine(axB); fs.panel(axB, "b")

fs.save(fig, "fig_boundary")
