#!/usr/bin/env python3
"""Generate figs/src/fig_mechanism.tex -- the Gaussian scale-mixture mechanism figure.

Panel (a) is drawn from a REAL cross-section through the paper's own gyroid field
(geom/topologies.py), not a hand-drawn cartoon.  Three real rays are traced through it
and their solid path lengths are measured, so the picture cannot disagree with the
numbers printed beside it -- which is exactly what the previous hand-drawn version did
(its rays were drawn in the ratio 1 : 1.50 : 2.00 while labelled 2.2 : 5.0 : 9.5).

The three measured chords set (t_i); the weights (w_i) are then chosen so that the
illustration's mean is exactly <t> = fL, keeping the caption's identity true.

Run from figs/src:  python3 make_fig_mechanism.py && pdflatex fig_mechanism.tex
"""
from __future__ import annotations
import json
import os
import re
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "geom"))
import topologies as topo  # noqa: E402

# ---------------------------------------------------------------- geometry ---
# A stochastic Voronoi foam is used rather than a TPMS: at any y-slice the gyroid's
# sheets run PARALLEL to the beam, so a straight ray skims along a sheet boundary
# instead of threading through the medium, which reads badly and makes the solid/void
# alternation ambiguous.  The foam has no beam-aligned texture, so the rays visibly
# cross several distinct ligaments -- which is the point of the figure.
CELL, L, F = 2.5, 10.0, 0.40
XLO, XHI = -1.0, 8.0            # transverse window shown; 9 mm tall -> 10:9 aspect
NX, NZ = 420, 470               # voxel grid of the generated field
SEED = 6046                     # make_campaign_voxels scheme: 6006 + round(100*f)
YSLICE = 330                    # chosen for ray threading, spread and t-contrast

# canvas mapping (TikZ works in mm; S mm of canvas per mm of physical geometry)
X0, Y0, S = 7.0, 15.0, 4.4


def build_slice():
    """One real (x, z) cross-section through a seeded Voronoi foam field."""
    W = XHI - XLO
    rng = np.random.default_rng(SEED)
    chi3, _, fa = topo.voronoi_field(CELL, (W, W, L), F, (NX, NX, NZ), rng)
    gz = (np.arange(NZ) + 0.5) * (L / NZ)
    gx = XLO + (np.arange(NX) + 0.5) * (W / NX)
    print(f"field fill = {fa:.4f} (target {F})")
    return chi3[:, YSLICE, :].astype(np.uint8), gz, gx


def solid_runs(chi_row, dz):
    """Contiguous solid intervals along the beam, in physical mm."""
    runs, a = [], None
    for j, v in enumerate(chi_row):
        if v and a is None:
            a = j
        if (not v) and a is not None:
            runs.append((a * dz, j * dz))
            a = None
    if a is not None:
        runs.append((a * dz, len(chi_row) * dz))
    return runs


fx = lambda z: X0 + S * z                      # noqa: E731
fy = lambda x: Y0 + S * (x - XLO)              # noqa: E731


def solid_polys(chi, gz, gx):
    """Solid phase as closed boundary polygons.

    Adjacent per-column rectangles leave visible anti-aliasing seams inside a filled
    region at print resolution, so the boundary is contoured instead.  The field is
    padded with one voxel of void so every contour closes; the padding maps outside
    the panel rectangle, which is clipped, so the fill still reaches the frame.
    """
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    NXl, NZl = chi.shape
    dxp = (XHI - XLO) / NXl
    dzp = L / NZl
    pad = np.zeros((NXl + 2, NZl + 2), dtype=float)
    pad[1:-1, 1:-1] = chi
    zp = np.concatenate(([gz[0] - dzp], gz, [gz[-1] + dzp]))
    xp = np.concatenate(([gx[0] - dxp], gx, [gx[-1] + dxp]))

    fig = plt.figure()
    cs = plt.contour(zp, xp, pad, levels=[0.5])
    segs = cs.allsegs[0]
    plt.close(fig)

    polys = []
    for sgm in segs:
        v = np.asarray(sgm)
        if len(v) < 4:
            continue
        # drop collinear runs to keep the path compact without changing the shape
        keep = [0]
        for i in range(1, len(v) - 1):
            a, b, c = v[keep[-1]], v[i], v[i + 1]
            cross = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
            if abs(cross) > 1e-7:
                keep.append(i)
        keep.append(len(v) - 1)
        pts = [(fx(v[i][0]), fy(v[i][1])) for i in keep]
        polys.append(" -- ".join(f"({a:.3f},{b:.3f})" for a, b in pts) + " -- cycle")
    return polys


def pick_rays(chi, gz, gx, dz, margin=0.7):
    """Three real rays: well separated in x, well inside the panel, good t-contrast."""
    t = chi.sum(axis=1) * dz
    ok = np.where((gx > XLO + margin) & (gx < XHI - margin))[0]
    tt = t[ok]
    lo, hi = tt.min(), tt.max()
    tg = [lo + 0.06 * (hi - lo), 0.5 * (lo + hi), hi - 0.06 * (hi - lo)]
    rows = [int(ok[int(np.argmin(np.abs(tt - g)))]) for g in tg]
    rows.sort(key=lambda r: t[r])
    return [{"row": r, "x": float(gx[r]), "t": float(t[r]),
             "runs": solid_runs(chi[r], dz)} for r in rows]


def main():
    chi, gz, gx = build_slice()
    dz = L / NZ

    rays = pick_rays(chi, gz, gx, dz)
    tv = np.array([r["t"] for r in rays])

    # weights: w2 fixed, w1/w3 solved so that <t> = fL exactly
    w2 = 0.25          # chosen so the three weights stay distinct at 2 dp
    M = np.array([[1.0, 1.0], [tv[0], tv[2]]])
    w1, w3 = np.linalg.solve(M, np.array([1.0 - w2, F * L - w2 * tv[1]]))
    w = np.array([w1, w2, w3])
    mean = float((w * tv).sum())
    var = float((w * tv ** 2).sum() - mean ** 2)
    assert abs(mean - F * L) < 1e-9, mean
    assert (w > 0).all() and abs(w.sum() - 1) < 1e-12
    assert len({round(x, 2) for x in w}) == 3, w

    strips = solid_polys(chi, gz, gx)

    print(f"slice fill = {chi.mean():.4f}")
    for r, wi in zip(rays, w):
        print(f"  ray x={r['x']:6.3f} mm  t={r['t']:.3f} mm  "
              f"{len(r['runs'])} solid runs  w={wi:.4f}")
    print(f"  ratio 1 : {tv[1]/tv[0]:.3f} : {tv[2]/tv[0]:.3f}")
    print(f"  <t> = {mean:.6f} (fL = {F*L})   Var(t) = {var:.4f}   "
          f"gamma2 = {3*var/mean**2:.4f}")
    print(f"  boundary polygons: {len(strips)}")

    emit(strips, rays, w, tv, mean, var)


TEMPLATE = r"""% fig_mechanism.tex -- Gaussian scale-mixture mechanism.
%
% GENERATED by figs/src/make_fig_mechanism.py -- do not hand-edit the geometry below;
% edit the generator and re-run it.  Panel (a) is a real cross-section through the
% paper's own gyroid field (geom/topologies.py, cell @@CELL@@ mm, f = @@F@@), not a
% drawn cartoon.  The three rays are traced through that field and their solid path
% lengths are MEASURED:
%
%   t = (@@T1@@, @@T2@@, @@T3@@) mm,  w = (@@W1@@, @@W2@@, @@W3@@)
%   <t> = @@MEAN@@ mm = fL exactly;  Var(t) = @@VAR@@;  gamma_2 = @@G2@@
%
% The weights are chosen so the illustration's mean is exactly fL.  Panel (b) is the
% corresponding weighted mixture, so the two panels cannot disagree.
%
% Build from figs/src:
%   pdflatex -interaction=nonstopmode -halt-on-error -output-directory=../ fig_mechanism.tex
\documentclass[tikz]{standalone}
\usepackage[T1]{fontenc}
\usepackage{newtxtext,newtxmath}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\usetikzlibrary{arrows.meta,calc}

\pagecolor{white}

\definecolor{shortc}{HTML}{6E96C0}
\definecolor{mediumc}{HTML}{4A76A6}
\definecolor{longc}{HTML}{243F5C}
\definecolor{hero}{HTML}{1A1A1A}
\definecolor{mute}{HTML}{666C73}
\definecolor{solidfill}{HTML}{C4D0DC}
\definecolor{solidedge}{HTML}{A8B3C0}

\def\tA{@@T1@@}
\def\tB{@@T2@@}
\def\tC{@@T3@@}
\def\wA{@@W1@@}
\def\wB{@@W2@@}
\def\wC{@@W3@@}
\def\tMean{@@MEAN@@}

\newcommand{\figlab}[1]{{\fontsize{9.6}{11.3}\selectfont #1}}
\newcommand{\figsmall}[1]{{\fontsize{9.0}{10.6}\selectfont #1}}

\begin{document}
\begin{tikzpicture}[x=1mm,y=1mm]

% ======================= (a) real cross-section + rays ====================
\node[anchor=base west,text=hero] at (@@ALABX@@,58.6)
  {\fontsize{11.0}{12.6}\selectfont\textbf{(a)}};

% solid phase of a real gyroid slice (clipped to the panel)
\begin{scope}
\clip (@@SX0@@,@@SY0@@) rectangle (@@SX1@@,@@SY1@@);
@@RIBBONS@@
\end{scope}
\draw[hero,line width=0.30mm] (@@SX0@@,@@SY0@@) rectangle (@@SX1@@,@@SY1@@);

@@RAYS@@

% ============================ (b) the mixture =============================
\node[anchor=base west,text=hero] at (@@BLABX@@,58.6)
  {\fontsize{11.0}{12.6}\selectfont\textbf{(b)}};

\begin{axis}[
  name=mainb,at={(@@BX@@mm,@@BY@@mm)},anchor=south west,
  scale only axis,width=@@BW@@mm,height=@@BH@@mm,
  xmin=-10.4,xmax=9.0,ymin=0,ymax=0.245,
  axis lines=box,tick align=inside,xtick pos=both,ytick pos=both,
  line width=0.26mm,axis line style={hero},
  xtick={-5,0,5},ytick=\empty,minor tick num=4,
  tick style={hero,line width=0.25mm},
  tick label style={font=\fontsize{9.3}{10.8}\selectfont},
  xlabel={\fontsize{9.8}{11.5}\selectfont projected kink angle $\theta$},
  ylabel={\fontsize{9.8}{11.5}\selectfont density},
  xlabel style={yshift=0.4mm},ylabel style={yshift=-1.2mm},
  clip=false]
  \addplot[shortc,line width=0.30mm,domain=-9:9,samples=181,smooth]
    {\wA/sqrt(2*pi*\tA)*exp(-x^2/(2*\tA))};
  \addplot[mediumc,line width=0.30mm,domain=-9:9,samples=181,smooth]
    {\wB/sqrt(2*pi*\tB)*exp(-x^2/(2*\tB))};
  \addplot[longc,line width=0.30mm,domain=-9:9,samples=181,smooth]
    {\wC/sqrt(2*pi*\tC)*exp(-x^2/(2*\tC))};
  \addplot[mute,line width=0.34mm,dash pattern=on 1.5mm off 1.0mm,
           domain=-9:9,samples=181,smooth]
    {1/sqrt(2*pi*\tMean)*exp(-x^2/(2*\tMean))};
  \addplot[hero,line width=0.58mm,domain=-9:9,samples=201,smooth]
    {\wA/sqrt(2*pi*\tA)*exp(-x^2/(2*\tA))
     +\wB/sqrt(2*pi*\tB)*exp(-x^2/(2*\tB))
     +\wC/sqrt(2*pi*\tC)*exp(-x^2/(2*\tC))};

  \draw[hero,line width=0.58mm] (axis cs:-10.05,0.236)--(axis cs:-8.35,0.236);
  \node[anchor=west,text=hero,font=\fontsize{9.0}{10.5}\selectfont]
    at (axis cs:-8.15,0.236) {mixture};
  \draw[mute,line width=0.34mm,dash pattern=on 1.5mm off 1.0mm]
    (axis cs:-10.05,0.215)--(axis cs:-8.35,0.215);
  \node[anchor=west,text=mute,font=\fontsize{9.0}{10.5}\selectfont]
    at (axis cs:-8.15,0.215) {equal variance};
  \draw[mediumc,line width=0.30mm] (axis cs:-10.05,0.194)--(axis cs:-8.35,0.194);
  \node[anchor=west,text=mediumc!85!black,font=\fontsize{9.0}{10.5}\selectfont]
    at (axis cs:-8.15,0.194) {components};
\end{axis}

\begin{axis}[
  at={($(mainb.north east)+(-0.6mm,-0.6mm)$)},anchor=north east,
  width=28mm,height=23mm,
  xmin=0,xmax=8.5,ymin=1e-4,ymax=0.30,ymode=log,
  axis background/.style={fill=white},
  axis lines=box,tick align=inside,xtick pos=both,ytick pos=both,
  line width=0.23mm,axis line style={hero},
  xtick={0,4,8},ytick={1e-1,1e-3},
  tick style={hero,line width=0.22mm},
  tick label style={font=\fontsize{9.0}{10.4}\selectfont,fill=white,inner sep=0.5pt}]
  \addplot[mute,line width=0.30mm,dash pattern=on 1.3mm off 0.9mm,
           domain=0:8.5,samples=121,smooth]
    {1/sqrt(2*pi*\tMean)*exp(-x^2/(2*\tMean))};
  \addplot[hero,line width=0.47mm,domain=0:8.5,samples=151,smooth]
    {\wA/sqrt(2*pi*\tA)*exp(-x^2/(2*\tA))
     +\wB/sqrt(2*pi*\tB)*exp(-x^2/(2*\tB))
     +\wC/sqrt(2*pi*\tC)*exp(-x^2/(2*\tC))};
\end{axis}

\end{tikzpicture}
\end{document}
"""


def emit(paths, rays, w, tv, mean, var):
    sx0, sy0 = fx(0.0), fy(XLO)
    sx1, sy1 = fx(L), fy(XHI)
    cols = ["shortc", "mediumc", "longc"]

    # order the rays by t so colour maps monotonically to path length
    order = np.argsort(tv)
    lines = []
    AMPK = 7.9       # amplitude ~ 1/sigma so each exit profile has unit area
    GAP = 1.2        # gap between the panel frame and the exit-Gaussian baseline
    SIGK = 0.85      # exit-Gaussian scale: keeps all three inside the panel
    EXT  = 2.2       # plotted half-extent in sigma
    for rank, i in enumerate(order):
        r = rays[i]
        c = cols[rank]
        y = fy(r["x"])
        lines.append(f"%% ray {rank+1}: x = {r['x']:.3f} mm, t = {r['t']:.3f} mm, "
                     f"{len(r['runs'])} solid runs")
        lines.append(f"\\draw[{c},line width=0.22mm,opacity=0.45] ({sx0:.2f},{y:.2f})--({sx1:.2f},{y:.2f});")
        for a, b in r["runs"]:
            lines.append(f"\\draw[{c},line width=1.15mm,line cap=butt] "
                         f"({fx(a):.3f},{y:.2f})--({fx(b):.3f},{y:.2f});")
        lines.append(f"\\draw[{c},line width=0.42mm,-{{Stealth[length=1.6mm,width=1.4mm]}}] "
                     f"({sx0-5.0:.2f},{y:.2f})--({sx0-0.6:.2f},{y:.2f});")
        # conditional Gaussian at exit, width proportional to sqrt(t)
        sig = float(np.sqrt(r["t"])) * SIGK
        amp = AMPK / sig
        lines.append(
            f"\\fill[{c},opacity=0.16] plot[domain=-{EXT*sig:.3f}:{EXT*sig:.3f},"
            f"samples=51,smooth] ({{{sx1+GAP:.2f}+{amp:.2f}*exp(-(\\x)*(\\x)/(2*{sig:.4f}*{sig:.4f}))}},"
            f"{{{y:.2f}+\\x}}) -- ({sx1+GAP:.2f},{y - EXT*sig:.3f}) -- ({sx1+GAP:.2f},{y + EXT*sig:.3f}) -- cycle;")
        lines.append(
            f"\\draw[{c},line width=0.30mm] plot[domain=-{EXT*sig:.3f}:{EXT*sig:.3f},"
            f"samples=51,smooth] ({{{sx1+GAP:.2f}+{amp:.2f}*exp(-(\\x)*(\\x)/(2*{sig:.4f}*{sig:.4f}))}},"
            f"{{{y:.2f}+\\x}});")
        # v4 labelled each ray "$t=7.4$ mm, $w=0.20$" on the canvas; the caption
        # gives all three (t_i, w_i) pairs, so the labels were pure duplication.
        lines.append("")

    subs = {
        "CELL": f"{CELL}", "F": f"{F}",
        "T1": f"{tv[order[0]]:.3f}", "T2": f"{tv[order[1]]:.3f}", "T3": f"{tv[order[2]]:.3f}",
        "W1": f"{w[order[0]]:.4f}", "W2": f"{w[order[1]]:.4f}", "W3": f"{w[order[2]]:.4f}",
        "MEAN": f"{mean:.4f}", "VAR": f"{var:.4f}", "G2": f"{3*var/mean**2:.4f}",
        "RIBBONS": ("\\begin{scope}[even odd rule]\n\\fill[solidfill]\n  "
                    + "\n  ".join(paths) + ";\n\\end{scope}"),
        "RAYS": "\n".join(lines),
        "SX0": f"{sx0:.2f}", "SY0": f"{sy0:.2f}", "SX1": f"{sx1:.2f}", "SY1": f"{sy1:.2f}",
        "ALABX": f"{sx0-4.2:.1f}", "BLABX": "76.0",
        "BX": "80.0", "BY": "15.0", "BW": "73.2", "BH": "39.6",
    }
    body = TEMPLATE
    for k, v in subs.items():
        body = body.replace(f"@@{k}@@", v)
    assert "@@" not in body, [t for t in re.findall(r"@@\w+@@", body)]
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig_mechanism.tex")
    with open(out, "w") as fh:
        fh.write(body)
    print(f"wrote {out}")


if __name__ == "__main__":
    raise SystemExit(main())
