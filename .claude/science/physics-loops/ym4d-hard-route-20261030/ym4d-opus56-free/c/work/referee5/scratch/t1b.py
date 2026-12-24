import random, sys, time
from t1_lemmaA4 import *
rng = random.Random(1)
t0=time.time()
cases = [("O(3) ferro", (1.0,0,0)), ("O(3) antiferro", (-1.2,0,0)), ("RP2", (0,1.3,0)), ("RP2 anti", (0,-1.3,0)),
         ("mixed", (0.7,-0.9,0.4)), ("mixed2", (-0.5,0.8,-0.6))]
for name,c in cases:
    pinned = {v: randunit(rng) for v in range(2,8)}
    fs = [tuple(complex(rng.gauss(0,1), rng.gauss(0,1)) for _ in range(2)) for _ in range(2)]
    if name in ("RP2","RP2 anti","mixed2"):
        for ng,nphi in ((13,26),(17,34)):
            r = run(c,pinned,fs,ng,nphi)
            print("%-10s ng=%d R(Q,Qb)=%.10f  sumRS-sumD4=%.10f  identity defect=%.2e  A3a defect=%.1e  %.0fs"%(name,ng,r['RQ'].real,(r['SR']-r['D4']).real,abs(r['idn']),r['A3'],time.time()-t0)); sys.stdout.flush()
