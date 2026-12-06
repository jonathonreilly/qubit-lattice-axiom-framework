"""Replay the selection and compute pointwise uncertainty from archived chain blocks."""
import csv
import json
from pathlib import Path

import numpy as np

from experiment import BETAS, DATA, ROOT, SIDES, guard, proposals, train_scores
from analyze import measure, moments

SCALAR=(1,1,np.ones(1),np.ones(1))
FEATURES=[f"{shape}_{weight}" for shape in ("plaquette","rectangle","square","winding")
          for weight in ("uniform","cosine","sine","checkerboard")] + [
              "winding_band","squared_winding","plaquette_plane","single_winding"]


def table(path):
    with path.open() as src:
        return list(csv.DictReader(src,delimiter="\t"))


def save(name,rows):
    path=ROOT/name
    tmp=path.with_suffix(".tmp")
    with tmp.open("w",newline="") as out:
        writer=csv.DictWriter(out,fieldnames=rows[0],delimiter="\t",lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    tmp.replace(path)


def signed(m):
    return 2*(m[...,2]-m[...,0]*m[...,1])/np.sqrt(m[...,3])


def error(h,merge):
    groups=h.reshape(len(h),-1,merge,4).mean(axis=2).reshape(-1,4)
    leave=signed((groups.sum(axis=0)-groups)/(len(groups)-1))
    return np.sqrt((len(groups)-1)*np.mean((leave-leave.mean())**2))


def inspect_fit(path,par,seeds):
    with np.load(path) as f:
        p,n,seed=map(int,(f["p"],f["n"],f["seed"]))
        check_seed(seeds,seed)
        np.testing.assert_array_equal(f["params"],par)
        means=f["means"]
        assert means.shape==(2,1,p+n+p*n+p*p)
        fitted=train_scores(means,p,n)
        for key in ("fit","swap","rank"):
            np.testing.assert_allclose(f[key],fitted[key],rtol=1e-9,atol=1e-12)
        # A sign reversal of both singular vectors leaves their product fixed.
        np.testing.assert_allclose(np.outer(f["a"],f["v"]),np.outer(fitted["a"],fitted["v"]),atol=1e-8)
        c,g=moments(means.mean(axis=(0,1)),p,n)
        a,v=f["a"],f["v"]
        np.testing.assert_allclose([a@g@a,v@v,2*a@c@v],[1,1,f["fit"]],atol=1e-8)
        cosines=(g@a)/np.sqrt(np.diag(g)*(a@g@a))
        nearest=int(np.argmax(np.abs(cosines)))
        return dict(rank=float(f["rank"]),pool=float(f["fit"]),n=n,
                    nearest=FEATURES[nearest],cosine=abs(cosines[nearest]),
                    cold_to_hot=float(f["swap"][0]),hot_to_cold=float(f["swap"][1]))


def check_seed(seeds,seed):
    if {seed,seed+1}&seeds:
        raise ValueError("chain stream reused")
    seeds.update((seed,seed+1))


def cell(b,l,seeds):
    root=DATA/f"b{b}_L{l}"
    rng=np.random.default_rng(1_900_000_000+b*100+l)
    elite=[]
    ranks={}
    params={}
    fits=[]
    def refit(i,phase):
        info=inspect_fit(root/f"{phase}_{i:02}.npz",params[i],seeds)
        fits.append(dict(beta=b/100,L=l,phase=phase,id=i,**info,
                         **{f"{end}_{name}":v for (end,name),v in zip(
                             [(end,name) for end in ("x","y") for name in ("mean","band","alt","wave","bulk")],params[i])}))
        return info["rank"]
    for gen in range(3):
        batch=proposals(rng,gen,elite)
        for j,row in enumerate(batch):
            i=12*gen+j
            params[i]=row
            ranks[i]=refit(i,"screen")
        ids=range(12*gen,12*gen+12)
        elite=[params[i] for i in sorted(ids,key=lambda i:(-ranks[i],i))[:4]]
    nominees=sorted(set(sorted(ranks,key=lambda i:(-ranks[i],i))[:4])|{0,1,2})
    final={i:refit(i,"refit") for i in nominees}
    winners=sorted(final,key=lambda i:(-final[i],i))[:2]
    params[99]=np.zeros(10)
    refit(99,"refit")
    freeze=json.loads((root/"freeze.json").read_text())
    assert freeze==dict(shortlist=nominees,selected=winners,flat=99)
    results=[]
    assert len(list(root.glob("*.npz")))==36+len(nominees)+1+3
    for i in winners+[99]:
        with np.load(root/f"test_{i:02}.npz") as f:
            check_seed(seeds,int(f["seed"]))
            np.testing.assert_array_equal(f["params"],params[i])
            h=f["held"]
            assert h.shape==(2,512 if b==102 else 256,4)
        r,se=measure(h,*SCALAR)
        s32,s64,s256=[error(h,m) for m in (1,2,8)]
        np.testing.assert_allclose([r,se],[signed(h.mean(axis=(0,1))),max(s32,s64)],atol=1e-11)
        (cold,cse),(hot,hse)=[measure(chain[None,...],*SCALAR) for chain in h]
        z=abs(cold-hot)/np.hypot(cse,hse)
        low=max(0,abs(r)-5*se)**2
        high=(abs(r)+5*se)**2
        means=h.mean(axis=1)
        within=2*(means[:,2]-means[:,0]*means[:,1]).mean()/np.sqrt(means[:,3].mean())
        results.append(dict(beta=b/100,L=l,id=i,r=r,se=se,square=r*r,low=low,high=high,
                            cold=cold,cold_se=cse,hot=hot,hot_se=hse,z=z,
                            flag=int(z>5 or (i==99 and low>0)),se32=s32,se64=s64,se256=s256,
                            within=within))
    return fits,results


def rebuild():
    fits,results,cells,decisions=[],[],[],[]
    seeds=set()
    prior=(table(ROOT.parent/"ym4d-gbn-guide/results.tsv")+
           table(ROOT.parent/"ym4d-gbn-guide/precision.tsv")+
           table(ROOT.parent/"ym4d-gbn-scan/results.tsv"))
    for b in BETAS:
        for l in SIDES:
            guard()
            if l==10 and (DATA/f"skip_b{b}_L10.json").exists():
                continue
            trained,rows=cell(b,l,seeds)
            fits.extend(trained)
            results.extend(rows)
            chosen=[r for r in rows if r["id"]!=99]
            best=max(chosen,key=lambda r:r["square"])
            bestfit=next(r for r in trained if r["phase"]=="refit" and r["id"]==best["id"])
            old=[float(r["ratio_squared"]) for r in prior if float(r["beta"])==b/100 and int(r["L"])==l]
            cells.append(dict(beta=b/100,L=l,winner=best["id"],square=best["square"],low=best["low"],
                              high=best["high"],nearest=bestfit["nearest"],cosine=bestfit["cosine"],max_low=max(r["low"] for r in chosen),
                              max_high=max(r["high"] for r in chosen),prior=max(old) if old else "",
                              null_z=abs(rows[-1]["r"])/rows[-1]["se"],flags=sum(r["flag"] for r in rows)))
        subset=[r for r in results if r["beta"]==b/100]
        hi=max(r["high"] for r in subset)
        lo=max((r["low"] for r in subset if not r["flag"]),default=0)
        flagged=sum(r["flag"] for r in subset)
        verdict="NO ROOM" if lo>1 else "ROOM" if not flagged and hi<.8 else "UNRESOLVED"
        decisions.append(dict(beta=b/100,tests=len(subset),max_low=lo,max_high=hi,flags=flagged,verdict=verdict))
    save("training.tsv",fits)
    save("results.tsv",results)
    save("cells.tsv",cells)
    save("decisions.tsv",decisions)
    print("Replayed all end proposals, training fits and test jackknives.",
          len(fits),"training fits,",len(results),"held-out tests,",len(seeds),"distinct chain seeds.")
    for row in decisions: print(row)


if __name__=="__main__":
    rebuild()
