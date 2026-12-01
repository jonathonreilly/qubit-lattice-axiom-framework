"""Check archived diagnostics and reconstruct held-out witnesses by scalar contraction."""
import csv
from pathlib import Path
from zipfile import ZipFile
import math
import re
import signal
import numpy as np
from analyze import GRID, resources


def read_table(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def scalar_stat(raw, terms, batches):
    size = len(raw)
    # Each summand uses a separate marked score. Contract it before forming a covariance.
    columns = []
    for face, link, direction in terms:
        lo = 4 + 3*link
        prod = 16 + 12*face + 3*link
        columns.append(np.column_stack((raw[:, face], raw[:, lo:lo+3] @ direction,
                                        raw[:, prod:prod+3] @ direction)))
    batch = np.stack(columns).reshape(len(terms),batches,size//batches,3).mean(axis=2)
    def statistic(m):
        return (m[...,2] - m[...,0]*m[...,1]).sum()/4
    full = statistic(batch.mean(axis=1))
    leaves = [statistic(np.delete(batch, group, axis=1).mean(axis=1)) for group in range(batches)]
    pseudovalues = batches*full-(batches-1)*np.array(leaves)
    return pseudovalues.mean(), pseudovalues.std(ddof=1)/math.sqrt(batches)


def check_full(base):
    """Contract to a scalar before the covariance, or sum its vector blocks."""
    declared=read_table(base/"full-witnesses.tsv")
    directions=read_table(base/"full-coefficients.tsv")
    worst=0.
    for k in (2300,3000,4000,6000):
        resources()
        with np.load(base/"full-blocks"/f"{k}.npz") as z:
            for pin in "ZRAD":
                dirs=np.zeros((2,81,3))
                for row in directions:
                    if row["pin"]==pin and float(row["beta"])==k/1000:
                        dirs[int(row["side"]=="column"),int(row["index"])]=[
                            float(row["dir_"+axis]) for axis in "xyz"]
                for row in declared:
                    if row["pin"]!=pin or float(row["beta"])!=k/1000:
                        continue
                    which=row["quantity"]
                    if which=="entry":
                        side,idx=map(int,row["picked"].split(","))
                        indices=[idx]
                    else:
                        side=int(which=="column")
                        indices=np.arange(81)
                    for hot,label in enumerate(("cold","hot")):
                        raw=z[f"{k}_{pin}_1_{hot}"]
                        if side==0:
                            # One face, so sum its directed scores first.
                            scores=raw[:,81:324].reshape(16,81,3)[:,indices]
                            s=(scores*dirs[0,indices]).sum(axis=(1,2))[:,None]
                            f=raw[:,:1]
                            pairs=raw[:,324:567].reshape(16,81,3)[:,indices]
                        else:
                            # Each face can choose a different tangent at the anchor.
                            s=raw[:,81:84] @ dirs[1,indices].T
                            f=raw[:,indices]
                            pairs=raw[:,567:810].reshape(16,81,3)[:,indices]
                        prod=(pairs*dirs[side,indices]).sum(axis=(1,2))
                        def plug(mask):
                            return (prod[mask].mean()-(s[mask].mean(axis=0)*f[mask].mean(axis=0)).sum())/4
                        central=plug(np.arange(16))
                        errs=[]
                        for groups in (8,16):
                            labels=np.arange(16)*groups//16
                            pseudo=np.array([groups*central-(groups-1)*plug(labels!=j) for j in range(groups)])
                            errs.append(pseudo.std(ddof=1)/math.sqrt(groups))
                        worst=max(worst,abs(pseudo.mean()-float(row[label])),abs(max(errs)-float(row[label+"_se"])))
                    lo=min(float(row[l])-5*float(row[l+"_se"]) for l in ("hot","cold"))
                    assert bool(int(row["both_exceed"]))==(bool(int(row["usable"])) and lo>1/16)
    assert worst<1e-10,worst
    return worst


def main():
    signal.alarm(1090)
    resources(True)
    base=Path(__file__).parent
    rows=read_table(base/"witnesses.tsv")
    cs=read_table(base/"coefficients.tsv")
    assert len(rows)==12*len(GRID) and len(cs)==64*len(GRID)
    for c in cs+read_table(base/"full-coefficients.tsv"):
        projection=sum(float(c["dir_"+axis])*float(c["held_"+axis]) for axis in "xyz")
        assert abs(projection-float(c["held_signed"]))<1e-10
    total=0
    floor,peak,wall,min_trips=100,0,0,10**10
    max_diff=0
    all_sectors=[]
    for k,(n,b) in GRID.items():
        resources()
        with ZipFile(base/"blocks"/f"{k}.zip") as z:
            assert len(z.namelist())==16 and z.testzip() is None
            for pin in "ZRAD":
                block={}
                for h in range(2):
                    for hot in range(2):
                        with z.open(f"{k}_{pin}_{h}_{hot}") as fp:
                            log=fp.readline().decode()
                            table=np.loadtxt(fp)
                        seed=re.search(r"seed (\d+)",log)[1]
                        assert int(seed)==205600000+10000*k+128*ord(pin)+2*h+hot
                        count=int(re.search(r"trips (\d+)",log)[1])
                        free,rss,sec=re.search(r"free (\d+) rss (\d+) elapsed ([\d.e+-]+)",log).groups()
                        floor=min(floor,int(free)); peak=max(peak,int(rss)); wall=max(wall,float(sec))
                        min_trips=min(min_trips,count)
                        sectors=list(map(int,re.search(r"sectors ([0-9 ]+) free",log)[1].split()))
                        widths = (16,32,48) if n==11 else ({3:512,6:128,8:128}[n],)
                        assert len(sectors)==8 and sum(sectors) in [64*w for w in widths]
                        all_sectors.append(sum(s>0 for s in sectors))
                        assert table.shape==(64,64) and np.isfinite(table).all()
                        assert np.abs(table[:,:4]).max()<=1.0000001
                        assert np.linalg.norm(table[:,4:16].reshape(-1,3),axis=1).max()<=k/1000+1e-9
                        block[h,hot]=table
                        total+=1
                cell=[r for r in rows if float(r["beta"])==k/1000 and r["pin"]==pin]
                coeff=[r for r in cs if float(r["beta"])==k/1000 and r["pin"]==pin]
                for r in cell:
                    terms=[]
                    for c in coeff:
                        p,i=int(c["face"]),int(c["link"])
                        key={"row":str(p),"column":str(i),"entry":f"{p},{i}"}[r["quantity"]]
                        if key==r["picked"]:
                            direction=np.array([float(c["dir_"+a]) for a in "xyz"])
                            assert abs(np.linalg.norm(direction)-1)<1e-10
                            terms.append((p,i,direction))
                    assert len(terms)==(1 if r["quantity"]=="entry" else 4)
                    for hot,name in enumerate(("cold","hot")):
                        vals=[scalar_stat(block[1,hot],terms,g) for g in (8,16)]
                        max_diff=max(max_diff, abs(vals[1][0]-float(r[name])),
                                     abs(max(v[1] for v in vals)-float(r[name+"_se"])))
                    assert float(r["limit"])==1/(16*(b**3 if r["quantity"]=="entry" else 1))
    assert floor>=40 and peak<2_000_000_000 and wall<1200 and max_diff<1e-11
    print(f"streams={total} blocks={64*total} min_free_percent={floor} max_rss_bytes={peak}")
    print(f"max_sampler_seconds={wall} min_round_trips={min_trips} min_occupied_sectors={min(all_sectors)}")
    print(f"heldout_scalar_reconstruction_max_error={max_diff:.3g}")
    print(f"full_spatial_scalar_reconstruction_max_error={check_full(base):.3g}")
    print("Verified stream dimensions, seeds, checksums, normalized traces, scores, budgets and signed held-out start estimates/SEs.")


if __name__=="__main__":
    main()
