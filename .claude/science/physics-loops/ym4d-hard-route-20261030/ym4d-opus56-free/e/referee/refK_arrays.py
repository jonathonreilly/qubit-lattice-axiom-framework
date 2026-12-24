"""Referee K: tests of (G1) and of Proposition G on exactly solvable torus arrays.
Array A(m,q): Z(L) = prod_{0<=j_i<L_i} ( m^2 + sum_i (2-2cos(pi(j_i+1/2)/L_i)) )^q, q a positive integer.
Trace form for any time axis: prod_k (e^{T E_k}+e^{-T E_k})^q, 2cosh E_k = 2+m^2+sum_{i=1..3}(2-2cos p_i).  So S(T;B)=prod_k(1+e^{-2TE_k})^q-1, gap 2 min E_k.
Also first-order arrays: Z = sum_j n_j e^{-eps_j V} (several vacua with different bulk energies)."""
import math, random
from functools import lru_cache
@lru_cache(None)
def E(B,m):
    out=[]
    ax=[[2-2*math.cos(math.pi*(j+.5)/l) for j in range(l)] for l in B]
    for a in ax[0]:
        for b in ax[1]:
            for c in ax[2]: out.append(math.acosh(1+(m*m+a+b+c)/2))
    return tuple(out)
def S(T,B,m,q): return math.expm1(q*sum(math.log1p(math.exp(-2*T*e)) for e in E(tuple(sorted(B)),m)))
def gap(B,m): return 2*min(E(tuple(sorted(B)),m))
def f(x,a,b): return b*math.log1p(x)-a*math.log1p(x**(b/a))
random.seed(5)
worst=1e9;n=0;bad=0
for _ in range(4000):
    a=random.randint(2,6);b=random.randint(a+1,9);h=random.randint(b,11);c=random.randint(2,9);c2=random.randint(2,9)
    m=random.choice([0,0,0.1,0.3,0.7]);q=random.choice([1,1,2,5,16])
    y=S(a,(b,c,c2),m,q);x=S(a,(h,c,c2),m,q)
    Sb=S(b,(h,c,c2),m,q)
    l0=b*math.log1p(x)-a*math.log1p(Sb); r=h*math.log1p(y)
    ok=(l0<=r*(1+1e-12)) and (Sb<=min(x,x**(b/a))*(1+1e-12)) and ((b-a)*math.log1p(x)<=r*(1+1e-12)) and (f(x,a,b)<=r*(1+1e-12))
    n+=1; bad+=(not ok); worst=min(worst,r-l0)
print("(G1) on random free-fermion arrays: tests",n,"failures",bad,"least slack %.3e"%worst)
thr=[((2,3),0.0081,0.177),((2,3),0.0086,0.041),((1,2),0.024,0.059),((2,4),0.0275,0.044),((1,3),0.092,0.073),((1,4),0.165,0.063)]
print("massless lattice array (gapless): S at the six box shapes must exceed every threshold")
for (a,b),t,r in thr:
    row=[]
    for d in range(1,9):
        if a*d<2 or b*d>24: row.append("   -   "); continue
        row.append("%.4f"%S(a*d,(b*d,)*3,0,1))
    print("  time %dd, side %dd, threshold %.4f :"%(a,b,t)," ".join(row))
print("massive arrays tuned so that S equals the threshold: gap*d on boxes with all sides >= b d against the claimed r")
for (a,b),t,r in thr:
    for d in (2,3):
        for q in (1,16):
            lo,hi=0.0,12.0
            for _ in range(60):
                c=(lo+hi)/2
                if S(a*d,(b*d,)*3,c,q)>t: lo=c
                else: hi=c
            m=hi
            g=min(gap(B,m) for B in [(b*d,)*3,(16,16,16),(b*d,b*d,20),(b*d,16,20),(24,24,24)] if min(B)>=b*d)
            print("  (%dd,%dd) S=%.4f d=%d q=%d: m=%.4f, least gap*d = %.3f >= r = %.3f %s"%(a,b,t,d,q,m,g*d,r,g*d>=r))
