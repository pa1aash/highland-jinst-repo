#!/usr/bin/env python3
"""pod_abmax.py -- AB-MAX compute (diamond high-stats + Voronoi reseed). COMPUTE ONLY.

Resumable (skips runs whose .root already has >= NEVT events). Writes ABMAX_DONE on completion.
The honest-branch ANALYSIS (promote/exclude diamond; restore/demote Voronoi) is done locally
after pull-back, combining these fresh runs with the committed e2_results_combined.json.

A-MAX diamond: the smooth diamond surface is under-resolved at the campaign 78um (Task 2:
Var +29.5%); its near-zero Var never converges to <1% at any pitch (oscillates 0.49-0.67 mm^2
over spc 32-120), so per the run-spec default rule for the undefined case we rebuild at spc=80
(the finest practically-tested pitch) and disclose the resolution caveat. N_eff itself is the
nxy=80 analytic ray-trace (geom_asbuilt), independent of the voxel res, ~45.

B-MAX Voronoi: existing converged 78um (res=32) field; +4 new seeds per fill derived from the
make_campaign_voxels scheme SEED=6006+round(100*f), offset by +1000*k (k=1..4), recorded here.
"""
import sys, os
import numpy as np
ROOT = os.path.dirname(os.path.abspath(__file__))
for p in ("sim", "geom"):
    sys.path.insert(0, os.path.join(ROOT, p))
import campaign as C          # noqa
import topologies as topo     # noqa

CELL, L, NCELL = 2.5, 10.0, 3
THREADS, NEVT = 32, 30_000_000
VOX = os.path.join(ROOT, "data", "geom_stats", "voxel")
INFILLS = (0.20, 0.30, 0.40, 0.50)
ENERG = (200, 500)
DIAMOND_RES = 80
VOR_BASE = 6006               # make_campaign_voxels SEED


def build_analytic(name, f, res, stem):
    voxel = CELL / res
    Nx = Ny = int(round(NCELL * CELL / voxel))
    Nz = int(round(L / voxel))
    p, _ = topo.tune_analytic(name, CELL, f, n=80, tol=8e-4)
    gx = (np.arange(Nx) + 0.5) * voxel
    gz = (np.arange(Nz) + 0.5) * voxel
    X, Y, Z = np.meshgrid(gx, gx, gz, indexing="ij")
    chi = topo.chi_analytic(name, X, Y, Z, CELL, p).astype(np.uint8)
    np.ascontiguousarray(chi).tofile(stem + ".raw")
    open(stem + ".raw.meta", "w").write(f"{Nx} {Ny} {Nz} {voxel:.6f} {CELL:.6f}\n")
    return float(chi.mean())


def build_voronoi(f, seed, stem, res=32):
    voxel = CELL / res
    Nx = Ny = int(round(NCELL * CELL / voxel))
    Nz = int(round(L / voxel))
    box = (Nx * voxel, Ny * voxel, Nz * voxel)
    chi, _, fa = topo.voronoi_field(CELL, box, f, (Nx, Ny, Nz), np.random.default_rng(seed))
    np.ascontiguousarray(chi.astype(np.uint8)).tofile(stem + ".raw")
    open(stem + ".raw.meta", "w").write(f"{Nx} {Ny} {Nz} {voxel:.6f} {CELL:.6f}\n")
    return float(fa)


def run(tag, vox, topo_name, f, E):
    if C.done(tag, NEVT):
        print(f"skip {tag}", flush=True); return
    mac = C.write_macro("lattice", vox=vox, topo=topo_name, infill=f, E=E,
                        out="__OUT__", nevt=NEVT, seed=C.seed_for(tag))
    rc, w, st = C.run_one(tag, mac, THREADS, f"abmax {tag}")
    print(f"ran {tag} rc={rc} wall={w:.0f}s stuck={st}", flush=True)


def fpc(f):
    return int(round(f * 100))


# ---------- A-MAX: diamond rebuilt at spc=80, high-stats 3e7 ----------
print("=== A-MAX: rebuild diamond fields at spc=80 ===", flush=True)
for f in INFILLS:
    stem = os.path.join(VOX, f"diamond_f{fpc(f):02d}_c2.5_camp_vox")
    fa = build_analytic("diamond", f, DIAMOND_RES, stem)
    print(f"diamond f{f} spc{DIAMOND_RES} f_ach={fa:.4f}", flush=True)
print("=== A-MAX: diamond high-stats 3e7 ===", flush=True)
for E in ENERG:
    for f in INFILLS:
        run(f"camp_diamond_f{fpc(f):02d}_E{E}",
            os.path.join(VOX, f"diamond_f{fpc(f):02d}_c2.5_camp_vox.raw"), "diamond", f, E)

# ---------- B-MAX: Voronoi +4 seeds at 78um (res=32), 3e7 ----------
print("=== B-MAX: build +4 reseeded Voronoi fields (78um) ===", flush=True)
seed_record = {}
for k in (1, 2, 3, 4):
    for f in INFILLS:
        seed = VOR_BASE + fpc(f) + 1000 * k
        seed_record[f"f{fpc(f)}_s{k}"] = seed
        stem = os.path.join(VOX, f"voronoi_f{fpc(f):02d}_s{k}_c2.5_camp_vox")
        if not os.path.exists(stem + ".raw"):
            fa = build_voronoi(f, seed, stem)
            print(f"voronoi f{f} seed{k}={seed} f_ach={fa:.4f}", flush=True)
open(os.path.join(ROOT, "data", "geom_stats", "voronoi_reseed_seeds.txt"), "w").write(
    "seed = 6006 + round(100*f) + 1000*k (k=1..4)\n" +
    "\n".join(f"{kk} {vv}" for kk, vv in sorted(seed_record.items())) + "\n")
print("=== B-MAX: Voronoi reseed high-stats 3e7 (32 runs) ===", flush=True)
for E in ENERG:
    for k in (1, 2, 3, 4):
        for f in INFILLS:
            run(f"camp_voronoi_f{fpc(f):02d}_E{E}_s{k}",
                os.path.join(VOX, f"voronoi_f{fpc(f):02d}_s{k}_c2.5_camp_vox.raw"), "voronoi", f, E)

open(os.path.join(ROOT, "ABMAX_DONE"), "w").write("done\n")
open(os.path.join(ROOT, ".DONE"), "w").write("done\n")   # signal for the local pull-back poller
print("ABMAX_DONE", flush=True)
