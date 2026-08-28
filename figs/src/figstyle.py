"""figstyle.py -- publication figure design system (v5, JINST).

Single source of truth for the figure set. Renders through matplotlib's PGF/LaTeX
backend so text and math are typeset in the SAME font family as the JINST body
(newtx / Times, matching jinstpub.sty) via pdflatex.

Rules encoded here (used by every figure script):

  - AXES FRAME follows the HEP convention (mplhep's ATLAS/CMS sheets, i.e. the
    house style of every LHC collaboration): a closed four-spine box, ticks
    pointing INWARD on all four sides, minor ticks on.  The v4 open-frame,
    ticks-outward look was a data-journalism idiom and read as foreign in a
    detector journal.  ``despine`` is gone; there is nothing to strip.

  - COLOUR is the Petroff colour-vision-deficiency-safe sequence (Petroff 2021,
    arXiv:2107.02270), as shipped by mplhep.  One fixed hue + marker per
    topology, paper-wide:
      rectilinear = red circle, Schwarz-P = purple square, gyroid = blue
      triangle, Voronoi = orange inverted triangle, diamond = grey thin diamond.
    Purple is now part of the system, so no figure has to invent an off-palette
    hue for a sixth series.

  - FONT stays newtx/Times, deliberately NOT mplhep's sans-serif.  mplhep is sans
    because ROOT is; a JINST article is set in Times and the figures should match
    the body text they sit in.  This is the one place the HEP sheet is not
    followed, and it is followed on purpose.

  - Figures are BUILT AT THEIR DISPLAY WIDTH so fonts render at true point size.
    JINST text width = 0.72 * A4 = 151.2 mm = 5.95 in (FULL). Figures shown at
    0.78\\linewidth use W078, at 0.62\\linewidth use W062.

  - Energy encoded by marker fill: 200 MeV open, 500 MeV half-filled (bottom),
    1000 MeV filled.  Use estyle(E, color).

  - Physics-list variants by marker EDGE STYLE, never by hue: WentzelVI solid
    edge, Urban dashed edge.  Use phys_scatter(ax, ...).

  - All text >= 8.5 pt at final size.  ``save`` enforces this invariant.

  - ANNOTATION DOCTRINE (strict).  The caption is the only prose.  On the canvas:
    axis labels, tick labels, ONE legend, and a bare bold panel letter.  Nothing
    else.  No sentences, no leader lines, no callout arrows, no restating of a
    number the caption already gives, no descriptive panel headers.  If a reader
    needs a fact to parse the panel, it goes in the caption, not the axes.

  - Colour is never the only encoding: topology curves also carry fixed dash
    patterns and fixed marker shapes, so the set survives greyscale printing.

  - save() writes the vector PDF (paper) and a 300-dpi PNG preview under
    figs/preview/ (for review).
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
PREVIEW = os.path.join(FIGS, "preview")

# ---- print geometry (inches): JINST text width and the used display fractions ----
FULL = 5.95           # \linewidth  (0.72 * A4 width = 151.2 mm)
W078 = 0.78 * FULL    # figures shown at width=0.78\linewidth
W062 = 0.62 * FULL    # figures shown at width=0.62\linewidth
GOLDEN = 0.618
# legacy aliases (older scripts)
HALF = W062
SINGLE, ONEHALF, DOUBLE = W062, W078, FULL

# ---- Petroff CVD-safe sequence (arXiv:2107.02270), one hue per topology ----
PETROFF = ["#5790fc", "#f89c20", "#e42536", "#964a8b", "#9c9ca1", "#7a21dd"]
COLORS = {
    "rectilinear": "#e42536",   # red
    "schwarzp":    "#964a8b",   # purple
    "gyroid":      "#5790fc",   # blue
    "voronoi":     "#f89c20",   # orange
    "diamond":     "#9c9ca1",   # grey (recedes)
}
MARKERS = {"rectilinear": "o", "schwarzp": "s", "gyroid": "^",
           "voronoi": "v", "diamond": "d"}
LINESTYLES = {
    "rectilinear": "-",
    "schwarzp": (0, (5.0, 2.0)),
    "gyroid": (0, (4.0, 1.6, 1.2, 1.6)),
    "voronoi": (0, (1.3, 1.5)),
    "diamond": (0, (7.0, 2.2)),
}
TOPO_LABEL = {"rectilinear": "rectilinear", "schwarzp": "Schwarz-P",
              "gyroid": "gyroid", "voronoi": "Voronoi", "diamond": "diamond"}

HERO = "#1a1a1a"        # the key (derived) line
MUTE = "#7a7a7a"        # supporting / recessed
FAINT = "#c9c9c9"
FOAM = "#f2e2bd"        # detector-foam + print pore band fill
FOAM_EDGE = "#8f6d1d"
FOAM_BAND = (0.10, 0.50)  # mm
SOLID_C, VOID_C = "#3a3f4a", "#eef1f5"   # geometry slices: solid phase / void

# physics-list EDGE styles (not colours): WentzelVI solid, Urban dashed
PHYS_EDGE = {"WentzelVI": "solid", "Urban": (0, (2.0, 1.2))}

# ---- shared line weights / marker+error-bar sizes (single source of truth) ----
# Every figure pulls these; do not hardcode weights/sizes per figure.
LW_DATA = 1.6          # primary data lines and curves (the focal result heaviest)
LW_FIT = 1.1           # secondary fit / prediction lines (drawn dashed, subordinate)
LW_REF = 0.9           # reference lines (y=x, unity, zero) -- thin, grey, behind data
LW_SPINE = 0.7
MS = 5.2               # standard data-marker size
MS_SMALL = 4.4
REF = MUTE             # colour for reference lines and guides
BAND = FAINT           # colour for reference/uncertainty bands (drawn faint, behind)
DASH_FIT = (0, (5, 2.6))   # dash pattern for subordinate fit lines
MIN_FONT_PT = 8.5


def ebar(color):
    """Consistent thin error-bar kwargs in the series colour."""
    return dict(ecolor=color, elinewidth=0.9, capsize=2.0, capthick=0.8)


def estyle(E, color):
    """Marker style kwargs encoding energy by fill: 200 open / 500 half / 1000 full."""
    E = int(E)
    if E == 200:
        return dict(mfc="white", mec=color)
    if E == 500:
        return dict(mfc=color, mfcalt="white", fillstyle="bottom", mec=color)
    return dict(mfc=color, mec=color)   # 1000


def phys_scatter(ax, x, y, color, phys, marker="o", size=34, zorder=5, filled=True):
    """Scatter with the physics list encoded in the marker EDGE style."""
    return ax.scatter(x, y, s=size, marker=marker,
                      facecolor=(color if filled else "white"),
                      edgecolor=(HERO if filled else color),
                      linestyle=PHYS_EDGE[phys], linewidth=1.1, zorder=zorder)


def set_style():
    """HEP-convention rcParams: closed box, inward ticks all round, minor ticks on.

    Tick lengths are mplhep's CMS values (major 12 / minor 6 at font.size 26)
    rescaled to this figure set's 10 pt body, which lands at major 4.0 / minor 2.2.
    """
    plt.rcParams.update({
        "pgf.texsystem": "pdflatex",
        "text.usetex": True,
        "font.family": "serif",
        "pgf.rcfonts": False,
        # siunitx's default \micro is \textmu, which has no T1/newtx glyph: LaTeX
        # silently substitutes Computer Modern Sans at the nearest available size
        # (an 8 pt sans mu inside 8.5/10 pt Times).  Redeclaring the prefix to the
        # newtx upright mu keeps every micro sign in the body font at the body size.
        "pgf.preamble": r"\usepackage{newtxtext}\usepackage{newtxmath}"
                        r"\usepackage[T1]{fontenc}"
                        r"\usepackage{siunitx}"
                        r"\DeclareSIPrefix{\micro}{\ensuremath{\upmu}}{-6}",
        "font.size": 10,
        "axes.labelsize": 10, "axes.titlesize": 10,
        "xtick.labelsize": 9, "ytick.labelsize": 9,
        "legend.fontsize": 9, "legend.frameon": False,
        "legend.handlelength": 1.5, "legend.handletextpad": 0.5,
        "legend.labelspacing": 0.35, "legend.borderaxespad": 0.5,
        "axes.linewidth": LW_SPINE,
        "axes.unicode_minus": False,
        "lines.linewidth": LW_DATA, "lines.markersize": MS,
        # --- HEP frame: inward ticks on all four sides, minor ticks visible ---
        "xtick.direction": "in", "ytick.direction": "in",
        "xtick.top": True, "ytick.right": True,
        "xtick.major.top": True, "xtick.major.bottom": True,
        "xtick.minor.top": True, "xtick.minor.bottom": True,
        "ytick.major.left": True, "ytick.major.right": True,
        "ytick.minor.left": True, "ytick.minor.right": True,
        "xtick.minor.visible": True, "ytick.minor.visible": True,
        "xtick.major.size": 4.0, "ytick.major.size": 4.0,
        "xtick.minor.size": 2.2, "ytick.minor.size": 2.2,
        "xtick.major.width": 0.7, "ytick.major.width": 0.7,
        "xtick.minor.width": 0.6, "ytick.minor.width": 0.6,
        "xtick.major.pad": 3.5, "ytick.major.pad": 3.5,
        "axes.grid": False,
        "figure.constrained_layout.use": True,
        "figure.constrained_layout.h_pad": 0.04,
        "figure.constrained_layout.w_pad": 0.04,
        "savefig.dpi": 600, "figure.dpi": 600,
    })


def nominor(ax, axis="both"):
    """Turn minor ticks off on an axis that has no meaningful subdivision.

    Categorical axes (topology slots, discrete energies) get minor ticks from the
    AutoMinorLocator that mean nothing; call this on them.
    """
    from matplotlib.ticker import NullLocator
    if axis in ("x", "both"):
        ax.xaxis.set_minor_locator(NullLocator())
    if axis in ("y", "both"):
        ax.yaxis.set_minor_locator(NullLocator())


def panel(ax, letter, x=0.0, y=1.015):
    """Bare bold panel letter above the top-left of the axes.

    No descriptive header: adjacent JINST/JQSRT work (CMS tracker, Larmier,
    Kiedrowski, Jansen) labels panels with a letter alone and lets the caption
    carry the description.  v4's in-axes headers read as slide styling.
    """
    ax.text(x, y, r"\textbf{(%s)}" % letter, transform=ax.transAxes,
            ha="left", va="bottom", fontsize=10)


def load(name):
    return json.load(open(os.path.join(AOUT, name)))


def loadr(*parts):
    """Load a JSON from results/<parts>."""
    return json.load(open(os.path.join(ROOT, "results", *parts)))


def save(fig, stem):
    # Publication figures are built at their exact display width.  A hard check is
    # preferable to discovering 6--7 pt inset labels only after manuscript assembly.
    import matplotlib.text as mtext
    undersized = []
    for artist in fig.findobj(match=mtext.Text):
        if artist.get_text().strip() and artist.get_visible() and artist.get_fontsize() < MIN_FONT_PT:
            undersized.append((artist.get_text(), artist.get_fontsize()))
    if undersized:
        details = ", ".join(f"{s!r} ({z:g} pt)" for s, z in undersized[:8])
        raise ValueError(f"{stem}: text below {MIN_FONT_PT:g} pt: {details}")
    out = os.path.join(FIGS, stem + ".pdf")
    fig.savefig(out, facecolor="white", transparent=False)
    os.makedirs(PREVIEW, exist_ok=True)
    fig.savefig(os.path.join(PREVIEW, stem + ".png"), dpi=300,
                facecolor="white", transparent=False)
    print("wrote", out)
    return out
