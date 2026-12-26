"""Run the fixed design. Each archive is installed only after both chains finish."""
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "ym4d-gbn-guide"))
from analyze import select

DATA = ROOT / "data"
BETAS = [200, 230, 260, 300, 160]
SIDES = [4, 6, 8]


def label(b, side, end):
    return f"b{b}_L{side}_e{end:02}"


def archive(path, **arrays):
    tmp = path.with_suffix(".partial.npz")
    np.savez_compressed(tmp, **arrays)
    tmp.replace(path)


def sample(scratch, b, side, end, phase):
    stem = label(b, side, end)
    dest = DATA / f"{stem}_{phase}.npz"
    if dest.exists():
        return
    cmd = [str(scratch / "scan"), str(side), str(b), str(end), phase]
    if phase == "test":
        with np.load(DATA / f"{stem}_train.npz") as src:
            np.savetxt(scratch / "fit.txt", np.r_[src["a"], src["v"]], fmt="%.17g")
        cmd.append(str(scratch / "fit.txt"))
    start = time.monotonic()
    print("START", stem, phase, time.strftime("%FT%TZ", time.gmtime()), flush=True)
    raw = scratch / "blocks"
    with raw.open("w") as stream:
        subprocess.run(cmd, stdout=stream, check=True, timeout=1150)
    with raw.open() as stream:
        p,n,count = map(int, stream.readline().split())
        width = (p+n+p*n+p*p if phase == "train" else 4)
        blocks = np.loadtxt(stream).reshape(2, count//32, 2+width)
    assert count == (2048 if phase=="train" else 8192) and p==16
    assert np.array_equal(blocks[:,:,0], np.broadcast_to([[0],[1]],blocks.shape[:2]))
    assert np.all(blocks[:,:,1]==np.arange(count//32)) and np.isfinite(blocks).all()
    data = blocks[:,:,2:]
    if phase == "train":
        train = data.mean(axis=1, keepdims=True)
        a,v,rank = select(train,p,n)
        archive(dest,p=p,n=n,train=train,a=a,v=v,rank=rank)
    else:
        assert np.all(data[:,:,3]>0)
        archive(dest,held=data)
    print("DONE", stem, phase, f"{time.monotonic()-start:.2f}s", flush=True)


def design(scratch):
    DATA.mkdir(exist_ok=True)
    for side in SIDES:
        for b in BETAS:
            fixed = list(range(4)) if b!=160 or side==8 else []
            extra = list(range(4,16)) if b in (160,230) else []
            for end in fixed + extra:
                sample(scratch,b,side,end,"train")
            ranking = []
            for end in extra:
                with np.load(DATA / f"{label(b,side,end)}_train.npz") as f:
                    ranking.append((end,float(f["rank"])))
            ranking.sort(key=lambda row:(-row[1],row[0]))
            if ranking:
                print("RANK", b,side,ranking,flush=True)
            for end in fixed + [e for e,_ in ranking[:2]]:
                sample(scratch,b,side,end,"test")
            print("CELL DONE",b,side,flush=True)


if __name__=="__main__":
    design(Path(sys.argv[1]))
