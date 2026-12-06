# Visiting sets of noise registers on the ridge geometry (cell side b=16, cells [16c,16c+16)^4).
# A plaquette is owned by the cell containing its base. Noise xi_{n,mu}(w) is read by every plaquette
# having a direction-mu link based at y with |y-w|_1 <= n-1 (support of f_n(P)).
from collections import Counter
from common import plaq_links, add, sub, E
from levels import fn_stencils, plaq
b=16
def owner(z): return tuple((c//b) for c in z)
def readers(n,mu,w,fst):
    cells=set()
    for y in fst:
        yy=add(w,y)
        for nu in range(4):
            if nu==mu: continue
            m,k=min(mu,nu),max(mu,nu)
            for base in (yy, sub(yy,E(nu))):
                cells.add(owner(base))
    return cells
fs=fn_stencils(8)
z=(2,2,0,0)
P={"p1 (ridge)":plaq(z,0,1),"p1-e4 (across face)":plaq((2,2,0,-1),0,1),"p1-e3-e4 (across ridge)":plaq((2,2,-1,-1),0,1)}
for name,L in P.items(): print(name,"owner cell",owner(L[0][1][0]))
# level-1 noises on the links of p1
for c,(x,mu) in P["p1 (ridge)"]:
    print(" level-1 noise on link",(x,mu),"visits",sorted(readers(1,mu,x,{(0,0,0,0):1})))
# shared registers between p1 and p1-e4 at levels 2,4,8
for n in (2,4,8):
    f=fs[n]
    def touched(L):
        s=set()
        for c,(x,mu) in L:
            for y in f: s.add((mu,sub(x,y)))
        return s
    A=touched(P["p1 (ridge)"]); B=touched(P["p1-e4 (across face)"]); Cc=touched(P["p1-e3-e4 (across ridge)"])
    sh=A&B; sh2=A&Cc
    sizes=Counter(len(readers(n,mu,w,f)) for (mu,w) in sh)
    print(f"level {n}: registers read by p1 and p1-e4: {len(sh)} (visiting-set sizes {dict(sizes)}); by p1 and p1-e3-e4: {len(sh2)}; max visiting set {max(len(readers(n,mu,w,f)) for (mu,w) in A)}")
