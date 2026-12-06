"""Serial, atomic capture of 16-sweep sufficient statistics and resource receipts."""
from pathlib import Path
from itertools import product
import os
import subprocess
import sys
sys.tracebacklimit = 0
import time
import numpy as np

scratch = Path(sys.argv[1])
data = Path("data")
data.mkdir(exist_ok=True)
if os.getpriority(os.PRIO_PROCESS, 0) < 1:
    raise RuntimeError("requires positive nice")
for side, member in [(4, 18), (6, 22), (8, 35)]:
    with np.load(f"../ym4d-gbn-adv/data/b230_L{side}/test_{member:02d}.npz") as source:
        np.savetxt(scratch / f"params{side}", source["params"].ravel(), fmt="%.17g")

def run(l, beta, n, family, draw=0, repeat=0, stratified=False, temper=False, longer=False):
    label = f"{beta}_{n}_{l}_{family}_{draw:02d}_{repeat}"
    dest = (Path("exchange-long") if longer else Path("exchange") if temper else Path("sectors") if stratified else data) / (label + ".npz")
    dest.parent.mkdir(exist_ok=True)
    if dest.exists():
        return
    if "STOP_UTC_EPOCH" in os.environ and time.time()+120>int(os.environ["STOP_UTC_EPOCH"]):
        raise SystemExit("campaign wall budget: no new split")
    start = time.monotonic()
    cmd = [scratch/"slab", str(l), str(beta), str(n), family, str(draw),
           str(repeat), scratch/f"params{l}"]
    args = cmd+["8"] if stratified else cmd
    if temper:
        args=[scratch/"temper",str(l),str(beta),str(n),str(repeat)]
        if family=="T":args.append(str(draw))
        if longer:args.append("long")
    with (scratch/"moments").open("w") as out:
        result = subprocess.run(args, stdout=out, stderr=subprocess.PIPE, text=True, timeout=1120)
    if result.returncode:
        print(label, result.stderr, flush=True)
        raise SystemExit("sampler stopped; partial split discarded")
    raw = np.loadtxt(scratch/"moments")
    blocks = 2048 if longer else 32 if family=="T" and not temper else 128
    width = 51 if family=="T" else 31
    if stratified:
        raw=raw.reshape(8,2,blocks,width+3)
        assert np.all(raw[:,:,:,0]==np.arange(8)[:,None,None])
        raw=raw[:,:,:,1:]
        for sector in range(8):
            assert np.all(raw[sector,:,:,-3:]==[1-2*((sector>>a)&1) for a in range(3)])
    else:
        raw=raw.reshape(2,blocks,width+2)
    assert np.isfinite(raw).all() and np.all(raw[...,1]==np.arange(blocks))
    assert np.all(raw[...,0]==np.arange(2)[:,None])
    assert np.all(raw[...,6:10]>0)
    tmp = dest.with_suffix(".partial.npz")
    np.savez_compressed(tmp, moments=raw[...,2:], receipt=result.stderr)
    tmp.replace(dest)
    print("DONE", label, round(time.monotonic()-start, 2), result.stderr.splitlines()[-1], flush=True)

if sys.argv[2:]==["temper-long"]:
    for b,n in product((300,260,230),(1,2,4)):
        run(4,b,n,"R",temper=True,longer=True)
elif len(sys.argv)==4 and sys.argv[2]=="extra-ends" and sys.argv[3] in ("E","J"):
    for n,b,l in product((1,) if sys.argv[3]=="J" else (1,2,4),(300,230,260),(4,6,8)):
        run(l,b,n,sys.argv[3],stratified=True)
elif sys.argv[2:]==["temper-drawn"]:
    subprocess.run([sys.executable,"exchange_reduce.py"],check=True)
    for n,j in product((1,2,4),range(24)):
        run(4,300,n,"T",j,temper=True)
    subprocess.run([sys.executable,"exchange_reduce.py"],check=True)
elif sys.argv[2:]==["temper"]:
    for b,l,n in product((300,230,260),(4,6,8),(1,2,4)):
        run(l,b,n,"R",temper=True)
elif sys.argv[2:]==["sectors-fixed"]:
    for f in "RFABC":
        for b,n,l in product((300,230,260),(1,2,4),(4,6,8)):
            if f!="F" or l==4:
                run(l,b,n,f,stratified=True)
elif len(sys.argv)==4 and sys.argv[2]=="sectors-typical":
    l=int(sys.argv[3])
    if l==6:
        subprocess.run(["clang++","-O3","-std=c++17","check.cpp","-o",scratch/"check"],check=True)
        subprocess.run([scratch/"check"],check=True)
        subprocess.run([sys.executable,"exchange_reduce.py"],check=True)
    if l==4:
        from sector_reduce import collect_fixed
        collect_fixed()
        subprocess.run([sys.executable, "check_sectors.py"], check=True)
    for b,n,j in product((300,230,260),(1,2,4),range(24)):
        run(l,b,n,"T",j,stratified=True)
    from sector_reduce import collect_typical
    collect_typical()
    if l==8:subprocess.run([sys.executable,"verdicts.py"],check=True)
elif sys.argv[2:]==["extra-typical"]:
    for b,n,l,j in product((300,230,260),(1,2,4),(6,8),range(24)):
        run(l,b,n,"T",j)
elif len(sys.argv)>2:
    for spec in sys.argv[2:]:
        b,n,l,f = spec.split("_")
        for j in range(24 if f=="T" else 1):
            run(int(l),int(b),int(n),f,j,1)
else:
    # First cover the grid with the old crossing family, then test the other ends.
    for f in "RFABC":
        for b,n,l in product((300,230,260),(1,2,4),(4,6,8)):
            if f!="F" or l==4:
                run(l,b,n,f)
    for b,n,j in product((300,230,260),(1,2,4),range(24)):
        run(4,b,n,"T",j)
