# Guide only (floating point Monte Carlo, not a proof step).
import numpy as np, sys
b=float(sys.argv[1]); law=int(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[3]))
# sites of {-1..4}^2 ; plaquette P={(1,1),(2,1),(2,2),(1,2)}
P=[(1,1),(2,1),(2,2),(1,2)]
if law==1:
    sites=[(x,y) for x in range(0,4) for y in range(0,4)]
    free=set(P)
    pin={}
    eps={(1,1):1,(2,1):-1,(2,2):1,(1,2):-1}
    for (x,y) in sites:
        if (x,y) in free: continue
        # pin = sign of its plaquette neighbour (corners: +1)
        nb=[p for p in P if abs(p[0]-x)+abs(p[1]-y)==1]
        pin[(x,y)]=eps[nb[0]] if nb else 1
else:
    sites=[(x,y) for x in range(-1,5) for y in range(-1,5)]
    free=set((x,y) for x in range(0,4) for y in range(0,4))
    pin={s:1 for s in sites if s not in free}
def strength(u,v):
    return b/4 if (u in P and v in P) else b
q={}
for s in sites:
    if s in free: v=rng.normal(size=4); q[s]=v/np.linalg.norm(v)
    else: q[s]=np.array([pin[s],0,0,0.])
nbrs={s:[(s[0]+dx,s[1]+dy) for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)) if (s[0]+dx,s[1]+dy) in q] for s in sites}
def field(s): return sum(strength(s,t)*q[t] for t in nbrs[s])
fl=sorted(free); cnt=0; tot=0; sh_acc=0
for sweep in range(40000):
    for s in fl:
        h=field(s); prop=q[s]+rng.normal(size=4)*0.3/np.sqrt(1+b/10); prop/=np.linalg.norm(prop)
        if np.log(rng.random())< h@prop-h@q[s]: q[s]=prop
    if sweep>4000 and sweep%10==0:
        y=[q[p] for p in P]; sh=(y[0]@y[1]+y[2]@y[3])/2; sv=(y[1]@y[2]+y[3]@y[0])/2
        bad = max(sh,sv) > 0.5+0.5/b
        cnt+=bad; tot+=1; sh_acc+=sh
print('b',b,'law',law,'P(bad)~',cnt/tot,'mean s_h',sh_acc/tot)
