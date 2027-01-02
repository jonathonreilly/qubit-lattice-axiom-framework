"""Two full-cube signed witnesses. Check the small cube against resolved coefficients."""
import argparse
import math
from pathlib import Path
import re
import signal
from zipfile import ZipFile
import numpy as np
from analyze import GRID, jackknife, pool, resources, write_rows

KEYS=(2300,2509,2600,2700,3000,4000,6000)


def cov(m):
    return np.stack((m[...,2]-m[...,0]*m[...,1],m[...,5]-m[...,3]*m[...,4]),axis=-1)/4


def main(source,output,available=False):
    archive=ZipFile(source) if source.is_file() else None
    details,selected,trends=[],[],[]
    worst=0.
    for k in KEYS:
        resources()
        keys=[f"{k}_{pin}_{half}_{hot}" for pin in "ZRAD" for half in (0,1) for hot in (0,1)]
        if available and any((key not in archive.namelist() if archive is not None else not (source/"global"/key).is_file()) for key in keys):
            continue
        n,b=GRID[k]
        fine=np.load(output/"full-blocks"/f"{k}.npz") if n==3 else None
        cell=[]
        for pin in "ZRAD":
            raw,trips={},[]
            for half in (0,1):
                for hot in (0,1):
                    stem=f"{k}_{pin}_{half}_{hot}"
                    if archive is None:
                        data=np.loadtxt(source/"global"/stem)
                        log=(source/("full" if n==3 else "blocks")/(stem+".log")).read_text().strip()
                    else:
                        with archive.open(stem) as stream:
                            log=stream.readline().decode()
                            data=np.loadtxt(stream)
                    assert data.shape==(16,7) and np.isfinite(data).all()
                    if fine is not None:
                        # Sum individual face-link products with prescribed unit tangents.
                        m=fine[stem]
                        unit=np.eye(3)[np.arange(81)%3]
                        big_s=(m[:,81:324].reshape(-1,81,3)*unit).sum(axis=(1,2))
                        xf=(m[:,324:567].reshape(-1,81,3)*unit).sum(axis=(1,2))
                        sy=m[:,567::3].sum(axis=1)
                        check=np.column_stack((big_s,m[:,0],xf,m[:,81],m[:,:81].sum(axis=1),sy,
                                               m[:,[0,18,1,55]].mean(axis=1)))
                        worst=max(worst,np.max(abs(check-data)))
                    raw[half,hot]=data
                    trips.append(int(re.search(r"trips (\d+)",log)[1]))
            train=np.mean([jackknife(raw[0,h],cov)[0] for h in (0,1)],axis=0)
            signs=np.where(train<0.,-1.,1.)
            def stat(m):
                return np.concatenate((cov(m)*signs,m[...,6:7]),axis=-1)
            vals=[jackknife(raw[1,h],stat) for h in (0,1)]
            m=np.array([q[0] for q in vals]); se=np.array([q[1] for q in vals])
            avg,err=pool(m,se)
            agree=abs(m[0]-m[1])<=5*np.hypot(*se)
            if pin=="Z":
                null_ok=min(trips)>0 and agree.all() and (abs(avg[:2])<=5*err[:2]).all()
            for j,name in enumerate(("row","column")):
                valid=bool(null_ok and min(trips)>0 and agree[j] and agree[2])
                item=dict(beta=k/1000,n=n,b=b,pin=pin,quantity=name,sign=signs[j],
                    train=abs(train[j]),held=avg[j],se=err[j],low5=avg[j]-5*err[j],
                    high5=avg[j]+5*err[j],cold=m[0,j],cold_se=se[0,j],
                    hot=m[1,j],hot_se=se[1,j],limit=1/16,trips_min=min(trips),
                    starts_agree=int(agree[j]),trace_agree=int(agree[2]),null_ok=int(null_ok),
                    usable=int(valid),both_exceed=int(valid and np.all(m[:,j]-5*se[:,j]>1/16)))
                details.append(item)
                if pin!="Z":
                    cell.append(item)
        if fine is not None:
            fine.close()
        for name in ("row","column"):
            selected.append(max((r for r in cell if r['quantity']==name),key=lambda r:r['train']))
    assert worst<1e-8, worst
    print(f"complete-cube moments vs sums of individual three-site moments: max difference {worst:.3g}")
    for lo,hi in ((2300,2509),(2509,2600),(2300,2600),(2600,2700),(2300,2700)):
        if any(not any(r["beta"]==k/1000 for r in selected) for k in (lo,hi)):
            continue
        for name in ("row","column"):
            for pin in ("selected","A","R","D"):
                group=selected if pin=="selected" else [r for r in details if r["pin"]==pin]
                s,t=[next(r for r in group if r["beta"]==k/1000 and r["quantity"]==name) for k in (lo,hi)]
                delta=t["held"]-s["held"]; err=math.hypot(s["se"],t["se"])
                verdict="unresolved"
                if s["usable"] and t["usable"] and abs(delta)>5*err:
                    verdict="increases" if delta>0 else "decreases"
                trends.append(dict(beta1=lo/1000,beta2=hi/1000,quantity=name,family=pin,
                                   change=delta,se=err,low5=delta-5*err,high5=delta+5*err,trend=verdict))
    if archive is not None:
        archive.close()
    for name,items in (("sums-witnesses",details),("sums-selected",selected),("sums-trend",trends)):
        if items:
            write_rows(output,name+".tsv",items)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("source",type=Path)
    parser.add_argument("output",type=Path)
    parser.add_argument("--available",action="store_true")
    args=parser.parse_args()
    signal.alarm(1090)
    resources(True)
    main(args.source,args.output,args.available)
