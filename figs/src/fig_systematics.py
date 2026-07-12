#!/usr/bin/env python3
"""fig_systematics.py -- the systematics budget, three panels (prose order).

(a) periodic-only collapse exponent at 200, 500 and 1000 MeV under the locked WentzelVI
    physics, from the seeded campaign (matches Table 2 / the text): each is the
    periodic-lattice-only refit, dropping the stochastic points, so the panel shows the
    exponent where the straight-chord N_eff is accurate. Derived -1 line and the pooled
    (200+500) fit CI band for reference.
(b) foam-scale gamma2 at the 0.2 mm rectilinear cell under both MSC models -- the
    only place the Urban foam value is drawn (cut from fig_boundary in the redesign).
(c) print-realism tornado (sorted by largest cross-config shift): dot = the
    Geant4-anchored rectilinear f=0.40 value; whisker = min-max over the three
    f=0.40 configs (rectilinear, gyroid, Voronoi), so the quoted 10-18% tolerance
    dominance is visible, not just asserted. Tolerance (under+over) is one two-sided
    row in red; all other artifacts grey.
Reads e2_results_combined.json, e2_results_m3_1000.json, e4_print_realism.json,
e5_msc_systematic.json.
"""
from __future__ import annotations
import numpy as np
from matplotlib.ticker import NullLocator
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt

E4 = fs.load("e4_print_realism.json")
E5 = fs.load("e5_msc_systematic.json")
J2 = fs.load("e2_results_combined.json")          # fresh 200+500 (seeded, full floor)
J1 = fs.load("e2_results_m3_1000.json")           # fresh 1000 (full floor)
FIT = J2["exponent_fit"]                           # pooled 200+500 fit (band reference)
AEFF = dict(J2["a_eff_of_E"]); AEFF.update(J1["a_eff_of_E"])   # a per energy (+1000)


def periodic_slope(E):
    """Periodic-only WentzelVI collapse exponent at energy E from the seeded campaign.
    OLS slope + analytic 95% CI over the periodic (rectilinear/schwarzp/gyroid) rows."""
    src = J1["rows"] if E == 1000 else J2["rows"]
    rows = [r for r in src if r["E"] == E and not r.get("thin")
            and r["topology"] in ("rectilinear", "schwarzp", "gyroid")
            and r["dk4"] > 0]
    ne = np.array([r["N_eff"] for r in rows])
    f = np.array([r["f_built"] for r in rows])
    C = np.array([r["dk4"] for r in rows]) / (3 * float(AEFF[str(E)]) ** 2 * f * (1 - f) * 100.0)
    x, y = np.log(ne), np.log(C)
    A = np.vstack([x, np.ones_like(x)]).T
    coef = np.linalg.lstsq(A, y, rcond=None)[0]
    mse = np.sum((y - A @ coef) ** 2) / max(1, len(x) - 2)
    return float(coef[0]), float(1.96 * np.sqrt(mse / np.sum((x - x.mean()) ** 2)))


fig, ax = plt.subplots(1, 3, figsize=(fs.FULL, fs.FULL * 0.42),
                       width_ratios=[1.05, 0.74, 1.28])

# ---- (a) periodic-only collapse exponent vs energy (locked WentzelVI, seeded) ----
# energy on a true log axis; one consistent solid marker (fill no longer encodes E).
ax[0].axhspan(FIT["slope_lo"], FIT["slope_hi"], color=fs.FAINT, alpha=0.55, lw=0,
              zorder=1)
ax[0].axhline(-1.0, color=fs.HERO, lw=1.1, zorder=2)
ENERGIES = [200, 500, 1000]
for E in ENERGIES:
    s, ci = periodic_slope(E)
    ax[0].errorbar(E, s, yerr=[[ci], [ci]], fmt="none", ecolor=fs.HERO,
                   elinewidth=0.9, capsize=2.6, capthick=0.8, zorder=4)
    ax[0].plot(E, s, "o", ms=6.0, mfc=fs.HERO, mec=fs.HERO, mew=1.0, zorder=6)
ax[0].set_xscale("log")
ax[0].set_xlim(165, 1330)
# at y ~ -1.02 only the 200 and 1000 MeV bars exist, so the corridor between
# them is label-safe at any plausible text width
ax[0].text(230, -1.012, r"derived $-1$", color=fs.HERO, fontsize=9,
           ha="left", va="top")
# above every bar top (-0.829); the leader ties it to the CI band it names
ax[0].annotate(r"all-topology fit", xy=(295, -0.884), xytext=(196, -0.818),
               fontsize=9, color=fs.MUTE, ha="left", va="bottom",
               arrowprops=dict(arrowstyle="-", color=fs.MUTE, lw=0.6,
                               shrinkA=1, shrinkB=0))
ax[0].set_xticks(ENERGIES)
ax[0].set_xticklabels(["200", "500", "1000"])
ax[0].xaxis.set_minor_locator(NullLocator())
ax[0].set_xlabel(r"proton energy [\si{MeV}]")
ax[0].set_ylabel(r"collapse exponent")
ax[0].set_ylim(-1.15, -0.78)
ax[0].set_yticks([-1.1, -1.0, -0.9, -0.8])
fs.despine(ax[0]); fs.panel(ax[0], "a", dy=1.06)

# ---- (b) foam-scale gamma2 under both MSC models: lollipop (length = gamma2) ----
# model encoded as in figstyle: WentzelVI solid stem + filled dot, Urban dashed + open.
g_w, g_u = E5["foam"]["locked_gamma2_g4"], E5["foam"]["measured_gamma2_alt"]
ax[1].hlines(1, 0, g_w, color=fs.HERO, lw=1.8, zorder=3)
ax[1].plot(g_w, 1, "o", ms=8.5, mfc=fs.HERO, mec=fs.HERO, zorder=4)
ax[1].hlines(0, 0, g_u, color=fs.HERO, lw=1.8, ls=(0, (3.0, 1.6)), zorder=3)
ax[1].plot(g_u, 0, "o", ms=8.5, mfc="white", mec=fs.HERO, mew=1.4, zorder=4)
ax[1].axvline(0, color=fs.MUTE, lw=0.8, zorder=2)
for y, v in ((1, g_w), (0, g_u)):
    ax[1].text(v + 0.30, y, f"{v:.2f}", ha="left", va="center", fontsize=9,
               color=fs.HERO)
# the homogeneous reference (gamma2 = 0) makes explicit that both models sit far
# above it; horizontal at the line's foot -- the rotated form crossed the Urban stem
ax[1].text(0.07, -0.40, r"homogeneous $\gamma_2\!=\!0$", ha="left",
           va="center", fontsize=7.6, color=fs.MUTE)
ax[1].text(0.09, 1.62, r"\SI{0.2}{mm} cell", ha="left", va="top", fontsize=9,
           color=fs.MUTE)
ax[1].set_yticks([1, 0])
ax[1].set_yticklabels(["WentzelVI", "Urban"], fontsize=9)
ax[1].set_xlabel(r"foam-scale $\gamma_2$")
ax[1].set_xlim(0, 2.55); ax[1].set_ylim(-0.62, 1.75)
ax[1].set_xticks([0, 1, 2])
fs.despine(ax[1]); fs.panel(ax[1], "b", dy=1.06)

# ---- (c) print-realism tornado with cross-config whiskers ----
CFGS = ("rectilinear_f40", "gyroid_f40", "voronoi_f40")
pert = {c: E4["configs"][c]["perturbed"] for c in CFGS}
ROWS = [("dimensional tolerance", ("tolerance_under", "tolerance_over"), True),
        ("roughness / layers", ("roughness_layers",), False),
        ("microporosity", ("microporosity",), False),
        ("infill variation", ("infill_var",), False)]


def row_stats(keys):
    anchor = [pert["rectilinear_f40"][k]["dDelta_kappa4_pct"] for k in keys]
    allv = [pert[c][k]["dDelta_kappa4_pct"] for c in CFGS for k in keys]
    return anchor, min(allv), max(allv)


rows = sorted(ROWS, key=lambda r: -max(abs(v) for v in row_stats(r[1])[1:3]))
ax[2].axvspan(-10, 10, color=fs.FAINT, alpha=0.4, lw=0, zorder=1)
ax[2].axvline(0, color=fs.MUTE, lw=0.8, zorder=2)
for yi, (label, keys, is_tol) in zip(np.arange(len(rows))[::-1], rows):
    anchor, lo, hi = row_stats(keys)
    col = fs.COLORS["rectilinear"] if is_tol else fs.MUTE
    # min--max across the three configs = one faint rounded band (no caps to
    # misread as dashes); anchor value(s) = solid dot(s) on top.
    ax[2].plot([lo, hi], [yi, yi], "-", color=col, lw=5.0, alpha=0.28,
               solid_capstyle="round", zorder=3)
    for v in anchor:
        ax[2].plot(v, yi, "o", color=col, ms=6.0, mec="white", mew=0.9, zorder=5)
ax[2].set_yticks(np.arange(len(rows))[::-1])
ax[2].set_yticklabels([r[0] for r in rows], fontsize=9)
ax[2].set_ylim(-0.6, len(rows) - 0.4)
ax[2].text(0, len(rows) - 0.42, r"$\pm10\%$", ha="center", va="bottom",
           fontsize=9, color=fs.MUTE)
ax[2].set_xlabel(r"$\Delta\kappa_4$ shift [\%]")
ax[2].set_xlim(-20.5, 20.5)
ax[2].set_xticks([-20, -10, 0, 10, 20])
fs.despine(ax[2]); fs.panel(ax[2], "c", dy=1.06)

fs.save(fig, "fig_systematics")
