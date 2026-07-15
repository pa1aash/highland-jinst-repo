#!/usr/bin/env python3
# Task 5 compute: periodic .root (k4+tpla) + solid controls {2,3,4,5,8,16} at 200/500 for the floor refit.
import sys, os, subprocess
ROOT=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ROOT,"sim"))
import campaign as C
try:
    os.environ.setdefault("MCS_GIT_COMMIT", subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT).decode().strip())
except Exception: pass
THREADS=32
plan=[]
for E in (200,500):
    for topo,nevt in (("rectilinear",3000000),("schwarzp",3000000),("gyroid",6000000)):
        for f in (0.20,0.30,0.40,0.50): plan.append(("lattice",topo,f,E,nevt))
    for t in (2,3,4,5,8,16): plan.append(("solid",t,None,E,10000000))
print(f"{len(plan)} runs planned", flush=True)
for i,(kind,a,b,E,nevt) in enumerate(plan):
    if kind=="lattice":
        topo,f=a,b; tag=C.tag_lattice(topo,f,E)
        if C.done(tag,nevt): print(f"[{i+1}/{len(plan)}] skip {tag}",flush=True); continue
        C.ensure_voxel(topo,f)
        mac=C.write_macro("lattice",vox=C.voxel_path(topo,f),topo=topo,infill=f,E=E,out="__OUT__",nevt=nevt,seed=C.seed_for(tag))
        extra=f"{topo}\t{f}\t{E}\tnevt={nevt}"
    else:
        t=a; tag=f"solid_E{E}_t{t}"
        if C.done(tag,nevt): print(f"[{i+1}/{len(plan)}] skip {tag}",flush=True); continue
        mac=C.write_macro("solid",thick=t,E=E,out="__OUT__",nevt=nevt,seed=C.seed_for(tag))
        extra=f"solid\t{t}\t{E}\tnevt={nevt}"
    rc,wall,stuck=C.run_one(tag,mac,THREADS,extra)
    print(f"[{i+1}/{len(plan)}] {tag} rc={rc} wall={wall:.0f}s stuck={stuck}",flush=True)
open(os.path.join(ROOT,"TASK5_COMPUTE_DONE"),"w").write("done\n")
print("TASK5_COMPUTE_DONE",flush=True)
