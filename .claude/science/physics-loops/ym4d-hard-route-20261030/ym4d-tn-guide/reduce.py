"""Reduce archived block means. All ratios are signed until the last step."""
import sys
sys.tracebacklimit = 0
from pathlib import Path
import csv
import math
import os
import re
import resource
import subprocess
import time
import numpy as np

OUT = Path(__file__).resolve().parent
FEATURES = "PDUW"
DIRECTIONS = ("gradP", "gradW", "seam", "axis1")


def estimate(means, right=False):
    """Input chain means; keep the covariance centred separately in each chain."""
    offset = 28 if right else 8
    score = means[..., offset:offset+4]
    f = means[..., :4]
    cross = means[..., offset+4:offset+20].reshape((*means.shape[:-1], 4, 4))
    cov = cross - f[..., :, None]*score[..., None, :]
    return cov, means[..., 4:8]


def ratio(cov, energy):
    return cov / np.sqrt(energy[..., :, None])


def jk(replicates):
    m = len(replicates)
    return np.sqrt((m-1)/m*np.sum((replicates-replicates.mean(axis=0))**2, axis=0))


def fixed(blocks):
    means = blocks.mean(axis=1)
    cov, energy = estimate(means)
    starts = ratio(cov, energy)
    r = ratio(cov.mean(axis=0), energy.mean(axis=0))
    se = abs(starts[0]-starts[1])/2
    chain_se = np.zeros_like(starts)
    for width in ((4,16,64,256) if blocks.shape[1]==2048 else (4,16)):
        pieces = blocks.reshape((2, -1, width, blocks.shape[-1])).mean(axis=2)
        m = pieces.shape[1]
        leave = (m*means[:, None, :]-pieces)/(m-1)
        replacement, e = estimate(leave)
        strat = []
        for c in range(2):
            # Stratified delete-one jackknife for independent starts.
            strat.append(jk(ratio(replacement[c]+cov[1-c], (e[c]+energy[1-c])/2)/2))
            chain_se[c] = np.maximum(chain_se[c], jk(ratio(replacement[c], e[c])))
        se = np.maximum(se, np.hypot(*strat))
    return r, se, starts, chain_se


def typical(draws, right):
    means = draws.mean(axis=2)  # draw, start, moment
    cov, energy = estimate(means, right)
    starts = ratio(cov.mean(axis=0), energy.mean(axis=0))
    co, en = cov.mean(axis=1), energy.mean(axis=1)
    r = ratio(co.mean(axis=0), en.mean(axis=0))
    m = len(co)
    loo = ratio((co.sum(axis=0)-co)/(m-1), (en.sum(axis=0)-en)/(m-1))
    se = np.maximum(jk(loo), abs(starts[0]-starts[1])/2)
    return r, se


begin=time.monotonic()
last_check=0.
def guard():
    global last_check
    if time.monotonic()-last_check<2:
        return
    result=subprocess.check_output(["/usr/bin/memory_pressure","-Q"],text=True)
    free=int(re.search(r"free percentage: ([0-9]+)%",result)[1])
    if free<25 or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= 2_000_000_000:
        raise SystemExit("reducer memory guard")
    if os.getpriority(os.PRIO_PROCESS,0)<1 or time.monotonic()-begin>1100:
        raise SystemExit("reducer priority or time guard")
    last_check=time.monotonic()


def read(path):
    guard()
    with np.load(path) as a:
        return a["moments"]


def write(name, rows):
    with (OUT/name).open("w") as out:
        w = csv.DictWriter(out, fieldnames=rows[0].keys(), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def summarize():
    rows, averaged, witnesses = [], [], []
    files = sorted((OUT/"data").glob("*.npz"))
    for path in files:
        b, n, l, family, draw, repeat = path.stem.split("_")
        b,n,l,repeat = map(int,(b,n,l,repeat))
        if family == "T":
            if draw != "00":
                continue
            group = sorted(path.parent.glob(f"{b}_{n}_{l}_T_*_{repeat}.npz"))
            assert len(group)==24
            sample = np.stack([read(g) for g in group])
            for side in ("far","near"):
                r,se = typical(sample,side=="near")
                for f,d in np.ndindex(4,4):
                    if not se[f,d] and not r[f,d]:
                        continue
                    averaged.append(dict(beta=b,N=n,L=l,side=side,repeat=repeat,
                        f=FEATURES[f],v=DIRECTIONS[d],R=r[f,d],SE=se[f,d],
                        low=max(0,abs(r[f,d])-5*se[f,d])))
            continue
        a = read(path)
        r,se,starts,chain_se = fixed(a)
        means = a[:, :, -3:].mean(axis=1)
        static = np.count_nonzero(np.all(abs(a[:, :, -3:])==1,axis=1)
                                  & (abs(means)>.999999))
        for f,d in np.ndindex(4,4):
            if not se[f,d] and not r[f,d]:
                continue
            delta=abs(starts[0,f,d]-starts[1,f,d])
            comb=math.hypot(*chain_se[:,f,d])
            rows.append(dict(beta=b,N=n,L=l,family=family,repeat=repeat,
                f=FEATURES[f],v=DIRECTIONS[d],R=r[f,d],SE=se[f,d],
                low=max(0,abs(r[f,d])-5*se[f,d]),cold=starts[0,f,d],hot=starts[1,f,d],
                start_z=delta/comb if comb else 0,static_sign_chains=static,
                max_sign_mean_diff=np.max(abs(means[0]-means[1]))))
    write("sign-flip-directions.tsv",rows)
    write("sign-flip-averaged.tsv",averaged)
    for b in (230,260,300):
        for n in (1,2,4):
            cell = [x for x in rows if x["beta"]==b and x["N"]==n and x["repeat"]==0]
            control = max(x["low"] for x in cell if x["family"]=="F")
            for l in (4,6,8):
                tests=[x for x in cell if x["L"]==l and x["family"]!="F"]
                best=max(tests,key=lambda x:(x["low"],abs(x["R"])))
                witnesses.append(dict(best,flat_low=control))
    write("sign-flip-cells.tsv",witnesses)
    tops=[]
    for b in (230,260,300):
        for n in (1,2,4):
            for l in (4,6,8):
                line=dict(beta=b,N=n,L=l)
                for side in ("far","near"):
                    best=max((x for x in averaged if x["beta"]==b and x["N"]==n and
                              x["side"]==side and x["L"]==l and x["repeat"]==0),
                             key=lambda x:(x["low"],abs(x["R"])))
                    for key in ("low","R","SE","f","v"):
                        line[side+"_"+key]=best[key]
                line["product4"]=4*line["far_low"]*line["near_low"]
                tops.append(line)
    write("sign-flip-typical.tsv",tops)
    for x in rows:
        if x["low"]>.5 and x["start_z"]<=3:
            print("crossing candidate",x)
    for x in tops:
        if x["product4"]>1:
            print("MET crossing candidate",x)

if __name__=="__main__":
    summarize()
