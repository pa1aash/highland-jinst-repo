#!/usr/bin/env python3
# Task 3: Delta_kappa4-vs-pitch bracketing. rect around 52um (spc40/80), gyroid around 78um (spc24/48),
# f=0.40, 200 MeV, campaign-tier. Compare vs operating-pitch runs (rect spc48, gyroid spc32) from Task5.
import sys, os, numpy as np
ROOT=os.path.dirname(os.path.abspath(__file__))
for p in ("sim","analysis","analysis/lib","geom"): sys.path.insert(0, os.path.join(ROOT,p))
import campaign as C, e2_analysis as E2, kink_stats as ks, topologies as topo
CELL,L,NCELL=2.5,10.0,3
def build_field(name,f,res,stem):
    voxel=CELL/res; Nx=Ny=int(round(NCELL*CELL/voxel)); Nz=int(round(L/voxel))
    p,_=topo.tune_analytic(name,CELL,f,n=80,tol=8e-4)
    gx=(np.arange(Nx)+0.5)*voxel; gz=(np.arange(Nz)+0.5)*voxel
    X,Y,Z=np.meshgrid(gx,gx,gz,indexing="ij")
    chi=topo.chi_analytic(name,X,Y,Z,CELL,p).astype(np.uint8)
    np.ascontiguousarray(chi).tofile(stem+".raw")
    open(stem+".raw.meta","w").write(f"{Nx} {Ny} {Nz} {voxel:.6f} {CELL:.6f}\n"); return float(chi.mean())
E=200; THREADS=32
brackets=[("rectilinear",40,3000000),("rectilinear",80,3000000),("gyroid",24,6000000),("gyroid",48,6000000)]
for name,res,nevt in brackets:
    stem=os.path.join(ROOT,f"data/geom_stats/voxel/{name}_f40_r{res}_vox")
    if not os.path.exists(stem+".raw"): fa=build_field(name,0.40,res,stem); print(f"built {name} r{res} f_ach={fa:.4f}",flush=True)
    tag=f"camp_{name}_f40_E{E}_r{res}"
    if not C.done(tag,nevt):
        mac=C.write_macro("lattice",vox=stem+".raw",topo=name,infill=0.40,E=E,out="__OUT__",nevt=nevt,seed=C.seed_for(tag))
        rc,w,st=C.run_one(tag,mac,THREADS,f"bracket {name} r{res}"); print(f"ran {tag} rc={rc} wall={w:.0f}s",flush=True)
    else: print(f"skip {tag}",flush=True)
kM=E2.build_floor(E); aeff=E2.a_eff_of_E(E); W=E2.W[E]
def analyze(tag):
    ang=ks.load_run(os.path.join(ROOT,f"data/runs/{tag}.root")).angles
    k2,k4=ks.cumulants_in_window(ang,W); tpla=E2.load_tpla(tag)
    fm=float(np.mean(kM(tpla))); dk4,lo,hi=E2.bootstrap_dk4(ang,W,fm); tv=float(np.var(tpla))
    return dk4,lo,hi,(k4/k2**2),(dk4/(3*aeff**2*tv))
order=[("rect  spc40 (62um)","camp_rectilinear_f40_E200_r40"),
       ("rect  spc48 (52um OP)","camp_rectilinear_f40_E200"),
       ("rect  spc80 (31um)","camp_rectilinear_f40_E200_r80"),
       ("gyro  spc24 (104um)","camp_gyroid_f40_E200_r24"),
       ("gyro  spc32 (78um OP)","camp_gyroid_f40_E200"),
       ("gyro  spc48 (52um)","camp_gyroid_f40_E200_r48")]
print("=== Delta_kappa4 [95% CI] and gamma2 vs pitch (f=0.40, 200 MeV) ===",flush=True)
for lab,tag in order:
    if not os.path.exists(os.path.join(ROOT,f"data/runs/{tag}.root")): print(f"{lab:22s} MISSING {tag}",flush=True); continue
    dk4,lo,hi,g2,keff=analyze(tag)
    print(f"{lab:22s} dk4={dk4:.3e} [{lo:.3e},{hi:.3e}] g2={g2:.3f} keff={keff:.3f}",flush=True)
open(os.path.join(ROOT,"TASK3_DONE"),"w").write("done\n"); print("TASK3_DONE",flush=True)
