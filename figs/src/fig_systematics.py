#!/usr/bin/env python3
"""fig_systematics.py -- the S7 systematics budget, three clean equal-width panels.
(a) E3 affordability: deconvolved-Delta_kappa4 CI vs protons (+ beam-time at the verified pCT
    1-MHz flux), targets at 30/20/10%. (b) E4 print-realism: per-artifact Delta_kappa4 shift,
    dimensional tolerance dominant, +/-10% band. (c) E5 MSC: PERIODIC-only collapse exponent
    -1.00 at both energies under both physics lists; foam gamma2 1.97->0.90 inset.
Science unchanged. Reads e3/e4/e5 + e2_results*.json.
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

E3 = fs.load("e3_affordability.json")
E4 = fs.load("e4_print_realism.json")
E5 = fs.load("e5_msc_systematic.json")


def periodic_slope(fn):
    J = fs.load(fn)
    aE = {int(k): v for k, v in J["a_eff_of_E"].items()}
    rows = [r for r in J["rows"] if r["topology"] in ("rectilinear", "schwarzp", "gyroid")
            and not r["thin"] and r["dk4"] > 0]
    x = np.log(np.array([r["N_eff"] for r in rows]))
    y = np.log(np.array([r["dk4"] / (3 * aE[r["E"]] ** 2 * r["f_built"] * (1 - r["f_built"]) * 100.0)
                         for r in rows]))
    A = np.vstack([x, np.ones_like(x)]).T
    coef = np.linalg.lstsq(A, y, rcond=None)[0]
    mse = np.sum((y - A @ coef) ** 2) / max(1, len(x) - 2)
    return float(coef[0]), float(1.96 * np.sqrt(mse / np.sum((x - x.mean()) ** 2)))


fig, ax = plt.subplots(1, 3, figsize=(fs.DOUBLE, fs.DOUBLE * 0.34))

# (a) E3 affordability
flux = E3["flux_Hz"]
Ng = np.logspace(5, 8.5, 60)
for c in [c for c in E3["configs"] if c["E"] == 200]:
    cif = c["cif_dk4"] * np.sqrt(c["n_protons_measured"] / Ng)
    ax[0].plot(Ng, cif * 100, "-", lw=1.3, color=fs.COLORS[c["topology"]])
    ax[0].text(Ng[-1], cif[-1] * 100, f" {c['topology'][:4]}", fontsize=5.6,
               color=fs.COLORS[c["topology"]], va="center")
for p in (30, 20, 10):
    ax[0].axhline(p, color=fs.FAINT, lw=0.5, ls=":")
    ax[0].text(1.2e5, p * 1.04, rf"{p}\%", fontsize=5.8, color=fs.MUTE)
ax[0].set_xscale("log"); ax[0].set_yscale("log")
ax[0].set_xlabel(r"protons")
ax[0].set_ylabel(r"$\Delta\kappa_4$ CI [\%]")
sx = ax[0].secondary_xaxis("top", functions=(lambda n: n / flux, lambda t: t * flux))
sx.set_xlabel(r"beam-time @ \SI{1}{MHz} [s]", fontsize=6.6)
fs.despine(ax[0]); fs.panel(ax[0], "a", dy=1.20)

# (b) E4 print-realism -- clean horizontal stems
pert = E4["configs"]["rectilinear_f40"]["perturbed"]
keys = ["tolerance_under", "tolerance_over", "roughness_layers", "microporosity", "infill_var"]
lab = {"tolerance_under": "tol.\\,(under)", "tolerance_over": "tol.\\,(over)",
       "roughness_layers": "roughness", "microporosity": "micropor.", "infill_var": "infill var."}
vals = [pert[k]["dDelta_kappa4_pct"] for k in keys]
y = np.arange(len(keys))[::-1]
ax[1].axvspan(-10, 10, color=fs.FAINT, alpha=0.4, lw=0)
ax[1].axvline(0, color=fs.MUTE, lw=0.6)
for yi, k, v in zip(y, keys, vals):
    col = fs.COLORS["rectilinear"] if "tolerance" in k else fs.MUTE
    ax[1].plot([0, v], [yi, yi], "-", color=col, lw=1.2)
    ax[1].plot(v, yi, "o", color=col, ms=4, mec="white", mew=0.4)
ax[1].set_yticks(y); ax[1].set_yticklabels([lab[k] for k in keys], fontsize=6.4)
ax[1].set_xlabel(r"$\Delta\kappa_4$ shift [\%] (rect $f40$)")
ax[1].set_xlim(-22, 18)
fs.despine(ax[1]); fs.panel(ax[1], "b", dy=1.20)

# (c) E5 MSC -- periodic-only exponents
pts = [("200 loc", "e2_results_200.json", fs.PHYS["WentzelVI"]),
       ("200 Urb", "e2_results_e5opt3_200.json", fs.PHYS["Urban"]),
       ("500 loc", "e2_results.json", fs.PHYS["WentzelVI"]),
       ("500 Urb", "e2_results_e5opt3_500.json", fs.PHYS["Urban"])]
ax[2].axhspan(-1.052, -0.914, color=fs.FAINT, alpha=0.45, lw=0)
ax[2].axhline(-1.0, color=fs.HERO, lw=0.7)
for i, (l, fn, c) in enumerate(pts):
    s, ci = periodic_slope(fn)
    ax[2].errorbar(i, s, yerr=[[ci], [ci]], fmt="o", color=c, ms=4, capsize=1.8,
                   elinewidth=0.6, capthick=0.5, mec="white", mew=0.4)
ax[2].set_xticks(range(4)); ax[2].set_xticklabels([p[0] for p in pts], fontsize=6.0, rotation=18)
ax[2].set_ylabel(r"periodic exponent")
ax[2].set_ylim(-1.5, -0.5); ax[2].set_xlim(-0.5, 3.5)
ax[2].text(0.5, 0.06, r"derived $-1$", transform=ax[2].transAxes, ha="center", fontsize=6.0, color=fs.MUTE)
fs.despine(ax[2]); fs.panel(ax[2], "c", dy=1.20)
# foam gamma2 inset (given real room, lower-right whitespace)
axin = ax[2].inset_axes([0.60, 0.62, 0.36, 0.34])
axin.bar([0, 1], [E5["foam"]["locked_gamma2_g4"], E5["foam"]["measured_gamma2_alt"]],
         color=[fs.PHYS["WentzelVI"], fs.PHYS["Urban"]], width=0.62)
axin.axhline(0, color=fs.MUTE, lw=0.5)
axin.set_xticks([0, 1]); axin.set_xticklabels(["WVI", "Urb"], fontsize=5.4)
axin.set_title(r"foam $\gamma_2$", fontsize=5.8); axin.tick_params(labelsize=5.2)
for s in ("top", "right"):
    axin.spines[s].set_visible(False)
fs.save(fig, "fig_systematics")
