"""Replay the frozen selection from block means. Run under locked.sh."""
import argparse
import csv
from zipfile import ZipFile
import math
import os
from pathlib import Path
import re
import resource
import signal
import subprocess
import numpy as np


GRID = {2300: (3, 1), 2558: (6, 2), 2708: (8, 3),
        3000: (3, 1), 4000: (3, 1), 6000: (3, 1), 2509: (6, 2), 2600: (8, 3), 2700: (11, 4)}
NAMES = ("row", "column", "entry")


def resources(start=False):
    pressure = subprocess.check_output(["memory_pressure", "-Q"], text=True)
    pct = int(re.search(r"free percentage: (\d+)", pressure)[1])
    if pct < (50 if start else 40) or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= 2e9:
        raise RuntimeError("memory limit")
    if os.getpriority(os.PRIO_PROCESS, 0) < 1:
        raise RuntimeError("positive nice required")


def read_stream(folder, stem):
    if (folder / stem).is_file():
        values = np.loadtxt(folder / stem)
        log = (folder / (stem + ".log")).read_text()
    else:
        with ZipFile(folder / (stem.split("_")[0] + ".zip")) as archive:
            with archive.open(stem) as stream:
                log = stream.readline().decode()
                values = np.loadtxt(stream)
    assert values.shape == (64, 64) and np.isfinite(values).all()
    return values, int(re.search(r"trips (\d+)", log)[1])


def cov_mean(m):
    f = m[..., :4]
    s = m[..., 4:16].reshape(*m.shape[:-1], 4, 3)
    sf = m[..., 16:].reshape(*m.shape[:-1], 4, 4, 3)
    return sf - f[..., :, None, None] * s[..., None, :, :]


def choose(c):
    norms = np.linalg.norm(c, axis=-1)
    directions = c / np.where(norms == 0, 1., norms)[..., None]
    p = norms.sum(axis=1).argmax()
    i = norms.sum(axis=0).argmax()
    e = np.unravel_index(norms.argmax(), norms.shape)
    return directions, (p, i, e)


def estimator(m, dirs, indices):
    signed = np.sum(cov_mean(m) * dirs, axis=-1)
    p, i, (ep, ei) = indices
    return np.concatenate((
        np.stack((signed[..., p, :].sum(axis=-1)/4,
                  signed[..., :, i].sum(axis=-1)/4,
                  signed[..., ep, ei]/4,
                  m[..., :4].mean(axis=-1)), axis=-1),
        signed.reshape(*m.shape[:-1], 16)), axis=-1)


def jackknife(raw, statistic):
    full = statistic(raw.mean(axis=0))
    errors = []
    for groups in (8, 16):
        batch = raw.reshape(groups, -1, raw.shape[-1]).mean(axis=1)
        left = statistic((groups * raw.mean(axis=0) - batch) / (groups-1))
        errors.append(left.std(axis=0, ddof=1) * ((groups-1)/math.sqrt(groups)))
        estimate = groups*full - (groups-1)*left.mean(axis=0)
    return estimate, np.maximum(*errors)


def pool(values, errors):
    return values.mean(axis=0), np.hypot(*errors)/2


def write_rows(folder, filename, rows):
    with (folder / filename).open("w", newline="") as fp:
        writer = csv.DictWriter(fp, rows[0].keys(), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def analyze(folder, output, available=False):
    details, coefficients, trends, winners = [], [], [], []
    for k, (n,b) in GRID.items():
        resources()
        if available and not all((folder / f"{k}_{p}_{h}_{t}").is_file()
                                 for p in "ZRAD" for h in (0,1) for t in (0,1)):
            continue
        current = []
        for pin in ("Z","R","A","D"):
            raw, trips = {}, []
            for h in (0, 1):
                for hot in (0, 1):
                    raw[h,hot], count = read_stream(folder, f"{k}_{pin}_{h}_{hot}")
                    trips.append(count)
            training = np.mean([jackknife(raw[0,h], cov_mean)[0] for h in (0,1)], axis=0)
            dirs, inds = choose(training)
            hold = [jackknife(raw[1,h], lambda m: estimator(m, dirs, inds)) for h in (0,1)]
            mean = np.array([v for v,_ in hold])
            se = np.array([e for _,e in hold])
            avg, err = pool(mean,se)
            agrees = abs(mean[0]-mean[1]) <= 5*np.hypot(*se)
            trained = np.linalg.norm(training, axis=-1)
            score = [trained[inds[0],:].sum()/4, trained[:,inds[1]].sum()/4, trained[inds[2]]/4]
            if pin == "Z":
                null_ok = min(trips)>0 and agrees[:4].all() and (abs(avg[:3]) <= 5*err[:3]).all()
            for j,name in enumerate(NAMES):
                budget = 1/(16*b**3) if j==2 else 1/16
                valid = bool(null_ok and min(trips)>0 and agrees[j] and agrees[3])
                excess = valid and bool(np.all(mean[:,j]-5*se[:,j] > budget))
                item = dict(beta=k/1000, n=n, b=b, pin=pin, quantity=name,
                            picked=str(inds[j]) if j<2 else f"{inds[2][0]},{inds[2][1]}",
                            train=score[j], held=avg[j], se=err[j],
                            low5=avg[j]-5*err[j], high5=avg[j]+5*err[j],
                            cold=mean[0,j], cold_se=se[0,j], hot=mean[1,j], hot_se=se[1,j],
                            limit=budget, trips_min=min(trips), starts_agree=int(agrees[j]),
                            trace_agree=int(agrees[3]), null_ok=int(null_ok), usable=int(valid),
                            both_exceed=int(excess))
                details.append(item)
                if pin!="Z":
                    current.append(item)
            vectors=[jackknife(raw[1,h],cov_mean) for h in (0,1)]
            cvec,cerr=pool(np.array([v[0] for v in vectors]),np.array([v[1] for v in vectors]))
            for p in range(4):
                for i in range(4):
                    j=4+4*p+i
                    coefficients.append(dict(beta=k/1000, pin=pin, face=p, link=i,
                        **{f"dir_{a}":v for a,v in zip("xyz",dirs[p,i])},
                        train_norm=trained[p,i], held_signed=avg[j], se=err[j],
                        **{f"held_{a}":v for a,v in zip("xyz",cvec[p,i])},
                        **{f"se_{a}":e for a,e in zip("xyz",cerr[p,i])},
                        cold=mean[0,j], cold_se=se[0,j], hot=mean[1,j], hot_se=se[1,j]))
        for name in NAMES:
            winners.append(max((r for r in current if r["quantity"]==name),key=lambda r:r["train"]))
    for k1,k2 in ((2300,2509),(2509,2600),(2600,2700),(2300,2700),(2300,2600),(2300,2558),(2558,2708),(2300,2708)):
        if any(not any(r["beta"]==k/1000 for r in winners) for k in (k1,k2)):
            continue
        for name in NAMES:
            for pin in ("selected","R","A","D"):
                src = winners if pin=="selected" else [r for r in details if r["pin"]==pin]
                a,b = [next(r for r in src if r["beta"]==k/1000 and r["quantity"]==name)
                       for k in (k1,k2)]
                diff=b["held"]-a["held"]
                error=math.hypot(a["se"],b["se"])
                usable=a["usable"] and b["usable"]
                res = "unresolved"
                if usable and abs(diff)>5*error:
                    res = "increases" if diff>0 else "decreases"
                trends.append(dict(beta1=k1/1000,beta2=k2/1000,quantity=name,family=pin,
                                   pin1=a["pin"],pin2=b["pin"],change=diff,se=error,
                                   low5=diff-5*error,high5=diff+5*error,trend=res))
    for filename,rows in [("witnesses.tsv",details),("coefficients.tsv",coefficients),
                          ("selected.tsv",winners),("trend.tsv",trends)]:
        if rows:
            write_rows(output,filename,rows)


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("blocks",type=Path)
    parser.add_argument("output",type=Path)
    parser.add_argument("--available",action="store_true")
    args=parser.parse_args()
    signal.alarm(1090)
    resources(True)
    analyze(args.blocks,args.output,args.available)
