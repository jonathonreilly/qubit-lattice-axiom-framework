"""Guide only, never a proof step.  Positive spin-two spectra in PLAN (4).
At fixed s the k-integral is 30*pi*s^3*K3(z)/z^3 with z=t*sqrt(s), so
   C(t) = const * integral s^4 * kappa(t sqrt s) d rho2(s),  kappa(z)=K3(z)/z^3.
Everything is kept in logs.  Grid: sqrt(s) and t are powers of 2^(1/M), so z is on the same grid;
a second table holds kappa(3z), needed for C(3t).

CRITERIA FIXED BEFORE RUNNING
 T1 for each spectrum compute h_k as the grid supremum, e_k from PLAN, K = least K with e_k<=1/2 for all k>=K,
    and for EVERY grid time t0 with d(t0)>=2^K the right side R of (2).
    FAIL if R > m_W*(1+1e-3) for some t0 (for radiative spectra m_W=0, so FAIL if any such t0 exists).
 T1b check the pointwise steps: 0<=A<=d, 0<=B<=2A+A(3t/2) and B/d<=e_k.  FAIL on violation > 1e-9.
 T2 thin tail g*exp(-1/s): A/d must approach 0.1612 (within 0.01) and h_k must stay above 0.15 at high levels.
 T3 smoothed threshold: h_k*2^(k/2) must stay bounded (ratio max/min < 3 over the top five levels).
"""
import math, sys, os
assert os.environ.get("OMP_NUM_THREADS")=="1"
M=16
LOG2=math.log(2.0)
def logkappa(z):
    # log( K3(z)/z^3 )
    if z<1e-3:
        return math.log(8.0 - z*z + z**4/8.0) - 6*math.log(z)
    h=0.04; s=0.5; n=0
    while True:
        n+=1; th=n*h
        x=z*(math.cosh(th)-1.0)
        term=math.exp(-x)*math.cosh(3*th)
        s+=term
        if x>45+3*th and term<1e-18*s: break
    return math.log(s*h)-z-3*math.log(z)
_c={}
def lk(n,q=1):
    # q in {1, 3, 1.5, 4.5}: kappa(q*2^(n/M))
    key=(n,q)
    v=_c.get(key)
    if v is None:
        lz=(n/M)*LOG2+math.log(q)
        if lz<-20: v=math.log(8.0)-6*lz          # K3(z)/z^3 = 8/z^6*(1+O(z^2)), relative error < 1e-17
        elif lz>40: v=-math.exp(min(lz,600.0))   # far beyond every cut in lse
        else: v=logkappa(math.exp(lz))
        _c[key]=v
    return v
def lse(xs):
    m=max(xs)
    return m+math.log(math.fsum(math.exp(x-m) for x in xs if x-m>-60))
class Spec:
    """list of (j, logw): atoms in rho2 at sqrt(s)=2^(j/M), log weight including s^4 and ds"""
    def __init__(self,name,pts,mW): self.name,self.pts,self.mW=name,pts,mW
    def f(self,i,q=1):
        return lse([lw+lk(i+j,q) for j,lw in self.pts])
def density(logrho,jlo,jhi,logc=0.0):
    out=[]
    for j in range(jlo,jhi+1):
        ls=2*j/M*LOG2
        r=logrho(math.exp(ls)) if ls>-700 else None
        if r is None or r==-math.inf: continue
        out.append((j,logc+r+5*ls))    # s^4 * ds = s^5 dlog s
    return out
def atom(m,logc):
    j=round(M*math.log2(m)); return [(j,logc+8*j/M*LOG2)]
def analyse(sp,ilo,ihi,verbose=True):
    F={}; 
    def f(i,q=1):
        k=(i,q)
        if k not in F: F[k]=sp.f(i,q)
        return F[k]
    lev={}; rows=[]
    for i in range(ilo,ihi+1):
        d=f(i)-f(i+M); A=f(i)+f(i,3)-2*f(i+M)
        rows.append((i,d,A))
        k=math.floor(math.log2(d)) if d>=1 else -1
        if k>=0: lev[k]=max(lev.get(k,0.0),A/d)
    kmax=max(lev)
    def h(k): return lev.get(k,0.0)
    def e(k): return 2*h(k)+2.0**-k+sum(2.0**(i+1-k)*h(i) for i in range(0,k+2))
    # pointwise steps
    worst=0.0
    for i,d,A in rows[::4]:
        if i+M>ihi: break
        d2=f(i+M)-f(i+2*M); B=2*d-d2
        A32=f(i,1.5)+f(i,4.5)-2*f(i,3)
        k=math.floor(math.log2(d))
        for v in (-A, A-d, -B, B-2*A-A32):
            worst=max(worst,v/d)
        if k<kmax-1: worst=max(worst,B/d-e(k))
    ek={k:e(k) for k in range(0,kmax+1)}
    K=0
    for k in range(kmax,-1,-1):
        if ek[k]>0.5: K=k+1; break
    dmax=max(r[1] for r in rows)
    tail=sum(ek[k] for k in range(K,kmax+1))
    bad=None; best=0.0; cnt=0
    for i,d,A in rows:
        if d>=2.0**K:
            cnt+=1
            R=d/2.0**(i/M)*math.exp(-2*tail)
            if R>best: best=R
    fail = best>sp.mW*(1+1e-3)
    print(f"{sp.name:46s} dmax={dmax:9.3f} kmax={kmax:2d} K={K:2d} 2^K={2**K:6d} Sum_k>=K e={tail:7.4f} qualifying t0={cnt:4d} best R of (2)={best:10.4g} m_W={sp.mW:9.3g} pointwise={worst:9.2e} {'FAIL' if fail or worst>1e-9 else 'ok'}")
    if verbose: print("   h_k:"," ".join(f"{k}:{lev[k]:.4f}" for k in sorted(lev)))
    return lev,rows
