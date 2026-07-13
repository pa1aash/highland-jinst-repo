#!/usr/bin/env python3
"""Selected model and fabrication robustness checks.

This figure deliberately separates three different objects that were previously
mixed into a generic "systematics budget":

  (a) scenario/configuration ranges of the *absolute* deconvolved Delta kappa_4
      response, all on one percentage scale.  Horizontal spans are min--max
      ranges, never statistical confidence intervals.  The two actual Geant4
      tolerance spot checks are overlaid as distinct diamonds.
  (b) matched four-configuration periodic-subset collapse slopes under the locked
      WentzelVI and alternative Urban MSC models.  Both models are recomputed from
      the same rows in e5_msc_systematic.json; error bars are honest two-sided 95%
      Student-t OLS intervals (n=4, two residual degrees of freedom).
  (c) the directly simulated foam-scale excess kurtosis at the 0.2 mm rectilinear
      cell under the two MSC models.

Reads data/analysis/{e4_print_realism,e4_validate,e5_msc_systematic}.json.
"""
from __future__ import annotations

import re

import numpy as np
from scipy.stats import t as student_t

import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt


E4 = fs.load("e4_print_realism.json")
E4V = fs.load("e4_validate.json")
E5 = fs.load("e5_msc_systematic.json")

MSC = "#6f4c8b"          # model-change stress test (distinct from topology colours)
FAB = "#a76519"          # fabrication scenarios
CHECK = fs.HERO           # direct Geant4 spot checks
MATCHED = {
    "rectilinear_f40",
    "gyroid_f20",
    "gyroid_f40",
    "schwarzp_f40",
}
L_MM = 10.0


def minmax(values):
    values = np.asarray(values, float)
    return float(np.min(values)), float(np.max(values))


def print_range(*keys):
    """Min--max ray-traced Delta-kappa4 shift across all f=0.40 E4 fields."""
    vals = []
    for cfg in E4["subset"]:
        pert = E4["configs"][cfg]["perturbed"]
        vals.extend(pert[key]["dDelta_kappa4_pct"] for key in keys)
    return minmax(vals)


def msc_range(voronoi):
    """Min--max Urban-vs-locked shift across the requested E5 topology class."""
    vals = []
    for rows in E5["collapse"]["energies"].values():
        for row in rows:
            is_voronoi = row["config"].startswith("voronoi_")
            if is_voronoi == voronoi:
                vals.append(row["shift_pct"])
    return minmax(vals)


def fill_from_config(config):
    match = re.search(r"_f(\d+)$", config)
    if not match:
        raise ValueError(f"cannot parse fill fraction from {config}")
    return int(match.group(1)) / 100.0


def matched_periodic_slope(energy, model):
    """OLS slope and 95% Student-t interval for the same four E5 configurations.

    The ordinate is the normalized collapse variable
      C = Delta kappa4 / [3 a_eff^2 f(1-f) L^2].
    The common a_eff factor does not affect a per-energy slope, but retaining it
    here makes the calculation identical to the plotted collapse definition.
    """
    rows = [
        row for row in E5["collapse"]["energies"][str(energy)]
        if row["config"] in MATCHED
    ]
    if {row["config"] for row in rows} != MATCHED:
        missing = MATCHED - {row["config"] for row in rows}
        raise ValueError(f"E={energy}: missing matched E5 configurations: {missing}")

    a_eff = float(E5["energies"][str(energy)][f"a_eff_{model}"])
    x, y = [], []
    for row in rows:
        f = fill_from_config(row["config"])
        dk4 = float(row[f"dk4_{model}"])
        C = dk4 / (3.0 * a_eff**2 * f * (1.0 - f) * L_MM**2)
        x.append(np.log(float(row["N_eff"])))
        y.append(np.log(C))

    x = np.asarray(x)
    y = np.asarray(y)
    A = np.column_stack([x, np.ones_like(x)])
    slope, intercept = np.linalg.lstsq(A, y, rcond=None)[0]
    residual = y - (slope * x + intercept)
    dof = len(x) - 2
    slope_se = np.sqrt(
        np.sum(residual**2) / dof / np.sum((x - np.mean(x)) ** 2)
    )
    half_width = student_t.ppf(0.975, dof) * slope_se
    return float(slope), float(slope - half_width), float(slope + half_width), len(x)


def main():
    # A spanning forest plot above two compact evidence panels keeps every label at
    # its true publication size and gives the long common percentage scale room.
    # figstyle enables constrained layout globally; this mosaic has deliberately
    # asymmetric margins, so suppress it only while constructing this figure.
    with plt.rc_context({"figure.constrained_layout.use": False}):
        fig = plt.figure(figsize=(fs.FULL, fs.FULL * 0.73))
    gs = fig.add_gridspec(
        2, 2, height_ratios=(1.18, 1.0), width_ratios=(1.18, 0.82),
    )
    axA = fig.add_subplot(gs[0, :])
    axB = fig.add_subplot(gs[1, 0])
    axC = fig.add_subplot(gs[1, 1])

    # ------------------------------------------------------------------ panel a
    # All horizontal objects below are scenario/configuration ranges.  No cap or
    # error-bar glyph is used, so they cannot be mistaken for statistical CIs.
    forest = [
        ("Urban MSC: Voronoi", *msc_range(voronoi=True), MSC),
        ("Urban MSC: periodic", *msc_range(voronoi=False), MSC),
        ("wall tolerance (ray trace)", *print_range("tolerance_under", "tolerance_over"), FAB),
        ("roughness / layers", *print_range("roughness_layers"), FAB),
        ("microporosity", *print_range("microporosity"), FAB),
        ("infill variation", *print_range("infill_var"), FAB),
    ]
    ypos = np.arange(len(forest))[::-1]
    for y, (label, lo, hi, colour) in zip(ypos, forest):
        axA.plot(
            [lo, hi], [y, y], color=colour, lw=6.0, alpha=0.32,
            solid_capstyle="round", zorder=3,
        )

    # The only direct G4 fabrication checks: rectilinear f=0.40, 200 MeV,
    # tolerance under/over.  They sit on the corresponding ray-trace scenario row.
    tol_y = ypos[2]
    g4_tol = [
        E4V["artifacts"]["tolerance_under"]["meas_dk4_shift_pct"],
        E4V["artifacts"]["tolerance_over"]["meas_dk4_shift_pct"],
    ]
    axA.plot(
        g4_tol, [tol_y, tol_y], "D", ms=6.3, mfc="white", mec=CHECK,
        mew=1.2, ls="", zorder=5,
    )

    axA.axvline(0.0, color=fs.HERO, lw=0.9, zorder=1)
    axA.axhline(3.5, color=fs.FAINT, lw=0.7, zorder=1)
    axA.set_yticks(ypos)
    axA.set_yticklabels([row[0] for row in forest], fontsize=8.7)
    axA.set_xlim(-75, 20)
    axA.set_xticks([-75, -50, -25, 0, 20])
    axA.set_xlabel(r"fractional change in deconvolved $\Delta\kappa_4$ [\%]")
    axA.text(
        0.995, 0.965, "horizontal spans: min--max, not confidence intervals",
        transform=axA.transAxes, ha="right", va="top", fontsize=8.5,
        color=fs.MUTE, bbox=dict(facecolor="white", edgecolor="none", pad=0.4),
    )
    axA.text(np.mean(g4_tol), tol_y + 0.31, "Geant4", fontsize=8.5,
             color=CHECK, ha="center", va="bottom",
             bbox=dict(facecolor="white", edgecolor="none", pad=0.3))
    fs.despine(axA)
    fs.panel_title(axA, "a", r"Absolute $\Delta\kappa_4$ response on one scale")

    # ------------------------------------------------------------------ panel b
    # Same four periodic configurations under both models at each energy.  With
    # n=4, the honest t intervals are necessarily broad; that is part of the result.
    energies = (200, 500)
    xbase = np.arange(len(energies), dtype=float)
    encodings = {
        "locked": dict(label="WentzelVI", offset=-0.11, marker="o", colour=fs.HERO,
                       mfc=fs.HERO),
        "alt": dict(label="Urban", offset=0.11, marker="s", colour=MSC, mfc="white"),
    }
    slope_record = {}
    for model, style in encodings.items():
        vals = [matched_periodic_slope(E, model) for E in energies]
        slope_record[model] = vals
        centre = np.array([v[0] for v in vals])
        lower = np.array([v[1] for v in vals])
        upper = np.array([v[2] for v in vals])
        axB.errorbar(
            xbase + style["offset"], centre,
            yerr=[centre - lower, upper - centre],
            fmt=style["marker"], ms=6.2, mfc=style["mfc"],
            mec=style["colour"], mew=1.2, ecolor=style["colour"],
            elinewidth=1.0, capsize=3.0, capthick=0.9, ls="", zorder=4,
            label=style["label"],
        )

    axB.axhline(-1.0, color=fs.MUTE, lw=1.0, ls=(0, (4, 3)), zorder=1)
    axB.text(0.50, -0.955, r"derived $-1$", fontsize=8.5, color=fs.MUTE,
             ha="center", va="bottom")
    axB.set_xlim(-0.42, 1.42)
    axB.set_ylim(-1.82, -0.20)
    axB.set_xticks(xbase)
    axB.set_xticklabels(["200", "500"])
    axB.set_yticks([-1.8, -1.4, -1.0, -0.6, -0.2])
    axB.set_xlabel(r"proton energy [\si{MeV}]")
    axB.set_ylabel(r"collapse exponent")
    axB.legend(
        loc="upper center", bbox_to_anchor=(0.5, 1.00), ncol=2,
        fontsize=8.5, frameon=False,
        handletextpad=0.4, columnspacing=1.0, borderaxespad=0.25,
    )
    fs.despine(axB)
    fs.panel_title(axB, "b", "Matched periodic-subset scaling")

    # ------------------------------------------------------------------ panel c
    # Reuse the locked/Urban marker and line encodings from panel b.
    gamma_locked = float(E5["foam"]["locked_gamma2_g4"])
    gamma_urban = float(E5["foam"]["measured_gamma2_alt"])
    foam_rows = [
        (1, gamma_locked, encodings["locked"], "WentzelVI"),
        (0, gamma_urban, encodings["alt"], "Urban"),
    ]
    for y, value, style, _ in foam_rows:
        line_style = "-" if style["label"] == "WentzelVI" else (0, (3, 2))
        axC.plot([0, value], [y, y], color=style["colour"], lw=1.8,
                 ls=line_style, zorder=2)
        axC.plot(
            value, y, marker=style["marker"], ms=7.2, mfc=style["mfc"],
            mec=style["colour"], mew=1.2, ls="", zorder=4,
        )
        axC.text(value + 0.10, y, f"{value:.2f}", fontsize=9.0,
                 color=style["colour"], ha="left", va="center")

    axC.axvline(0.0, color=fs.MUTE, lw=0.8, zorder=1)
    axC.set_xlim(-0.05, 2.35)
    axC.set_ylim(-0.65, 1.55)
    axC.set_xticks([0, 1, 2])
    axC.set_yticks([1, 0])
    axC.set_yticklabels(["WentzelVI", "Urban"], fontsize=8.7)
    axC.set_xlabel(r"foam-scale excess kurtosis $\gamma_2$")
    axC.text(
        0.03, -0.48, r"homogeneous: $\gamma_2=0$", fontsize=8.5,
        color=fs.MUTE, ha="left", va="center",
    )
    fs.despine(axC)
    fs.panel_title(axC, "c", "Foam-scale shape")

    fig.subplots_adjust(left=0.235, right=0.985, bottom=0.13, top=0.93,
                        hspace=0.68, wspace=0.42)
    fs.save(fig, "fig_systematics")
    return slope_record


if __name__ == "__main__":
    main()
