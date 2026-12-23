# Own exact computation for (X4).  Integers / rationals only for the trace part.
# H = d^* d on one-cochains of Z^4 (per colour).  D = pinching to equal direction and equal parity.
from fractions import Fraction as Fr
from itertools import product
import sys
DIM=4
def add(x,m,s):
    y=list(x); y[m]+=s; return tuple(y)
# curl of a one-cochain given as dict {(mu,x):v}
def curl(A):
    F={}
    for (m,x),v in A.items():
        for n in range(DIM):
            if n==m: continue
            # (dA)_{ab}(z)=A_b(z+a)-A_b(z)-A_a(z+b)+A_a(z), a<b
            if n<m:   # a=n,b=m : +A_m(z+n) - A_m(z)
                F[(n,m,add(x,n,-1))]=F.get((n,m,add(x,n,-1)),0)+v
                F[(n,m,x)]=F.get((n,m,x),0)-v
            else:     # a=m,b=n : -A_m(z+n)+A_m(z)
                F[(m,n,add(x,n,-1))]=F.get((m,n,add(x,n,-1)),0)-v
                F[(m,n,x)]=F.get((m,n,x),0)+v
    return F
def curlT(F):
    A={}
    def p(k,v): A[k]=A.get(k,0)+v
    for (a,b,z),v in F.items():
        p((b,add(z,a,1)),v); p((b,z),-v); p((a,add(z,b,1)),-v); p((a,z),v)
    return A
def H(A):
    B=curlT(curl(A)); return {k:v for k,v in B.items() if v!=0}
O=(0,0,0,0)
tr={}
pin={}
pow_e=[]
for nu in range(DIM):
    v={(nu,O):1}; L=[v]
    for k in range(4): L.append(H(L[-1]))
    pow_e.append(L)
def avg(f): 
    s=sum(Fr(f(nu)) for nu in range(DIM)); return s/DIM
for k in range(1,5):
    tr[k]=avg(lambda nu: pow_e[nu][k].get((nu,O),0))
def pinched(nu,k):
    return {y:v for (m,y),v in pow_e[nu][k].items() if m==nu and sum(y)%2==0}
def dot(a,b): return sum(v*b.get(y,0) for y,v in a.items())
t22=avg(lambda nu: dot(pinched(nu,2),pinched(nu,2)))
t23=avg(lambda nu: dot(pinched(nu,2),pinched(nu,3)))
t12=avg(lambda nu: dot(pinched(nu,1),pinched(nu,2)))
print("tr H^k, k=1..4:",[str(tr[k]) for k in range(1,5)])
print("DH = 6 I ?", all(pinched(nu,1)=={O:6} for nu in range(DIM)))
print("tr (DH^2)^2 =",t22,"  tr DH^2 DH^3 =",t23)
p2=pinched(0,2)
print("entries of DH^2: diagonal",p2[O],"row sum",sum(p2.values()),"max off-diagonal",max(abs(v) for y,v in p2.items() if y!=O),"number off-diagonal",len(p2)-1)
lin=-tr[3]+t22/6; quad=tr[4]-t23/6
print("linear coefficient",lin,"  quadratic coefficient",quad)
eps=Fr(1,4096)
val=eps*lin+eps**2*quad
print("deficit at eps=1/4096 :",val,"=",float(val),"  in units of eps:",float(val/eps))
print("bound claimed: <= -20 eps :", val<=-20*eps)
best=-lin/(2*quad) if quad>0 else None
print("optimal eps",best, float(best) if best else None,"min value",float(-lin**2/(4*quad)) if quad>0 else None)
# ratio needed: at trial f the largest c with 48<grad f, grad L f> >= c |C grad f|^2 at leading order
# lhs = tr(B^2)*... ; see RETURN: lhs-|C grad f|^2 = tr(B^2)-tr(DB D(HB))/6 with B=H-eps H^2, |C grad f|^2 -> tr(H K1 K1 H H^+)=tr(H K1^2)... computed below
def ratio(e):
    # |C grad f|^2 leading = beta^{-1} Tr(K1 H K1 H H^{-1} H)= tr( H K1 H K1 ) = tr(B^2)
    B2=tr[2]-2*e*tr[3]+e*e*tr[4]
    d=e*lin+e*e*quad
    return 1+d/B2
print("ratio lhs/rhs at eps=1/4096:",float(ratio(eps)),"  at optimal eps:",float(ratio(best)))
