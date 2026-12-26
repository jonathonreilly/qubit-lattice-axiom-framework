"""Finite shared-disclosure and reflection diagnostics. Python 3, no Wilson data."""
from fractions import Fraction as F
from itertools import product
from math import prod, log, exp

# Positive reversible chain on a ring with nonuniform equilibrium weights.
T = ((F(4,5), F(1,5)), (F(1,3), F(2,3)))
def mul(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*B)) for r in A)
M = [((1,0),(0,1))]
for _ in range(8):
    M.append(mul(M[-1],T))
def trace(A):
    return A[0][0]+A[1][1]
ring = {x: prod(T[a][b] for a,b in zip(x,x[1:]+x[:1]))/trace(M[8])
        for x in product(range(2),repeat=8)}
assert sum(ring.values())==1
def k(x,u,y):
    return M[2][u][y]*M[4][y][x]/M[6][u][x]
def w(x,u,z):
    return T[u][z]*M[5][z][x]/M[6][u][x]
def add(d,c,v):
    d[c]=d.get(c,0)+v
P,fill,Q={},{},{}
for r,mass in ring.items():
    x,v,u,h,y=r[:5]
    add(P,(x,v,u,h),mass)
    for z in range(2):
        add(Q,(x,v,u,z,y),mass*w(x,u,z))
        add(fill,(x,v,u,z),mass*w(x,u,z))
assert P==fill   # All first-arm data and W have the ordinary joint law.
for key,z in Q.items():
    x,v,u,h,y=key
    assert z==P[(x,v,u,h)]*k(x,u,y)
def flag(x,v,u,h):
    return (x+v+u+h)!=2
def coeff(v,u):
    # Two deterministic input signs. Fresh signs on the output channel.
    return (1 if u else -1, 1 if u!=v else -1)
# Predictors on the actual selected prefixes. The second can be deterministic.
pol={}
for (x,v,u,h),mass in P.items():
    if flag(x,v,u,h):
        s=coeff(v,u)
        for j in range(2):
            key=(x,v,h,s[:j])
            a,b=pol.get(key,(0,0))
            pol[key]=(a+s[j]*mass,b+mass)
def signs(x,v,u,h):
    if not flag(x,v,u,h): return (0,)*4
    s=coeff(v,u)
    out=[]
    for j in range(2):
        a,b=pol[x,v,h,s[:j]]
        p=a/b
        out.append((s[j]-p)/(1+abs(p)))
    return (1,out[0],out[1],out[0]*out[1])
for x,v,h in product(range(2),repeat=3):
    for d in (1,2,3):
        assert sum(P[x,v,u,h]*signs(x,v,u,h)[d] for u in range(2))==0
p=sum(m for a,m in P.items() if flag(*a))
def averaged(x,v,u):
    return [sum(w(x,u,h)*signs(x,v,u,h)[d] for h in range(2)) for d in range(4)]
def gram(l):
    ans=[0]*4
    for r,mass in ring.items():
        left=averaged(*r[:3])
        right=averaged(*(r[(4+l-i)%8] for i in range(3)))
        for i in range(4):
            ans[i]+=mass*left[i]*right[i]
    return ans
def gen(g,t):
    return g[0]+(g[1]+g[2])*t+g[3]*t*t
g0,g2,g4=map(gram,(0,2,4))
for i in range(4):
    assert g0[i]>=0 and g2[i]>=0 and g4[i]>=0
    assert g2[i]**2<=g0[i]*g4[i]
assert p**2<=min(g[0] for g in (g0,g2,g4))
# At the opposite cut one squares only after averaging the extra pins.
far=[0]*4
for x,y in product(range(2),repeat=2):
    tot=sum(m for (a,v,u,h,b),m in Q.items() if (a,b)==(x,y))
    for i in range(4):
        far[i]+=sum(m*signs(a,v,u,h)[i] for (a,v,u,h,b),m in Q.items()
                    if (a,b)==(x,y))**2/tot
assert far==g4 and far[1]>0
for d in (2,3,7,101):
    # Reference is a different probability on each pin fiber.
    alpha=d/(d-1)
    costs=[]
    for x,v,u,h in P:
        if flag(x,v,u,h):
            ref=(2+x+v+2*h)/9
            costs.append(log(sum(float(k(x,u,y))**alpha*(ref if y else 1-ref)**(1-alpha)
                                 for y in (0,1)))/(alpha-1))
    z1=F(1,2*d-1)
    assert gen(g4,z1)<=float(p)*exp(max(costs)/d)
    assert gen(g2,z1/3)**2<=gen(g0,z1/9)*gen(g4,z1)
# Conditioning each arm on an actual bridge rather than a redraw would
# change the target Y law. Check a conditional probability on the chain.
pr=sum(m for r,m in ring.items() if r[0]==r[2]==r[3]==r[4]==0)
base=sum(m for r,m in ring.items() if r[0]==r[2]==r[3]==0)
assert pr/base!=k(0,0,0)
print("199 full-arm filling, separate pins, flag, conditional reference and corrupted bridge passed")
