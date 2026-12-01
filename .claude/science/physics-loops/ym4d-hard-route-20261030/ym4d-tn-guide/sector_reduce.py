"""Bound both signs of the full covariance for every mixture of eight sectors."""
import sys
sys.tracebacklimit = 0
import csv
from pathlib import Path
import numpy as np
from reduce import guard, read, write, OUT, FEATURES, DIRECTIONS


def statistics(mean, right):
    off = 28 if right else 8
    F, S = mean[...,:4], mean[...,off:off+4]
    fs = mean[...,off+4:off+20].reshape(mean.shape[:-1]+(4,4))
    H = mean[...,4:8]
    return np.concatenate([(fs-F[..., :,None]*S[...,None,:]).reshape(mean.shape[:-1]+(16,)),
                           F,S,H],axis=-1)


def intervals(blocks, right):
    # sector, start, block, moment. The two starts in each sector are independent.
    means=blocks.mean(axis=2)
    chains=statistics(means,right)
    est=chains.mean(axis=1)
    se=abs(chains[:,0]-chains[:,1])/2
    for width in (4,16):
        pieces=blocks.reshape(8,2,-1,width,blocks.shape[-1]).mean(axis=3)
        m=pieces.shape[2]
        deleted=statistics((m*means[:,:,None,:]-pieces)/(m-1),right)
        # Each start enters the pooled estimate with weight 1/2.
        err=np.sqrt((m-1)*deleted.var(axis=2).sum(axis=1))/2
        se=np.maximum(se,err)
    return est, se


def envelope(est, error):
    lo,hi=est-error,est+error
    covlo,covhi=(a[:,:16].reshape(8,4,4) for a in (lo,hi))
    def difference(section):
        left=lo[:,None,section]-hi[None,:,section]
        right=hi[:,None,section]-lo[None,:,section]
        diag=np.arange(8)
        left[diag,diag]=0
        right[diag,diag]=0
        return left,right
    flo,fhi=difference(slice(16,20))
    slo,shi=difference(slice(20,24))
    products=np.stack([f[:,:,:,None]*s[:,:,None,:] for f in (flo,fhi) for s in (slo,shi)])
    def pair_min(c, mixed):
        # t*c_i+(1-t)*c_j+t*(1-t)*mixed for each sector pair.
        ci,cj=c[:,None],c[None,:]
        t=np.divide(ci-cj+mixed,2*mixed,out=np.zeros_like(mixed),where=mixed<0)
        t=np.clip(t,0,1)
        mid=t*ci+(1-t)*cj+t*(1-t)*mixed
        return np.minimum(np.minimum(ci,cj),mid).min(axis=(0,1))
    pos=pair_min(covlo,products.min(axis=0))
    neg=pair_min(-covhi,-products.max(axis=0))
    return np.stack([pos,neg]), hi[:,24:28].max(axis=0)


def values(co,en):
    return np.maximum(0, co.max(axis=0))/np.sqrt(en[:,None])


def collect_fixed():
    allrows=[]
    for path in sorted((OUT/"sectors").glob("*.npz")):
        b,n,l,family,draw,rep=path.stem.split("_")
        if family=="T":continue
        data=read(path)
        est,se=intervals(data,False)
        nominal=values(*envelope(est,0))
        low=values(*envelope(est,5*se))
        for f,d in np.ndindex(4,4):
            if np.all(data[...,8+d]==0):continue
            allrows.append(dict(beta=int(b),N=int(n),L=int(l),family=family,
                repeat=int(rep),f=FEATURES[f],v=DIRECTIONS[d],point=nominal[f,d],low=low[f,d]))
    write("sector-directions.tsv",allrows)
    winners=[]
    for key in sorted({(r["beta"],r["N"],r["L"]) for r in allrows}):
        b,n,l=key
        cell=[r for r in allrows if (r["beta"],r["N"],r["L"])==key and not r["repeat"] and r["family"]!="F"]
        null=[r for r in allrows if (r["beta"],r["N"],r["family"])==(b,n,"F")]
        if cell:
            r=max(cell,key=lambda x:(x["low"],x["point"]))
            winners.append(dict(r,flat_low=max([x["low"] for x in null],default=None)))
    write("sector-cells.tsv",winners)
    print("fixed sector archives",len({(r["beta"],r["N"],r["L"],r["family"],r["repeat"]) for r in allrows}),
          "volume cells",len(winners),"max lower",max(r["low"] for r in winners))


def collect_typical():
    full=[]
    for p in sorted((OUT/"sectors").glob("*_T_00_0.npz")):
        b,n,l=map(int,p.stem.split("_")[:3])
        group=sorted(p.parent.glob(f"{b}_{n}_{l}_T_*_0.npz"))
        if len(group)!=24:continue
        stack=[[],[]]
        for path in group:
            data=read(path)
            for side in (0,1):
                est,se=intervals(data,side)
                stack[side].append((envelope(est,0),envelope(est,5*se)))
        for side in (0,1):
            scores=[]
            for i in (0,1):
                co,en=map(np.stack,zip(*(a[i] for a in stack[side])))
                # Envelope before averaging. Keep both common response signs.
                lower=co.mean(axis=0)-i*5*co.std(axis=0,ddof=1)/np.sqrt(len(co))
                upper=en.mean(axis=0)+i*5*en.std(axis=0,ddof=1)/np.sqrt(len(en))
                scores.append(values(lower,upper))
            for f,d in np.ndindex(4,4):
                full.append(dict(beta=b,N=n,L=l,side=("far","near")[side],f=FEATURES[f],
                        v=DIRECTIONS[d],point=scores[0][f,d],low=scores[1][f,d]))
    if not full:return
    write("sector-averaged.tsv",full)
    winners=[]
    for b,n,l in sorted({(r["beta"],r["N"],r["L"]) for r in full}):
        out=dict(beta=b,N=n,L=l)
        for side in ("far","near"):
            eligible=[r for r in full if (r["beta"],r["N"],r["L"],r["side"])==(b,n,l,side)]
            best=max(eligible,key=lambda x:(x["low"],x["point"]))
            out.update({side+"_"+k:best[k] for k in ("f","v","point","low")})
        out["product4"]=4*out["far_low"]*out["near_low"]
        winners.append(out)
    write("sector-typical.tsv",winners)
    print("complete drawn-end sector cells",len(winners),"max product",max(r["product4"] for r in winners))


if __name__=="__main__":
    collect_fixed()
    collect_typical()
