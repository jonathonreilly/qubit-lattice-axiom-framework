"""Replay winning signed statistics by explicit deletions, without reduction functions."""
import sys
sys.tracebacklimit = 0
from pathlib import Path
import csv
import math
import numpy as np
from reduce import guard

def get_blocks(path):
    guard()
    with np.load(path) as file:
        return file["moments"]

def one(blocks, f, d, offset=8):
    first, score, prod, grad = blocks[:,[f,offset+d,offset+4+4*f+d,4+f]].T
    return prod.mean()-first.mean()*score.mean(), grad.mean()

def one_pair(chains, f, d):
    ac, ae=one(chains[0],f,d)
    bc, be=one(chains[1],f,d)
    return (ac+bc)/math.sqrt(2*(ae+be))

def close(value, expected):
    if not math.isclose(value,float(expected),abs_tol=1.e-10,rel_tol=1.e-8):
        raise ValueError("scalar replay differs")

def feature(row):
    return "PDUW".index(row["f"]), ("gradP","gradW","seam","axis1").index(row["v"])

with open("sign-flip-cells.tsv") as file:
    cells=list(csv.DictReader(file,delimiter="\t"))
for row in cells:
    beta,n,l,family=(row[k] for k in ("beta","N","L","family"))
    blocks=get_blocks(Path("data")/f"{beta}_{n}_{l}_{family}_00_0.npz")
    f,d=feature(row)
    close(one_pair(blocks,f,d),row["R"])
    cold,hot=(one_pair([c,c],f,d) for c in blocks)
    se=abs(cold-hot)/2
    for w in (4,16):
        var=0.
        for c in range(2):
            deleted=[]
            for k in range(0,len(blocks[c]),w):
                altered=list(blocks)
                altered[c]=np.concatenate([blocks[c,:k],blocks[c,k+w:]])
                deleted.append(one_pair(altered,f,d))
            var+=(len(deleted)-1)*np.var(deleted)
        se=max(se,math.sqrt(var))
    close(se,row["SE"])
with open("sign-flip-typical.tsv") as file:
    typical=list(csv.DictReader(file,delimiter="\t"))
for row in typical:
    beta,n,l=(row[k] for k in ("beta","N","L"))
    draws=[get_blocks(p) for p in sorted(Path("data").glob(f"{beta}_{n}_{l}_T_*_0.npz"))]
    assert len(draws)==24
    for side,off in (("far",8),("near",28)):
        f,d=feature(dict(f=row[side+"_f"],v=row[side+"_v"]))
        pieces=np.array([[one(chain,f,d,off) for chain in pair] for pair in draws])
        def calc(a):
            co,energy=a.reshape(-1,2).mean(axis=0)
            return co/math.sqrt(energy)
        close(calc(pieces),row[side+"_R"])
        deleted=[calc(np.concatenate([pieces[:j],pieces[j+1:]])) for j in range(24)]
        se=max(math.sqrt(23*np.var(deleted)),abs(calc(pieces[:,0])-calc(pieces[:,1]))/2)
        close(se,row[side+"_SE"])
print("scalar deletion replay passed:",len(cells),"fixed winners and",2*len(typical),"drawn-end winners")

# Replay the long physical-weight winner in each side-4 cell at all block widths.
with open("exchange.tsv") as file:
    measured=[r for r in csv.DictReader(file,delimiter="\t") if r["sweeps"]=="32768"]
for beta,n in sorted({(r["beta"],r["N"]) for r in measured}):
    group=[r for r in measured if (r["beta"],r["N"])==(beta,n)]
    row=max(group,key=lambda r:(float(r["low"]),abs(float(r["R"]))))
    f,d=feature(row)
    raw=get_blocks(Path("exchange-long")/f"{beta}_{n}_4_R_00_0.npz")
    # Copy only the four observables used by this scalar derivative.
    a=raw[:,:,[f,4+f,8+d,12+4*f+d]]
    def ratio_from_starts(pair):
        mc=pair.mean(axis=1)
        F,E,S,FS=mc.T
        return (FS-F*S).mean()/np.sqrt(E.mean())
    close(ratio_from_starts(a),row["R"])
    cold,hot=[ratio_from_starts(start[None]) for start in a]
    err=abs(cold-hot)/2
    for w in (4,16,64,256):
        m=a.shape[1]//w
        term=0.
        for c in (0,1):
            other=a[1-c].mean(axis=0)
            deleted=[]
            for j in range(m):
                one_start=np.concatenate([a[c,:j*w],a[c,(j+1)*w:]]).mean(axis=0)
                deleted.append(ratio_from_starts(np.array([one_start,other])[:,None,:]))
            term+=(m-1)*np.var(deleted)
        err=max(err,np.sqrt(term))
    close(err,row["SE"])
print("long-ladder direct deletion replay:",len({(r["beta"],r["N"]) for r in measured}),"cells")
