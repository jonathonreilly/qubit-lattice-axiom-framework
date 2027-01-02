# maximise lhs/rhs of (A.2) by random hill climbing over test functions and pinned values
import random, sys, time
from t1_lemmaA4 import *
rng = random.Random(7)
t0=time.time()
def pert_unit(v,eps):
    w=[v[i]+eps*rng.gauss(0,1) for i in range(3)]; n=math.sqrt(sum(x*x for x in w)); return tuple(x/n for x in w)
for name,c in [("O3 b=0.2",(0.2,0,0)),("O3 b=1",(1.0,0,0)),("O3 anti b=1",(-1.0,0,0)),("RP2 c2=0.1",(0,0.1,0)),("RP2 c2=-0.1",(0,-0.1,0))]:
    best=None
    for start in range(3):
        pinned={v:randunit(rng) for v in range(2,8)}
        if start==0: pinned={v:(1.0,0.0,0.0) for v in range(2,8)}
        fs=[tuple(complex(rng.gauss(0,1),rng.gauss(0,1)) for _ in range(2)) for _ in range(2)]
        if start==1: fs=[(1+0j,1j),(0.01+0j,0j)]
        r=run(c,pinned,fs,5,10); cur=r['RQ'].real/r['rhs']; eps=0.5
        for it in range(110):
            p2={v:pert_unit(pinned[v],eps) for v in pinned}
            f2=[tuple(z+eps*complex(rng.gauss(0,1),rng.gauss(0,1)) for z in f) for f in fs]
            r2=run(c,p2,f2,5,10); q=r2['RQ'].real/r2['rhs']
            if q>cur: cur,pinned,fs,r=q,p2,f2,r2
            else: eps=max(eps*0.97,0.02)
        if best is None or cur>best[0]: best=(cur,r['RQ'].real,r['rhs'],r['T2'],start)
    print("%-12s max ratio lhs/rhs found = %.4f (lhs=%.4f rhs=%.4f |T|^2=%.3f start=%d) %.0fs"%((name,)+best+(time.time()-t0,))); sys.stdout.flush()
