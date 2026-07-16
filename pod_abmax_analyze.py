#!/usr/bin/env python3
"""Analyze AB-MAX: diamond high-stats (promote?) + Voronoi seed scatter (restore?)."""
import sys, os, json
import numpy as np
ROOT = os.path.dirname(os.path.abspath(__file__))
for p in ("sim", "analysis", "analysis/lib", "geom"):
    sys.path.insert(0, os.path.join(ROOT, p))
import e2_analysis as E2      # noqa
import kink_stats as ks       # noqa
import raytrace as rt         # noqa
L = 10.0
INFILLS = (0.20, 0.30, 0.40, 0.50)
ENERG = (200, 500)
VOX = os.path.join(ROOT, "data", "geom_stats", "voxel")
FLOOR = {E: E2.build_floor(E) for E in ENERG}
AEFF = {E: E2.a_eff_of_E(E) for E in ENERG}


def neff_raw(stem):
    m = open(stem + ".raw.meta").read().split()
    Nx, Ny, Nz, voxel = int(m[0]), int(m[1]), int(m[2]), float(m[3])
    chi = np.fromfile(stem + ".raw", dtype=np.uint8).reshape(Nx, Ny, Nz)
    s = rt.stats_from_chi(chi.reshape(Nx * Ny, Nz), voxel, L, corr_frac=0.9)
    return float(s.f), float(s.var_t), float(s.N_eff_exact)


def deconv(tag, E, fbuilt, neff):
    ang = ks.load_run(os.path.join(ROOT, f"data/runs/{tag}.root")).angles
    k2, k4 = ks.cumulants_in_window(ang, E2.W[E])
    tpla = E2.load_tpla(tag); tv = float(np.var(tpla))
    fm = float(np.mean(FLOOR[E](tpla)))
    dk4, lo, hi = E2.bootstrap_dk4(ang, E2.W[E], fm)
    a = AEFF[E]; norm = 3 * a ** 2 * fbuilt * (1 - fbuilt) * L ** 2
    return dict(dk4=float(dk4), lo=float(lo), hi=float(hi), neff=neff,
                CN=float(dk4 / norm * neff), keff=float(dk4 / (3 * a ** 2 * tv)),
                g2=float(k4 / k2 ** 2), cross0=bool(lo <= 0 <= hi))


out = {"diamond": {}, "voronoi": {}}
print("=== DIAMOND high-stats 3e7 (spc80 field; N_eff = analytic nxy=80) ===", flush=True)
for E in ENERG:
    for f in INFILLS:
        fb, var, neff, _ = E2.geom_asbuilt("diamond", f)
        r = deconv(f"camp_diamond_f{int(round(f*100)):02d}_E{E}", E, fb, neff)
        out["diamond"][f"{E}_{f}"] = r
        print(f"  diamond f{f:.2f} E{E}: N_eff={neff:6.2f} dk4={r['dk4']:.3e} "
              f"[{r['lo']:.3e},{r['hi']:.3e}] C*N_eff={r['CN']:.3f} k_eff={r['keff']:.3f} "
              f"crosses0={r['cross0']}", flush=True)

print("=== VORONOI reseed 3e7 (+4 seeds; seed scatter vs per-run bootstrap CI) ===", flush=True)
for E in ENERG:
    for f in INFILLS:
        vals = []
        for k in (1, 2, 3, 4):
            stem = os.path.join(VOX, f"voronoi_f{int(round(f*100)):02d}_s{k}_c2.5_camp_vox")
            fb, var, neff = neff_raw(stem)
            r = deconv(f"camp_voronoi_f{int(round(f*100)):02d}_E{E}_s{k}", E, fb, neff)
            r["seed_k"] = k
            vals.append(r)
        CN = np.array([v["CN"] for v in vals]); dk4 = np.array([v["dk4"] for v in vals])
        ci_hw = float(np.mean([(v["hi"] - v["lo"]) / 2 for v in vals]))
        rec = dict(seeds=vals, CN_mean=float(CN.mean()), CN_std=float(CN.std(ddof=1)),
                   dk4_mean=float(dk4.mean()), dk4_std=float(dk4.std(ddof=1)),
                   mean_bootstrap_CI_hw=ci_hw,
                   scatter_vs_ci=float(dk4.std(ddof=1) / ci_hw) if ci_hw else float("nan"))
        out["voronoi"][f"{E}_{f}"] = rec
        print(f"  voronoi f{f:.2f} E{E}: C*N_eff={CN.mean():.3f}+/-{CN.std(ddof=1):.3f}  "
              f"dk4_seedstd={dk4.std(ddof=1):.2e} vs meanCIhw={ci_hw:.2e} "
              f"(ratio {dk4.std(ddof=1)/ci_hw:.2f})  N_eff={[round(v['neff'],1) for v in vals]}", flush=True)

json.dump(out, open(os.path.join(ROOT, "data/analysis/abmax_results.json"), "w"), indent=1)
print("wrote data/analysis/abmax_results.json", flush=True)
