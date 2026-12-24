# Strong coupling series of M(u) = <s_p> without p for the Z_2 gauge theory on the whole lattice Z^4, through the polymer form of the lemma:
#   share(u) = sum_C u^|C| Z(L - N(C))/Z(L),  M = share/(u (1 - share)).
# Input: sets14.txt (all closed connected sets through p with at most 14 plaquettes, from zcount.c) and the counts n_16, n_18.
# Then G(v), truncated at 18 plaquettes, is compared with the bound uM/(1+uM) at v = u (1+uM)^(-9).      python3 -I series.py
import sys
from fractions import Fraction as F
from math import log
sets={}
for line in open('sets14.txt'):
    w=line.split(); s=frozenset(tuple(map(int,t.split(','))) for t in w[1:]); sets.setdefault(int(w[0]),[]).append(s)
print({k:len(v) for k,v in sets.items()})
P0=(6,6,6,6,0,1)
assert all(P0 in s for v in sets.values() for s in v)
n={6:4,10:60,12:320,14:1092,16:10984,18:52428}
for k in (6,10,12,14): assert len(set(sets[k]))==len(sets[k])==n[k]
def links(p):
    x=list(p[:4]); a,b=p[4:]
    y=x[:]; y[a]+=1; z=x[:]; z[b]+=1
    return ((*x,a),(*y,b),(*z,a),(*x,b))
def plaqs(l):
    x=list(l[:4]); a=l[4]; out=[]
    for b in range(4):
        if b!=a:
            y=x[:]; y[b]-=1
            for s in (x,y): out.append((*s,min(a,b),max(a,b)))
    return out
def N(C):
    r=set()
    for p in C:
        for l in links(p): r.update(plaqs(l))
    return r
def through(q,size):
    """all closed connected sets of the given size that contain q: image of the list for P0 under a lattice symmetry with P0 -> q"""
    a,b=q[4:]; rest=[m for m in range(4) if m not in (a,b)]; perm=[a,b]+rest       # axis i -> perm[i]
    out=[]
    for s in sets[size]:
        t=[]
        for p in s:
            y=[0]*4
            for i in range(4): y[perm[i]]=p[i]-P0[i]+q[perm[i]]
            A,B=sorted((perm[p[4]],perm[p[5]])); t.append((*y,A,B))
        out.append(frozenset(t))
    return out
cache={}
def thr(q,size):
    if (q,size) not in cache: cache[q,size]=through(q,size)
    return cache[q,size]
def touching(NC,size):
    r=set()
    for q in NC: r.update(thr(q,size))
    return r
cube=sets[6][0]; NC=N(cube); assert len(NC)==54
K6=touching(NC,6); A6=len(K6); A10=len(touching(NC,10)); A12=len(touching(NC,12))
P=0                                                  # ordered incompatible pairs of cubes (equal ones included), at least one touches N(cube)
for c in K6:
    inc=set()
    for q in N(c): inc.update(thr(q,6))
    assert c in inc
    for e in inc: P+= 1 if e in K6 else 2            # (c,e) with e in K6 is met again as (e,c); with e outside count both orders now
print("cube: |N|=54, cubes touching N",A6,", 10-sets",A10,", 12-sets",A12,", ordered incompatible pairs",P)
s10=sum(len(touching(N(C),6)) for C in sets[10]); s12=sum(len(touching(N(C),6)) for C in sets[12])
print("largest |N(C)|/|C| for sizes 6..14:",{k:max(len(N(C))/k for C in sets[k]) for k in sets})
S={6:F(4),10:F(60),12:F(320-4*A6),14:F(1092),16:F(10984-4*A10-s10),18:F(52428)-4*(F(A12)-F(P,2)-F(A6*A6,2))-s12}
print("share(u) =",' + '.join(f"{S[k]} u^{k}" for k in sorted(S)))
# M = share/(u(1-share)) = (1/u)(share + share^2 + share^3 + ...)
mx=18; sh=[F(0)]*(mx+1)
for k,c in S.items(): sh[k]=c
def mul(a,b):
    r=[F(0)]*(mx+1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y and i+j<=mx: r[i+j]+=x*y
    return r
q=mul(sh,sh); q3=mul(q,sh); uM=[a+b+c for a,b,c in zip(sh,q,q3)]
print("u M(u) =",' + '.join(f"{uM[k]} u^{k}" for k in range(mx+1) if uM[k]),"+ O(u^20)")
print("  u      M series thr. u^5, u^9, u^11, u^13, u^15, u^17                          v=u/(1+uM)^9   G(v) thr. 18    bound uM/(1+uM)   ratio   4v^6")
for u in (0.1,0.15,0.2,0.24,0.25,0.28,0.30,0.32,0.34,0.36):
    part=[]; t=0.0
    for k in range(mx+1):
        if uM[k]: t+=float(uM[k])*u**(k-1); part.append(t)
    M=t; v=u*(1+u*M)**-9; G=sum(n[k]*v**k for k in n); b=u*M/(1+u*M)
    print(f"{u:5.2f}  "+' '.join(f"{x:.6f}" for x in part)+f"   {v:.5f}   {G:.6f}   {b:.6f}   {G/b:.4f}  {4*v**6:.6f}")
r=[n[k] for k in (6,10,12,14,16,18)]
print("growth per plaquette (n_18/n_14)^(1/4), (n_16/n_12)^(1/4), (n_18/n_16)^(1/2):",(52428/1092)**.25,(10984/320)**.25,(52428/10984)**.5)
