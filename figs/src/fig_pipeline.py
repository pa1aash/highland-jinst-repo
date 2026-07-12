#!/usr/bin/env python3
"""fig_pipeline.py -- the analysis pipeline as a left-to-right flowchart.

Schematic only (no data). One geometry source feeds three flows:
  (top)    Geant4 measurement chain  -> measured Delta_kappa4
  (middle) analytic prediction: chord autocovariance -> Var(t) -> N_eff
  (bottom) transport-aware ray-tracer -> Var(t_act) -> validity boundaries
The measured Delta_kappa4 and the N_eff prediction meet at the collapse test; a
dashed cross-link marks the ray-tracer validation against Geant4 at 2.5/1.0/0.5 mm.
Boxes carry operation + key parameter only. Style matches figstyle (newtx, palette).
"""
from __future__ import annotations
import figstyle as fs

fs.set_style()
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

GEANT = "#2f5d8a"      # Geant4 chain accent (blue, = gyroid hue, reused)
RAY = "#3f7d5b"        # ray-tracer accent (green, = Schwarz-P hue, reused)


def box(ax, cx, cy, w, h, top, bot=None, ec=fs.HERO, tc=fs.HERO, lw=1.1):
    ax.add_patch(FancyBboxPatch(
        (cx - w / 2, cy - h / 2), w, h,
        boxstyle="round,pad=0.0,rounding_size=1.3",
        fc="white", ec=ec, lw=lw, zorder=3, mutation_aspect=0.62))
    if bot is None:
        ax.text(cx, cy, top, ha="center", va="center", fontsize=7.4, color=tc, zorder=4)
    else:
        ax.text(cx, cy + 0.21 * h, top, ha="center", va="center", fontsize=7.4,
                color=tc, zorder=4)
        ax.text(cx, cy - 0.24 * h, bot, ha="center", va="center", fontsize=7.2,
                color=fs.MUTE, zorder=4)


def arrow(ax, p0, p1, color=fs.MUTE, lw=1.2, dashed=False, rad=0.0, two=False):
    ax.add_patch(FancyArrowPatch(
        p0, p1, arrowstyle=("<|-|>" if two else "-|>"), mutation_scale=9,
        color=color, lw=lw, ls=("--" if dashed else "-"),
        connectionstyle=f"arc3,rad={rad}", shrinkA=3, shrinkB=3, zorder=2))


def main():
    fig, ax = plt.subplots(figsize=(fs.FULL, fs.FULL * 0.55))
    ax.set_xlim(0, 102); ax.set_ylim(2, 98); ax.axis("off")

    yT, yM, yB = 85, 50, 15          # top / middle / bottom lanes
    W, H = 15.5, 14

    # ---- geometry source (short box, so the left gap stays open) ----
    box(ax, 8, yM, 13, 20, "Geometry", "analytic field\nor voxel")

    # ---- top lane: Geant4 measurement chain ----
    G = [(25.5, "Geant4 transport", r"\texttt{FTFP\_BERT}+opt4"),
         (43.5, "Per-proton scoring", r"$\theta_x,\theta_y,t_\mathrm{pla}$"),
         (61.5, "Windowed cumulants", r"$W(E)=5\sigma_\mathrm{core}$"),
         (79.5, "Deconvolve floor", r"subtract control")]
    for cx, t, b in G:
        box(ax, cx, yT, W, H, t, b, ec=GEANT)
    for i in range(len(G) - 1):
        arrow(ax, (G[i][0] + W / 2, yT), (G[i + 1][0] - W / 2, yT), color=GEANT)

    # ---- middle lane: analytic N_eff prediction ----
    P = [(27.5, r"Chord autocov.", r"$\Gamma(u)$"),
         (46.5, r"Line-integral", r"$\mathrm{Var}(t)$"),
         (65.5, r"Straight-chord", r"$N_\mathrm{eff}$")]
    for cx, t, b in P:
        box(ax, cx, yM, W, H, t, b, ec=fs.HERO)
    for i in range(len(P) - 1):
        arrow(ax, (P[i][0] + W / 2, yM), (P[i + 1][0] - W / 2, yM), color=fs.HERO)

    # ---- bottom lane: ray-tracer -> boundaries ----
    R = [(25.5, r"Ray-tracer", r"20 steps/cell"),
         (44.5, r"Wandering path", r"$\mathrm{Var}(t_\mathrm{act})$"),
         (63.5, r"Boundaries", r"$c_\mathrm{break},\,c_\mathrm{homog}$")]
    for cx, t, b in R:
        box(ax, cx, yB, W, H, t, b, ec=RAY)
    for i in range(len(R) - 1):
        arrow(ax, (R[i][0] + W / 2, yB), (R[i + 1][0] - W / 2, yB), color=RAY)

    # ---- geometry fans out to the three lanes ----
    arrow(ax, (14.5, yM + 7), (25.5 - W / 2, yT), color=fs.MUTE, rad=-0.18)
    arrow(ax, (14.5, yM), (27.5 - W / 2, yM), color=fs.MUTE)
    arrow(ax, (14.5, yM - 7), (25.5 - W / 2, yB), color=fs.MUTE, rad=0.18)

    # ---- collapse / comparison box (measured meets predicted) ----
    cxC, cyC = 93, 67
    box(ax, cxC, cyC, 15, 15, r"$N_\mathrm{eff}^{-1}$ collapse",
        r"$\Delta\kappa_4=3a^2\mathrm{Var}(t)$", ec=fs.HERO, lw=1.5)
    # measured Delta_kappa4 from the Geant4 chain -> collapse
    arrow(ax, (79.5 + W / 2, yT), (cxC - 6.5, cyC + 4.5), color=GEANT, rad=-0.12)
    # parked in the gap below the Deconvolve box, clear of the blue arc (x ~ 88.7)
    ax.text(84.3, 75.6, r"measured $\Delta\kappa_4$", fontsize=7.4, color=GEANT,
            ha="right", va="bottom")
    # predicted N_eff from the analytic lane -> collapse
    arrow(ax, (65.5 + W / 2, yM), (cxC - 6.8, cyC - 4.5), color=fs.HERO, rad=0.16)
    ax.text(80.8, 51.8, r"prediction", fontsize=7.4, color=fs.HERO,
            ha="center", va="bottom")

    # ---- validation cross-link: ray-tracer vs Geant4 (cells in the caption) ----
    arrow(ax, (18.3, yB + H / 2), (18.3, yT - H / 2), color=RAY, dashed=True,
          two=True, lw=1.0)
    # horizontal link label with an opaque backing that breaks the dashed line
    # (the rotated form cannot fit the 21-unit inter-lane gap without collisions)
    ax.text(23.0, 32.6, "validated vs Geant4", fontsize=7.4, color=RAY,
            ha="center", va="center", zorder=5,
            bbox=dict(facecolor="white", edgecolor="none", pad=1.2))

    fs.save(fig, "fig_pipeline")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
