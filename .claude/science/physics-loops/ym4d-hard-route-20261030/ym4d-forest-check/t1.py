import time
from walks import *
g = G((0,1))
u = ((0,0,0,0),0)
assert g.sel(u)
t=time.time()
tot={}
for f in g.arcs_out(u):
    r = closed_counts(g,f,10)
    for m,c in r.items(): tot[m]=tot.get(m,0)+c
print("C_m unmarked", tot, time.time()-t)
t=time.time()
tot0={}
for f in g.arcs_out(u):
    r = closed_counts(g,f,12,marked=True)
    for m,d in r.items(): tot0[m]=tot0.get(m,0)+d.get(0,0)
print("C0_m", tot0, time.time()-t)
