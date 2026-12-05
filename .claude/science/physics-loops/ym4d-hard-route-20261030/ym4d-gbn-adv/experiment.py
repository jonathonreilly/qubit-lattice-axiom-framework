"""Cross-entropy training, fresh finalist fits, and frozen held-out tests."""
import json
import math
import os
from pathlib import Path
import re
import resource
import subprocess
import sys
import time

import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "ym4d-gbn-guide"))
from analyze import moments, select

DATA = ROOT / "data"
SIDES = (4, 6, 8, 10)
BETAS = (230, 200, 102)
PHASES = ("screen", "refit", "test")
PI = math.pi
ANCHORS = np.array([
    [PI/2,0,0,0,0, PI/2+.04,0,0,0,0],
    [PI/2,PI/2-.22,0,0,0, PI/2,-PI/2,0,0,0],
    [PI/2,0,.65,0,0, PI/2,0,-.65,0,0],
    [0,0,0,0,.72, 0,0,0,0,.72],
    [PI/2,0,0,.8,.1, PI/2,0,0,-.8,.1],
    [PI/2,PI/2,0,0,0, PI/2,-PI/2,0,0,0],
])
SCALE = np.tile([.70,.58,.50,.45,.28],2)


def guard():
    reply = subprocess.check_output(["/usr/bin/memory_pressure","-Q"], text=True)
    pct = int(re.search(r"System-wide memory free percentage: (\d+)%", reply)[1])
    if pct < 25 or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= 2_000_000_000:
        raise RuntimeError(f"driver resource guard, memory free {pct}%")
    if os.getpriority(os.PRIO_PROCESS, 0) < 1:
        raise RuntimeError("driver requires positive nice")


def save_json(path, obj):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=2, allow_nan=False)+"\n")
    tmp.replace(path)


def train_scores(means,p,n):
    scores = []
    for c in (0,1):
        a,v,_ = select(means[c:c+1],p,n)
        cross,gram = moments(means[1-c,0],p,n)
        scores.append(2*(a@cross@v)/np.sqrt(a@gram@a))
    a,v,fit = select(means,p,n)
    return dict(a=a,v=v,fit=fit,swap=scores,rank=np.mean(scores))


def sample(scratch,b,l,i,params,phase):
    guard()
    path = DATA/f"b{b}_L{l}"/f"{phase}_{i:02}.npz"
    seed = 700_000_000 + b*1_000_000 + l*10_000 + PHASES.index(phase)*1_000+i*2
    burn,count = {"screen":(256,512),"refit":(1024,2048),
                  "test":(1024,16384 if b==102 else 8192)}[phase]
    if path.exists():
        with np.load(path) as src:
            if not np.array_equal(params,src["params"]) or seed!=int(src["seed"]):
                raise RuntimeError("archived design differs")
            return float(src["rank"]) if phase!="test" else float(src["wall"])
    parfile = scratch/"ends.txt"
    np.savetxt(parfile,params,fmt="%.17g")
    fitfile = "-"
    if phase=="test":
        fitfile = str(scratch/"fit.txt")
        with np.load(path.with_name(f"refit_{i:02}.npz")) as src:
            np.savetxt(fitfile,np.r_[src["a"],src["v"]],fmt="%.17g")
    cmd = [str(scratch/"search"),str(l),str(b/100),str(burn),str(count),
           str(seed),str(parfile),fitfile,"check" if i==0 and phase=="screen" else "skip"]
    start = time.monotonic()
    with (scratch/"raw").open("w") as out:
        subprocess.run(cmd,stdout=out,check=True,timeout=1120)
    wall=time.monotonic()-start
    with (scratch/"raw").open() as inp:
        p,n,got=map(int,inp.readline().split())
        rows=np.loadtxt(inp)
    blocks=count//32 if phase=="test" else 1
    width=4 if phase=="test" else p+n+p*n+p*p
    rows=rows.reshape(2,blocks,2+width)
    assert got==count and p==20 and np.isfinite(rows).all()
    assert np.all(rows[:,:,0]==np.arange(2)[:,None]) and np.all(rows[:,:,1]==np.arange(blocks))
    arrays=dict(params=params,seed=seed,p=p,n=n,count=count,burn=burn,wall=wall)
    if phase=="test":
        assert np.all(rows[:,:,5]>0)
        arrays["held"]=rows[:,:,2:]
    else:
        arrays["means"]=rows[:,:,2:]
        arrays.update(train_scores(arrays["means"],p,n))
    tmp=path.with_suffix(".partial.npz")
    np.savez_compressed(tmp,**arrays)
    tmp.replace(path)
    print("DONE",b,l,phase,i,"wall",round(wall,2),"rank",arrays.get("rank","held"),flush=True)
    return float(arrays.get("rank",wall))


def proposals(rng,generation,elite):
    if generation==0:
        return [*ANCHORS,*(a+rng.normal(size=10)*SCALE for a in ANCHORS)]
    elite=np.array(elite)
    width=np.maximum(.22*SCALE,elite.std(axis=0))
    # Six draws from the fitted diagonal Gaussian and six local elite draws.
    centers=[elite.mean(axis=0)]*6+[elite[i%4] for i in range(6)]
    return [np.clip(c+rng.normal(size=10)*width*(1 if j<6 else .55),-PI,PI)
            for j,c in enumerate(centers)]


def cell(scratch,b,l):
    directory=DATA/f"b{b}_L{l}"
    directory.mkdir(parents=True,exist_ok=True)
    rng=np.random.default_rng(1_900_000_000+b*100+l)
    params={}
    ranking={}
    elite=[]
    for gen in range(3):
        batch=proposals(rng,gen,elite)
        ids=[]
        for j,param in enumerate(batch):
            i=12*gen+j
            params[i]=param
            ranking[i]=sample(scratch,b,l,i,param,"screen")
            ids.append(i)
        best=sorted(ids,key=lambda i:(-ranking[i],i))[:4]
        elite=[params[i] for i in best]
        print("GEN",b,l,gen,"elite",best,flush=True)
    shortlist=sorted(set(sorted(ranking,key=lambda i:(-ranking[i],i))[:4])|{0,1,2})
    refits={i:sample(scratch,b,l,i,params[i],"refit") for i in shortlist}
    winners=sorted(refits,key=lambda i:(-refits[i],i))[:2]
    params[99]=np.zeros(10)
    sample(scratch,b,l,99,params[99],"refit")
    freeze=dict(shortlist=shortlist,selected=winners,flat=99)
    frozen=directory/"freeze.json"
    if frozen.exists() and json.loads(frozen.read_text())!=freeze:
        raise RuntimeError("selection changed")
    save_json(frozen,freeze)
    print("FREEZE",b,l,winners,flush=True)
    for i in winners+[99]:
        sample(scratch,b,l,i,params[i],"test")
    print("CELL DONE",b,l,flush=True)


def design(scratch):
    guard()
    for l in SIDES:
        for b in BETAS:
            if l==10:
                eight=DATA/f"b{b}_L8"
                times=[]
                for path in eight.glob("test_*.npz"):
                    with np.load(path) as f:
                        times.append(float(f["wall"]))
                if len(times)!=3: raise RuntimeError("missing side-eight timing")
                projection=max(times)*(10/8)**3*1.25
                print("PROJECT",b,"side 10 seconds",projection,flush=True)
                if projection>=1100:
                    save_json(DATA/f"skip_b{b}_L10.json",dict(projected_seconds=projection))
                    continue
            cell(scratch,b,l)


if __name__=="__main__":
    design(Path(sys.argv[1]))
