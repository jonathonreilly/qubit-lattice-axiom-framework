# Per-noise-site first-order coefficient at level n: ||h_w||^2 = (1/4) E|sum_l (n/4) f_n(l-w) Y_l|^2,
# coarse field = level 2n only (a lower bound by monotonicity). n=1,2 exact rationals; n=4 float (guide).
import sys
from fractions import Fraction as Fr
from collections import defaultdict
from common import Y_terms, add, sub
from levels import fn_stencils
fs = fn_stencils(16)
def corr_stencil(f, exact=True):
    C = defaultdict(lambda: Fr(0) if exact else 0.0)
    items = list(f.items()) if exact else [(k,float(v)) for k,v in f.items()]
    for x,a in items:
        for y,b in items:
            C[sub(y,x)] += a*b
    return dict(C)
def site_coeff(n, exact=True):
    f = fs[n]; fc = fs[2*n]
    Cc = corr_stencil(fc, exact)        # (f_{2n}^2)(d)
    pref = (Fr(2*n)**2/16) if exact else (2*n)**2/16
    def cov(l1,l2):
        (x,m),(y,k)=l1,l2
        if m!=k: return 0
        return pref*Cc.get(sub(x,y),0)
    mu=0
    terms=[]
    for y,v in f.items():
        c = (Fr(n,4)*v) if exact else n/4*float(v)
        for s,li,lj in Y_terms((y,mu)):
            terms.append((c*s,li,lj))
    # merge identical (li,lj) pairs
    d=defaultdict(lambda: 0)
    for c,li,lj in terms: d[(li,lj)]+=c
    terms=[(c,li,lj) for (li,lj),c in d.items() if c!=0]
    tot=0
    for c1,i,j in terms:
        for c2,k,l in terms:
            tot += c1*c2*6*(cov(i,k)*cov(j,l)-cov(i,l)*cov(j,k))
    return tot/4, len(terms)
for n,ex in [(1,True),(2,True),(4,False)]:
    val,nt = site_coeff(n,ex)
    print(f"n={n}: terms={nt}, ||h_w||^2 (coarse=level {2*n} only) = {val} = {float(val):.6e}; n^4*||h_w||^2 = {float(val)*n**4:.5f}", flush=True)
