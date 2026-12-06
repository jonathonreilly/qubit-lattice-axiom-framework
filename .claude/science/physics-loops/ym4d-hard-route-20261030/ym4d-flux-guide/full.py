"""Replay the independent full spatial sums on side three."""
import argparse
from pathlib import Path
import re
import signal
import numpy as np
from analyze import jackknife, pool, resources, write_rows, NAMES

D = 81


def cov(m):
    f = m[..., :D]
    s = m[..., D:4*D].reshape(*m.shape[:-1],D,3)
    products = m[..., 4*D:].reshape(*m.shape[:-1],2,D,3)
    means = np.stack((f[..., :1,None]*s, f[..., :,None]*s[..., :1,:]),axis=-3)
    return products-means


def stream(folder, archive, stem):
    if archive is not None:
        return archive[stem],str(archive[stem+"_log"])
    return np.loadtxt(folder/stem),(folder/(stem+".log")).read_text().strip()


def reduce(m, dirs, picked):
    signed = (cov(m)*dirs).sum(axis=-1)
    side,idx=picked
    return np.concatenate((np.stack((signed[...,0,:].sum(axis=-1)/4,
        signed[...,1,:].sum(axis=-1)/4, signed[...,side,idx]/4,
        m[..., [0,18,1,55]].mean(axis=-1)),axis=-1),
        signed.reshape(*m.shape[:-1],2*D)),axis=-1)


def main(folder, output):
    details,coefs,best=[],[],[]
    (output/"full-blocks").mkdir(exist_ok=True)
    for k in (2300,3000,4000,6000):
        resources()
        archive_file=folder/f"{k}.npz"
        archive=np.load(archive_file) if archive_file.is_file() else None
        save={}
        cell=[]
        for pin in "ZRAD":
            raw,trips={},[]
            for h in (0,1):
                for hot in (0,1):
                    stem=f"{k}_{pin}_{h}_{hot}"
                    data,log=stream(folder,archive,stem)
                    assert data.shape==(16,810) and np.isfinite(data).all()
                    assert int(re.search(r"seed (\d+)",log)[1])==1205600000+10000*k+128*ord(pin)+2*h+hot
                    assert int(re.search(r"free (\d+)",log)[1])>=40
                    assert float(re.search(r"elapsed ([\d.e+-]+)",log)[1])<1200
                    assert int(re.search(r"rss (\d+)",log)[1])<2_000_000_000
                    assert np.max(abs(data[:,:D]))<=1.0000001
                    # The row and column contain the identical anchor pair.
                    assert np.max(abs(data[:,4*D:4*D+3]-data[:,7*D:7*D+3]))<1e-13
                    trips.append(int(re.search(r"trips (\d+)",log)[1]))
                    raw[h,hot]=data
                    save[stem],save[stem+"_log"]=data,log
            training=np.mean([jackknife(raw[0,h],cov)[0] for h in (0,1)],axis=0)
            norms=np.linalg.norm(training,axis=-1)
            dirs=training / np.where(norms==0,1.,norms)[...,None]
            entry=np.unravel_index(norms.argmax(),norms.shape)
            values=[jackknife(raw[1,h],lambda m: reduce(m,dirs,entry)) for h in (0,1)]
            means=np.stack([v[0] for v in values])
            ses=np.stack([v[1] for v in values])
            avg,err=pool(means,ses)
            agree=abs(means[0]-means[1])<=5*np.hypot(*ses)
            if pin=="Z":
                null_ok=min(trips)>0 and agree[:4].all() and (abs(avg[:3])<=5*err[:3]).all()
            for j,name in enumerate(NAMES):
                valid=bool(null_ok and min(trips)>0 and agree[j] and agree[3])
                item=dict(beta=k/1000,n=3,b=1,pin=pin,quantity=name,
                    picked=("P0","i0",f"{entry[0]},{entry[1]}")[j],
                    train=(norms[0].sum(),norms[1].sum(),norms[entry])[j]/4,
                    held=avg[j],se=err[j],low5=avg[j]-5*err[j],high5=avg[j]+5*err[j],
                    cold=means[0,j],cold_se=ses[0,j],hot=means[1,j],hot_se=ses[1,j],
                    limit=1/16,trips_min=min(trips),starts_agree=int(agree[j]),
                    trace_agree=int(agree[3]),null_ok=int(null_ok),usable=int(valid),
                    both_exceed=int(valid and np.all(means[:,j]-5*ses[:,j]>1/16)))
                details.append(item)
                if pin!="Z":
                    cell.append(item)
            vectors=[jackknife(raw[1,h],cov) for h in (0,1)]
            cvec,cerr=pool(np.array([v[0] for v in vectors]),np.array([v[1] for v in vectors]))
            for side in range(2):
                for idx in range(D):
                    j=4+D*side+idx
                    coefs.append(dict(beta=k/1000,pin=pin,side=("row","column")[side],
                        index=idx,dir_x=dirs[side,idx,0],dir_y=dirs[side,idx,1],dir_z=dirs[side,idx,2],
                        train_norm=norms[side,idx],held_signed=avg[j],se=err[j],
                        **{f"held_{a}":v for a,v in zip("xyz",cvec[side,idx])},
                        **{f"se_{a}":e for a,e in zip("xyz",cerr[side,idx])}))
        for name in NAMES:
            best.append(max((r for r in cell if r["quantity"]==name),key=lambda r:r["train"]))
        if archive is None:
            np.savez_compressed(output/"full-blocks"/f"{k}.npz",**save)
        else:
            archive.close()
    write_rows(output,"full-witnesses.tsv",details)
    write_rows(output,"full-selected.tsv",best)
    write_rows(output,"full-coefficients.tsv",coefs)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("blocks",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    signal.alarm(1090)
    resources(True)
    main(args.blocks,args.output)
