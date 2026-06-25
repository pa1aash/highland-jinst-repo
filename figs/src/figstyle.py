"""figstyle.py -- LOCKED publication figure design system (S8c).

Single source of truth for the S8 figure set. Renders through matplotlib's PGF/LaTeX
backend so all text + math are typeset in the SAME font as the elsarticle body
(Latin Modern) via pdflatex + lmodern + siunitx. Figures are built at FINAL PRINT
SIZE (never built large and shrunk); fonts embed as Type 1 (no Type 3).

Design system (do not drift between figures):
  - ONE font (LM via pgf); a fixed size ladder (labels 8 / ticks 7 / annot 7 / panel 9).
  - ONE fixed colour per topology, reused in EVERY figure; muted, colourblind- AND
    grayscale-safe; differentiation reinforced by a fixed marker shape per topology.
  - Tufte data-ink: top/right spines off; no gridlines (or one faint axis set); generous
    margins via constrained_layout; direct labelling over legend boxes; prose -> caption.
"""
from __future__ import annotations
import json, os
import matplotlib

matplotlib.use("pgf")
import matplotlib.pyplot as plt  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
AOUT = os.path.join(ROOT, "data", "analysis")
FIGS = os.path.join(ROOT, "figs")

# ---- print geometry (inches) ----
SINGLE = 3.46      # 88 mm single column
ONEHALF = 5.5      # 1.5 column
DOUBLE = 7.10      # 180 mm double column
GOLDEN = 0.618

# ---- ONE fixed colour + marker per topology (muted, CB- & grayscale-safe) ----
COLORS = {
    "rectilinear": "#b23a48",   # muted brick red   (dark)
    "schwarzp":    "#3f7d5b",   # muted green       (mid)
    "gyroid":      "#2f5d8a",   # muted blue        (dark)
    "diamond":     "#9a8aa6",   # muted mauve       (light, recedes)
    "voronoi":     "#c98a2b",   # muted ochre       (light)
}
MARKERS = {"rectilinear": "o", "schwarzp": "s", "gyroid": "^",
           "diamond": "D", "voronoi": "v"}
TOPO_LABEL = {"rectilinear": "rectilinear", "schwarzp": "Schwarz-P",
              "gyroid": "gyroid", "diamond": "diamond", "voronoi": "Voronoi"}

# emphasis / recede / domain accents
HERO = "#1a1a1a"        # the key (derived) line -- near-black, heaviest
MUTE = "#8a8a8a"        # supporting / recessed elements
FAINT = "#bdbdbd"
FOAM = "#e8c27a"        # detector-foam + print pore band fill (soft)
FOAM_EDGE = "#9c7723"
FOAM_BAND = (0.10, 0.50)  # mm, ~100-500 um detector-foam + 3D-print pore band
PHYS = {"WentzelVI": "#2f5d8a", "Urban": "#b23a48"}  # MSC-model contrast


def set_style():
    plt.rcParams.update({
        "pgf.texsystem": "pdflatex",
        "text.usetex": True,
        "font.family": "serif",
        "pgf.rcfonts": False,
        "pgf.preamble": r"\usepackage{lmodern}\usepackage[T1]{fontenc}"
                        r"\usepackage{siunitx}\usepackage{amsmath}",
        "font.size": 8,
        "axes.labelsize": 8, "axes.titlesize": 8,
        "xtick.labelsize": 7, "ytick.labelsize": 7,
        "legend.fontsize": 7, "legend.frameon": False,
        "axes.linewidth": 0.6,
        "lines.linewidth": 1.2, "lines.markersize": 4,
        "xtick.major.width": 0.6, "ytick.major.width": 0.6,
        "xtick.major.size": 2.6, "ytick.major.size": 2.6,
        "xtick.minor.size": 1.5, "ytick.minor.size": 1.5,
        "xtick.direction": "out", "ytick.direction": "out",
        "axes.grid": False,
        "figure.constrained_layout.use": True,
        "figure.constrained_layout.h_pad": 0.03,
        "figure.constrained_layout.w_pad": 0.03,
        "savefig.dpi": 600, "figure.dpi": 600,
    })


def despine(ax, keep=("left", "bottom")):
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(s in keep)
    ax.tick_params(top=False, right=False)


def panel(ax, letter, dx=-0.0, dy=1.02):
    """Bold panel letter just outside the top-left of the axes."""
    ax.text(dx, dy, r"\textbf{(%s)}" % letter, transform=ax.transAxes,
            ha="right", va="bottom", fontsize=9)


def faint_grid(ax, axis="y"):
    ax.grid(True, axis=axis, color=FAINT, lw=0.4, alpha=0.6, zorder=0)
    ax.set_axisbelow(True)


def load(name):
    return json.load(open(os.path.join(AOUT, name)))


def save(fig, stem):
    out = os.path.join(FIGS, stem + ".pdf")
    fig.savefig(out)
    print("wrote", out)
    return out
