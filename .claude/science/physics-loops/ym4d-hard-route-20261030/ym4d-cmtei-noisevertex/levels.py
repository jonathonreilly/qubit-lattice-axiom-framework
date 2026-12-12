# Per-noise-level decomposition of free loop covariances (per colour).
# a = sum_{n dyadic < N} (n/4) f_n(P) xi_n + residual, residual cov (1/8) f_N(P)/(1-P).
# Level contributions: exact rationals. Totals: Green function (guide, float).
from fractions import Fraction as Fr
from common import add, sub, E, plaq_links
from green import G
SH = []
for mu in range(4):
    for s in (1,-1):
        v=[0]*4; v[mu]=s; SH.append(tuple(v))
def applyP(f):
    g={}
    for x,a in f.items():
        for s in SH:
            y=add(x,s); g[y]=g.get(y,0)+a/8
    return g
def lin(*pairs):
    g={}
    for c,f in pairs:
        for k,v in f.items(): g[k]=g.get(k,0)+c*v
    return {k:v for k,v in g.items() if v!=0}
def cheb_stencils(nmax):
    # T_k(P) delta for k=0..nmax via T_{k+1}=2P T_k - T_{k-1}
    T=[{(0,0,0,0):Fr(1)}]; T.append(applyP(T[0]))
    for k in range(1,nmax): T.append(lin((2,applyP(T[k])),(-1,T[k-1])))
    return T
def fn_stencils(nmax):
    T=cheb_stencils(nmax)
    f={1:{(0,0,0,0):Fr(1)}}
    n=1
    while 2*n<=nmax:
        # f_{2n} = f_n (1+T_n)/2  (as operators: convolution of stencils)
        A=f[n]; B=lin((1,T[0]),(1,T[n]))
        C={}
        for x,a in A.items():
            for y,b in B.items():
                z=add(x,y); C[z]=C.get(z,0)+a*b/2
        f[2*n]={k:v for k,v in C.items() if v!=0}
        n*=2
    return f
def loop_vec(links):
    # links: list of (coef, (x,mu)); returns per-direction dict x->coef
    return links
def plaq(z,mu,nu):
    L=plaq_links(z,mu,nu); return [(1,L[0]),(1,L[1]),(-1,L[2]),(-1,L[3])]
def square2(z,mu,nu):
    # 2x2 loop flux = sum of 4 plaquettes (Stokes), as link vector
    out={}
    for dx in (0,1):
        for dy in (0,1):
            zz=add(add(z,tuple(dx*c for c in E(mu))),tuple(dy*c for c in E(nu)))
            for c,l in plaq(zz,mu,nu): out[l]=out.get(l,0)+c
    return [(c,l) for l,c in out.items() if c!=0]
def level_cov(A,B,fst,n):
    # (n^2/16) < sum_A c f_n delta, sum_B c f_n delta > per direction
    tot=Fr(0)
    for mu in range(4):
        ga={}; gb={}
        for c,(x,m) in A:
            if m!=mu: continue
            for y,v in fst.items(): k=add(x,y); ga[k]=ga.get(k,0)+c*v
        for c,(x,m) in B:
            if m!=mu: continue
            for y,v in fst.items(): k=add(x,y); gb[k]=gb.get(k,0)+c*v
        tot+=sum(v*gb.get(k,0) for k,v in ga.items())
    return Fr(n*n,16)*tot
def total_cov(A,B):
    return sum(c1*c2*G(sub(x,y)) for c1,(x,m) in A for c2,(y,n) in B if m==n)
if __name__=="__main__":
    NMAX=16
    fs=fn_stencils(NMAX)
    z=(2,2,0,0)
    p1=plaq(z,0,1)
    pairs={
     "Var F_p1":(p1,p1),
     "p1 vs p1+e4 (face lasso analog, same cell)":(p1,plaq((2,2,0,1),0,1)),
     "p1 vs p1-e4 (across face z4=0)":(p1,plaq((2,2,0,-1),0,1)),
     "p1 vs p1-e3-e4 (across ridge)":(p1,plaq((2,2,-1,-1),0,1)),
     "p1 vs 2x2 loop W at same base (nested)":(p1,square2(z,0,1)),
     "p1 vs (1,4)-plaquette at (2,2,0,0) (other face plane)":(p1,plaq(z,0,3)),
    }
    for name,(A,B) in pairs.items():
        tot=total_cov(A,B)
        print(f"\n{name}: total (Green, guide) = {tot:.8f}")
        cum=Fr(0)
        for n in sorted(fs):
            if n>=NMAX: break
            lc=level_cov(A,B,fs[n],n); cum+=lc
            print(f"  level n={n:2d}: {str(lc):>28s} = {float(lc):.8f}; residual f_{2*n}/(1-P) = {tot-float(cum):.8f}")
