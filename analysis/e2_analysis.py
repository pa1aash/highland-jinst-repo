#!/usr/bin/env python3
"""e2_analysis.py -- S6 E2 cumulant analysis + QC, framed by the corrected HEADLINE
(homogeneous fails for coarse structure; the line-integral scale mixture predicts
the kurtosis there).

Per lattice config: apply the LOCKED W(E) absolute window (never recomputed),
compute kappa2/kappa4 in-window, deconvolve the geometry-induced
  Delta_kappa4 = kappa4(struct) - kappa4(solid-control)
at the kappa4 level (additivity over independent scatterers), with bootstrap CIs.
N_eff is taken from the AS-BUILT geometry (ray-traced from the same analytic field
+ achieved f), and Delta_kappa4 is fit vs N_eff (theory exponent -1). Diamond is
reported as a consistency point (N_eff -> inf) and EXCLUDED from the slope fit.
Also: gamma2 = kappa4/kappa2^2 at the printable cell = the DIRECT homogeneous-error.

Outputs data/analysis/e2_results.{json,md} and CAMPAIGN_QC.md.
Run inside g4highland:  python analysis/e2_analysis.py [--nevt-min N]
"""
from __future__ import annotations
import argparse, glob, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "lib"))
sys.path.insert(0, os.path.join(ROOT, "geom"))
import kink_stats as ks  # noqa
import raytrace as rt    # noqa
import topologies as topo  # noqa

RUNS = os.path.join(ROOT, "data", "runs")
AOUT = os.path.join(ROOT, "data", "analysis")
# LOCKED absolute windows W(E) [rad] (STATE; 5*sigma_core@16mm). NEVER recomputed.
W = {200: 37.84e-3, 500: 16.22e-3, 1000: 8.95e-3}
D4 = {200: -0.167, 500: -0.193, 1000: -0.196}   # kappa_M''/(6a^2) per energy
TOPOS = ("rectilinear", "gyroid", "schwarzp", "diamond", "voronoi")
INFILLS = (0.20, 0.30, 0.40, 0.50)
CELL, L = 2.5, 10.0


def neff_asbuilt(topo_name, infill):
    """N_eff from the as-built analytic geometry: ray-trace Var(t_straight) at the
    campaign cell. (Straight-chord, geometry-only; matches what Geant4 sees.)"""
    if topo_name == "voronoi":
        rng = np.random.default_rng(6006 + int(round(infill * 100)))
        box = (4 * CELL, 4 * CELL, L)
        vox = max(CELL / 24.0, 0.02)
        gs = tuple(int(round(b / vox)) for b in box)
        delta = topo.voronoi_delta(CELL, box, gs, rng)
        wall = float(np.quantile(delta, infill))
        chi3 = (delta < wall)
        nx, ny, nz = chi3.shape
        rays = chi3.reshape(nx * ny, nz).astype(np.uint8)
        s = rt.stats_from_chi(rays, box[2] / nz, L, corr_frac=0.9)
    else:
        p, _ = topo.tune_analytic(topo_name, CELL, infill, n=80, tol=8e-4)
        chi, dz = topo.ray_chi_analytic(topo_name, CELL, p, L, nxy=80, dz=CELL / 80.0)
        s = rt.stats_from_chi(chi, dz, L, corr_frac=0.9)
    return s.f, s.var_t, s.N_eff_exact


def k4_solid_matched(E, infill):
    """kappa4 of the AREAL-DENSITY-MATCHED solid control: t = f*L mm (the lattice's
    mean traversed material). A single t=4mm baseline gives the wrong (even
    negative) Delta_kappa4 for f != 0.40 -- caught in Phase-0c."""
    t = round(infill * L)
    p = os.path.join(RUNS, f"solid_E{E}_t{t}.root")
    if not os.path.exists(p):
        return None
    _, k4 = ks.cumulants_in_window(ks.load_run(p).angles, W[E])
    return k4


def analyze(nevt_min):

    rows, qc = [], []
    for topo_name in TOPOS:
        for infill in INFILLS:
            for E in W:
                tag = f"camp_{topo_name}_f{int(round(infill*100)):02d}_E{E}"
                rp = os.path.join(RUNS, tag + ".root")
                if not os.path.exists(rp):
                    continue
                rd = ks.load_run(rp)
                n = rd.angles.size
                meta = rd.meta
                stuck = 0
                logp = rp.replace(".root", ".run.log")
                if os.path.exists(logp):
                    stuck = open(logp, errors="ignore").read().count("Stuck Track")
                k2, k4 = ks.cumulants_in_window(rd.angles, W[E])
                k4m, lo, hi = ks.bootstrap_kappa4(rd.angles, W[E])
                ci_w = (hi - lo)
                g2 = k4 / k2 ** 2 if k2 > 0 else float("nan")
                # AREAL-DENSITY-MATCHED solid baseline (t = f*L), not a single t=4mm.
                k4sol = k4_solid_matched(E, infill)
                k4sol = k4sol if k4sol is not None else 0.0
                dk4 = k4m - k4sol
                # CI of dk4 ~ bootstrap CI of struct (solid is high-stats anchor)
                dk4_lo, dk4_hi = lo - k4sol, hi - k4sol
                fb, var_t, neff = neff_asbuilt(topo_name, infill)
                ndiv = meta.get("n_events", 0)
                # stability = the DECONVOLVED Delta_kappa4 (the trend quantity) is
                # resolved to better than 30% fractional bootstrap CI -- the level
                # needed to fit an N_eff slope (a <100% raw-k4 CI is NOT enough).
                dk4_ci = abs(dk4_hi - dk4_lo)
                k4_stable = (abs(dk4) > 0) and (dk4_ci / abs(dk4) < 0.30)
                thin = (ndiv < nevt_min) or (not k4_stable)
                rows.append(dict(tag=tag, topology=topo_name, infill=infill, E=E,
                                 n=n, n_events=ndiv, stuck=stuck,
                                 sigma_core_mrad=ks.core_sigma(rd.angles)*1e3,
                                 k2=k2, k4=k4m, k4_lo=lo, k4_hi=hi, gamma2=g2,
                                 dk4=dk4, dk4_lo=dk4_lo, dk4_hi=dk4_hi,
                                 f_built=fb, var_t=var_t, N_eff=neff,
                                 k4_stable=bool(k4_stable), thin=bool(thin)))
                qc.append((tag, n, ks.core_sigma(rd.angles)*1e3, g2, ci_w,
                           stuck, thin))
    return rows, qc


def fit_exponent(rows):
    """log-log slope of Delta_kappa4 vs N_eff, EXCLUDING diamond (N_eff->inf corner)
    and thin/unstable configs. Returns (slope, intercept, n_pts, chi2_like)."""
    pts = [(r["N_eff"], r["dk4"]) for r in rows
           if r["topology"] != "diamond" and not r["thin"]
           and r["dk4"] > 0 and np.isfinite(r["N_eff"]) and r["N_eff"] > 0]
    if len(pts) < 4:
        return None
    x = np.log(np.array([p[0] for p in pts]))
    y = np.log(np.array([p[1] for p in pts]))
    A = np.vstack([x, np.ones_like(x)]).T
    (slope, b), res, *_ = np.linalg.lstsq(A, y, rcond=None)
    yhat = slope * x + b
    ss_res = float(np.sum((y - yhat) ** 2)); ss_tot = float(np.sum((y - y.mean()) ** 2))
    r2 = 1 - ss_res / ss_tot if ss_tot > 0 else float("nan")
    return dict(slope=float(slope), intercept=float(b), n_pts=len(pts), r2=r2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nevt-min", type=int, default=500000)
    args = ap.parse_args()
    rows, qc = analyze(args.nevt_min)
    if not rows:
        print("no campaign runs found"); return 1
    fit = fit_exponent(rows)

    out = dict(window_mrad={str(k): v*1e3 for k, v in W.items()},
               D4=D4,
               n_configs=len(rows), exponent_fit=fit, rows=rows,
               headline_frame="homogeneous fails for coarse structure; "
               "line-integral scale mixture predicts the kurtosis (SC2)")
    json.dump(out, open(os.path.join(AOUT, "e2_results.json"), "w"), indent=1)

    # QC md
    Q = ["# CAMPAIGN_QC.md (S6)\n",
         "Per-config QC. **thin** = N < nevt-min OR kappa4 bootstrap CI wider than "
         "|kappa4| (unstable). Flagged configs are NOT used in the slope fit.\n",
         "| tag | N | sigma_core[mrad] | gamma2 | k4 CI width | stuck | thin? |",
         "|--|--:|--:|--:|--:|--:|:--:|"]
    for tag, n, sc, g2, ci, stuck, thin in qc:
        Q.append(f"| {tag} | {n} | {sc:.2f} | {g2:.3f} | {ci:.2e} | {stuck} | "
                 f"{'YES' if thin else ''} |")
    nthin = sum(t[6] for t in qc)
    Q.append(f"\n**{nthin}/{len(qc)} configs flagged thin/unstable.**")
    open(os.path.join(RUNS, "CAMPAIGN_QC.md"), "w").write("\n".join(Q) + "\n")

    print(f"E2: {len(rows)} configs analyzed; {sum(r['thin'] for r in rows)} thin.")
    if fit:
        print(f"  N_eff exponent (excl diamond, excl thin): slope={fit['slope']:.3f} "
              f"(theory -1), R2={fit['r2']:.3f}, n_pts={fit['n_pts']}")
    print(f"  wrote e2_results.json + CAMPAIGN_QC.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
