import slabk, json, sys, time
import numpy as np
Ds=[1,2,3,4,5,6,7,8,9,10,12,14,16,18,20,24,32]
ns=[4,8,12,16,20,24,28,32,36,40,48,56,64,72,80,96,128,160,192]
out={}
t0=time.time()
for D in Ds:
    for n in ns:
        if n<D: continue
        if n>=160 and D>4: continue
        if n>96 and D>16: continue
        d,v,ne=slabk.H1(D,n,parts=True,reduced=True,chunk=2000)
        out["%d,%d"%(D,n)]=[d,v,ne,d-v+ne]
        print("D=%2d n=%3d  H1=%.10f  direct=%.8f var=%.8f neutral=%.8f  [%.0fs]"%(D,n,d-v+ne,d,v,ne,time.time()-t0),flush=True)
        json.dump(out,open("table1.json","w"),indent=1)
