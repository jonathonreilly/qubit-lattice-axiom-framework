"""Rebuild pointwise intervals, training ranks, and the predeclared decisions."""
import argparse
import csv
import os
import re
import resource
import subprocess

import numpy as np

from experiment import BETAS, DATA, ROOT, SIDES, label
from analyze import measure, moments, select

SCALAR = (1, 1, np.ones(1), np.ones(1))


def signed(row):
    f,score,mixed,energy = row
    return 2*(mixed-f*score)/np.sqrt(energy)


def jackknife(blocks, merge):
    # Working directly with the four scalar moments also checks the imported reducer.
    groups = blocks.reshape(len(blocks),-1,merge,4).mean(axis=2).reshape(-1,4)
    leave_one = np.array([signed(row) for row in
                          (groups.sum(axis=0)-groups)/(len(groups)-1)])
    return np.linalg.norm(leave_one-leave_one.mean())*np.sqrt(1-1/len(groups))


def save_table(name, rows):
    with (ROOT/name).open("w",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter="\t",lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def guard():
    output = subprocess.check_output(["/usr/bin/memory_pressure","-Q"],text=True)
    free = int(re.search(r"System-wide memory free percentage: (\d+)%",output)[1])
    if free<25 or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>=2_000_000_000:
        raise RuntimeError("analysis resource guard")
    if os.getpriority(os.PRIO_PROCESS,0)<1:
        raise RuntimeError("analysis requires positive nice")


def rebuild(partial=False):
    guard()
    rows, fits = [], []
    prior = ROOT.parent/"ym4d-gbn-guide"
    for filename in ["results.tsv","precision.tsv"]:
        with (prior/filename).open() as f:
            for d in csv.DictReader(f,delimiter="\t"):
                if float(d["beta"])==1.60:
                    rows.append(dict(source="2008/"+filename[:-4],beta=1.6,L=int(d["L"]),end=int(d["end"]),
                                     **{k:float(d[k]) for k in ["r","se","ratio_squared","low","high","chains_z"]},
                                     flag=int(d["flag"]),cold_r="",cold_se="",hot_r="",hot_se="",
                                     within_r="",se256="",between_fraction=""))
    expected = set()
    for b in BETAS:
        for side in SIDES:
            guard()
            fixed = list(range(4)) if b!=160 or side==8 else []
            extra = list(range(4,16)) if b in (160,230) else []
            ranks = []
            for end in fixed+extra:
                stem = label(b,side,end)
                path = DATA/(stem+"_train.npz")
                if partial and not path.exists():
                    continue
                expected.add(path)
                with np.load(path) as f:
                    a,v,rank = select(f["train"],int(f["p"]),int(f["n"]))
                    np.testing.assert_allclose(np.outer(a,v),np.outer(f["a"],f["v"]),atol=1e-10)
                    np.testing.assert_allclose(rank,float(f["rank"]),atol=1e-12)
                    _,gram=moments(f["train"].mean(axis=(0,1)),int(f["p"]),int(f["n"]))
                if end in extra:
                    ranks.append((end,rank))
                cosines=(gram@a)/np.sqrt(np.diag(gram)*(a@gram@a))
                nearest=int(np.argmax(np.abs(cosines)))
                fits.append(dict(beta=b/100,L=side,end=end,training_r=rank,
                                 nearest_feature=nearest,absolute_gradient_cosine=abs(cosines[nearest])))
            ranks.sort(key=lambda row:(-row[1],row[0]))
            tested = fixed+([end for end,_ in ranks[:2]] if len(ranks)==len(extra) else [])
            for end in tested:
                path = DATA/(label(b,side,end)+"_test.npz")
                if partial and not path.exists():
                    continue
                expected.add(path)
                with np.load(path) as f:
                    h=f["held"]
                assert h.shape==(2,256,4) and np.isfinite(h).all()
                r,se=measure(h,*SCALAR)
                np.testing.assert_allclose([r,se],[signed(h.mean(axis=(0,1))),max(jackknife(h,1),jackknife(h,2))],
                                           atol=1e-12)
                cold,cse=measure(h[:1],*SCALAR)
                hot,hse=measure(h[1:],*SCALAR)
                z=abs(cold-hot)/np.hypot(cse,hse)
                lo,hi=max(0,abs(r)-5*se)**2,(abs(r)+5*se)**2
                means=h.mean(axis=1)
                between=(means[0,0]-means[1,0])*(means[0,1]-means[1,1])/4
                shift=2*between/np.sqrt(means[:,3].mean())
                rows.append(dict(source="2010",beta=b/100,L=side,end=end,r=r,se=se,ratio_squared=r*r,
                                 low=lo,high=hi,chains_z=z,flag=int(z>5 or (end==0 and lo>0)),
                                 cold_r=cold,cold_se=cse,hot_r=hot,hot_se=hse,within_r=r-shift,
                                 se256=jackknife(h,8),between_fraction=shift/r if r else ""))
    assert expected==set(DATA.glob("*.npz"))
    save_table("training.tsv",fits)
    save_table("results.tsv",rows)
    cells, decisions = [], []
    for beta in sorted(b/100 for b in BETAS):
        at_beta=[r for r in rows if r["beta"]==beta]
        maxlo=max((r["low"] for r in at_beta if not r["flag"]),default=0)
        maxhi=max((r["high"] for r in at_beta),default=float("nan"))
        required={1.60:26,2.30:18}.get(beta,12)
        flags=sum(r["flag"] for r in at_beta)
        decision="NO ROOM" if maxlo>1 else "ROOM" if len(at_beta)==required and flags==0 and maxhi<.8 else "UNRESOLVED"
        decisions.append(dict(beta=beta,tests=len(at_beta),flags=flags,max_low=maxlo,max_high=maxhi,decision=decision))
        new = [r for r in at_beta if r["source"]=="2010"]
        if new:
            broad = max((abs(r["r"])+5*max(r["se"],r["se256"]))**2 for r in new)
            z = max(r["chains_z"] for r in at_beta)
            null = max((abs(r["r"])/r["se"] for r in at_beta if r["end"]==0),default=float("nan"))
            print(f"beta={beta:.2f} max chain z={z:.4f}, max flat |r|/SE={null:.4f}, "
                  f"largest new upper including 256-block SE={broad:.6f}")
        for side in SIDES:
            cell=[r for r in at_beta if r["L"]==side]
            if not cell:
                continue
            best=max(cell,key=lambda r:r["ratio_squared"])
            lower=max(cell,key=lambda r:r["low"])
            fixed=max((r for r in cell if r["end"]<4),key=lambda r:r["ratio_squared"])
            adv=max((r for r in cell if r["end"]>=4),key=lambda r:r["ratio_squared"],default=None)
            cells.append(dict(beta=beta,L=side,end=best["end"],source=best["source"],square=best["ratio_squared"],
                              low=best["low"],high=best["high"],lower_end=lower["end"],max_low=lower["low"],
                              largest_upper=max(r["high"] for r in cell),fixed_end=fixed["end"],
                              fixed_square=fixed["ratio_squared"],adverse_end=adv["end"] if adv else "",
                              adverse_square=adv["ratio_squared"] if adv else ""))
    save_table("cells.tsv",cells)
    save_table("decisions.tsv",decisions)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--partial",action="store_true")
    rebuild(parser.parse_args().partial)
