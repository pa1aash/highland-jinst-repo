#!/usr/bin/env python3
"""fig_systematics.py -- fig 8: the S7 systematics budget (real landed numbers).
(A) E3 affordability: deconvolved-Delta_kappa4 fractional CI vs protons (1/sqrt(N), anchored on
    the measured campaign CI), with 30/20/10% targets + beam-time at the verified pCT 1-MHz flux.
(B) E4 print-realism: per-artifact Delta_kappa4 shift (dominant = dimensional tolerance,
    +/-~10-18%) and the <=10% N_eff collapse-point robustness.
(C) E5 MSC band: periodic collapse exponent -1.00 robust under Urban at both energies; foam-scale
    gamma2 1.97 (WentzelVI) -> 0.90 (Urban), both >> homogeneous 0.
Reads e3_affordability.json, e4_print_realism.json, e2_results*.json, e5_msc_systematic.json.
"""
from __future__ import annotations
import numpy as np
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt

E3 = fs.load("e3_affordability.json")
E4 = fs.load("e4_print_realism.json")
E5 = fs.load("e5_msc_systematic.json")


def periodic_slope(fname):
    """PERIODIC-only (rect/schwarzp/gyroid) collapse OLS slope + analytic 95% CI -- the
    load-bearing, MSC-robust exponent (voronoi is demoted to qualitative-only, S7B/E5a ruling)."""
    J = fs.load(fname)
    aE = {int(k): v for k, v in J["a_eff_of_E"].items()}
    rows = [r for r in J["rows"] if r["topology"] in ("rectilinear", "schwarzp", "gyroid")
            and not r["thin"] and r["dk4"] > 0]
    x = np.log(np.array([r["N_eff"] for r in rows]))
    C = np.array([r["dk4"] / (3 * aE[r["E"]] ** 2 * r["f_built"] * (1 - r["f_built"]) * 100.0)
                  for r in rows])
    y = np.log(C)
    A = np.vstack([x, np.ones_like(x)]).T
    coef = np.linalg.lstsq(A, y, rcond=None)[0]
    yhat = A @ coef
    n = len(x)
    mse = np.sum((y - yhat) ** 2) / max(1, n - 2)
    Sxx = np.sum((x - x.mean()) ** 2)
    return float(coef[0]), float(1.96 * np.sqrt(mse / Sxx))

fig, ax = plt.subplots(1, 3, figsize=(13.6, 4.4))

# ---- (A) E3 affordability ----
flux = E3["flux_Hz"]
reps = [c for c in E3["configs"] if c["E"] == 200]
Ngrid = np.logspace(5, 8.5, 60)
for c in reps:
    cif0, N0 = c["cif_dk4"], c["n_protons_measured"]
    cif = cif0 * np.sqrt(N0 / Ngrid)                     # 1/sqrt(N) moment scaling
    lab = f"{c['topology']} f{int(c['infill']*100)} ($N_\\mathrm{{eff}}${c['N_eff']:.0f})"
    ax[0].plot(Ngrid, cif * 100, lw=1.8,
               color=fs.COLORS[c["topology"]], label=lab)
for p in (0.30, 0.20, 0.10):
    ax[0].axhline(p * 100, color="0.6", lw=0.7, ls=":")
    ax[0].text(1.1e5, p * 100 * 1.03, f"{int(p*100)}%", fontsize=7, color="0.5")
ax[0].set_xscale("log"); ax[0].set_yscale("log")
ax[0].set_xlabel("protons (= beam-time $\\times$ %g MHz)" % (flux / 1e6))
ax[0].set_ylabel(r"deconvolved $\Delta\kappa_4$ fractional CI [%]")
# top axis: beam-time at 1 MHz
secx = ax[0].secondary_xaxis("top", functions=(lambda n: n / flux, lambda t: t * flux))
secx.set_xlabel("beam-time at pCT 1 MHz [s]  (Johnson 2017)", fontsize=8)
ax[0].set_title("(A) E3 affordability: 10% in <10 s (rect/gyroid);\nshape costs $\\sim$10$^3$-10$^4\\times$ the width channel", fontsize=8.5)
ax[0].legend(fontsize=7, loc="lower left")

# ---- (B) E4 print-realism ----
pert = E4["configs"]["rectilinear_f40"]["perturbed"]
labels = {"tolerance_under": "tolerance\n(under)", "tolerance_over": "tolerance\n(over)",
          "roughness_layers": "roughness\n/layers", "microporosity": "micro-\nporosity",
          "infill_var": "infill\nvar."}
keys = ["tolerance_under", "tolerance_over", "roughness_layers", "microporosity", "infill_var"]
vals = [pert[k]["dDelta_kappa4_pct"] for k in keys]
barcol = ["#7a1f1f" if "tolerance" in k else "#4c72b0" for k in keys]
ax[1].bar(range(len(keys)), vals, color=barcol, edgecolor="k", lw=0.4)
ax[1].axhline(0, color="k", lw=0.8)
ax[1].axhspan(-10, 10, color="0.9", zorder=0)
ax[1].set_xticks(range(len(keys))); ax[1].set_xticklabels([labels[k] for k in keys], fontsize=7.5)
ax[1].set_ylabel(r"$\Delta\kappa_4$ shift vs nominal [%] (rect f40)")
dom = E4["dominant_artifact"]
ax[1].set_title(f"(B) E4 print: dimensional tolerance dominant\n"
                f"($\\pm${abs(dom['abs_dk4_shift'])*100:.0f}% on voronoi); "
                "$N_\\mathrm{eff}$ collapse-point $\\leq$10%", fontsize=8.5)
ax[1].text(0.5, 0.93, "Geant4-confirmed (rect: $-4.5/+9.2\\%$)", transform=ax[1].transAxes,
           ha="center", fontsize=7, color="0.3")

# ---- (C) E5 MSC band ----
# PERIODIC-only exponents (load-bearing; voronoi demoted) -- locked vs Urban at 200 & 500
pts = [("200\nlocked", "e2_results_200.json", "#1f77b4"),
       ("200\nUrban", "e2_results_e5opt3_200.json", "#d62728"),
       ("500\nlocked", "e2_results.json", "#1f77b4"),
       ("500\nUrban", "e2_results_e5opt3_500.json", "#d62728")]
ax[2].axhline(-1.0, color="0.4", lw=1.0, ls="-")
ax[2].axhspan(-1.052, -0.914, color="0.9", zorder=0)   # locked combined CI
for i, (lab, fn, c) in enumerate(pts):
    s, ci = periodic_slope(fn)
    ax[2].errorbar(i, s, yerr=[[ci], [ci]], fmt="o", color=c, ms=7, capsize=3, mec="k", mew=0.4)
ax[2].set_xticks(range(4)); ax[2].set_xticklabels([p[0] for p in pts], fontsize=8)
ax[2].set_ylabel("PERIODIC-only collapse exponent")
ax[2].set_ylim(-1.5, -0.5)
ax[2].text(0.5, 0.04, "derived $-1$ (locked CI band); voronoi demoted (qual.)",
           transform=ax[2].transAxes, ha="center", fontsize=6.8, color="0.4")
ax[2].set_title("(C) E5 MSC: periodic exponent $-1.00$ robust\n"
                f"under Urban; foam $\\gamma_2$ {E5['foam']['locked_gamma2_g4']:.2f}$\\to$"
                f"{E5['foam']['measured_gamma2_alt']:.2f} (both $\\gg$0)", fontsize=8.5)
# inset-style foam gamma2 note as a twin mini-bar (upper-right, clear of points + text)
axin = ax[2].inset_axes([0.66, 0.60, 0.30, 0.32])
axin.bar([0, 1], [E5["foam"]["locked_gamma2_g4"], E5["foam"]["measured_gamma2_alt"]],
         color=["#1f77b4", "#d62728"], edgecolor="k", lw=0.4)
axin.axhline(0, color="0.5", lw=0.6)
axin.set_xticks([0, 1]); axin.set_xticklabels(["WVI", "Urb"], fontsize=6)
axin.set_title("foam $\\gamma_2$", fontsize=6.5); axin.tick_params(labelsize=6)

fig.tight_layout()
fs.save(fig, "fig_systematics")
