"""TP25 finite diagnostics (same lineage; not proof verification)."""
import itertools
import math
import numpy as np
import mpmath as mp

rng = np.random.default_rng(2501)

def hats(v, shifts, s, eps):
    a = np.linalg.norm(v)
    coords = np.r_[np.log(a), v/a]
    idx = np.floor((coords-shifts)/s).astype(int)
    frac = (coords-shifts)/s-idx
    z = np.minimum(1.0, np.minimum(frac,1-frac)/eps)
    return tuple(idx), a*np.prod(z), np.min(np.minimum(frac,1-frac))

# Direct check of the joint-array Lipschitz estimate with common offsets
r = 3
s, eps = .31, .17
shifts = rng.uniform(0,s,r+1)
L = 1+(r+1)/(eps*s)
max_ratio=0.
for _ in range(2000):
    v=np.r_[1., rng.normal(size=r-1)]
    w=np.r_[1., rng.normal(size=r-1)]
    j,x,_=hats(v,shifts,s,eps)
    k,y,_=hats(w,shifts,s,eps)
    diff2 = (x-y)**2 if j==k else x*x+y*y
    ratio=math.sqrt(diff2)/np.linalg.norm(v-w)
    max_ratio=max(max_ratio,ratio)
    assert ratio<=L+1e-9
print(f"joint hat geometry: max sampled Lipschitz ratio {max_ratio:.6g} <= {L:.6g}")

# Six-state positive PSD reversible chain; three slow phases with two cells each.
p_phase=np.array([1e-12, .37, .63-1e-12])
pi=np.concatenate([p*np.array([.4,.6]) for p in p_phase])
labels=np.repeat(np.arange(3),2)
# Weighted orthonormal eigenfunctions with f0=1. All have constant-on-phase values.
C=np.eye(3)[labels]/np.sqrt(p_phase[labels,None])
q,_=np.linalg.qr(np.column_stack([np.sqrt(p_phase), np.eye(3)[:,:2]]))
if q[:,0].sum()<0: q[:,0]*=-1
F=C@q
assert np.max(np.abs(F[:,0]-1))<1e-10
assert np.max(np.abs(F.T@(pi[:,None]*F)-np.eye(3)))<1e-10
# tiny offsets; vector representative coordinates equal within each phase,
# and their radii have radically different sizes.
s,eps=1e-4,1e-7
for trials in range(10000):
    shifts=rng.uniform(0,s,r+1)
    hv=[hats(v,shifts,s,eps) for v in F]
    if len({j for j,_,_ in hv})==3 and all(z>=eps for _,_,z in hv):
        break
else: raise AssertionError("no good common grid")
mass={}
for p,(j,h,_) in zip(pi,hv):
    mass[j]=mass.get(j,0)+p*h*h
assert len(mass)==r and abs(sum(mass.values())-r)<1e-8
# common rank and normalized indicator identities
Pc=(np.sqrt(pi)[:,None]*F)@(np.sqrt(pi)[:,None]*F).T
Ec=np.sqrt(pi)[:,None]*C
Qc=Ec@Ec.T
assert np.linalg.norm(Pc-Qc,2)<1e-10
assert min(p_phase*np.linalg.norm(F[::2],axis=1)**2)>.99999999
print(f"common phase projector: rank {r}, min pi_j A_j^2 {min(p_phase*np.linalg.norm(F[::2],axis=1)**2):.9g}")

# Explicit high-precision nonvacuous bounds at tiny spectral defect
mp.mp.dps=90
u=7; ell=10; lam=1-mp.mpf("1e-50"); mu=mp.mpf(".2"); gamma=mp.mpf(".1")
delta=1-lam**u; s=mp.mpf("1e-4"); eps=mp.mpf("1e-7")
b=2*(r+1)*eps*r; L=1+(r+1)/(eps*s)
W=b+L*L*r*delta/(1-gamma)
c=mp.exp(s)-1+mp.exp(s)*mp.sqrt(r)*s
E=r*c*c+2*W*(1+mp.exp(2*s)*r/(1-W))
h=eps*s/8
eta=4*mp.exp(2*s)*(b+66*r*delta/(h*h)+r*W/(1-W))
g=mp.exp(-(1-E)*(1-gamma))
M=1+(r-1)*lam**u+(len(pi)-r)*mu**u
assert W<1 and E<mp.mpf("1e-4") and eta<mp.mpf("1e-3") and mu**u<=gamma
print("nonvacuous illustrative bounds W,E,eta:",*[mp.nstr(z,8) for z in (W,E,eta)])
den=1+(r-1)*lam**(ell*u)+(len(pi)-r)*mu**(ell*u)
bound=(1-eta)**ell/(r+M*gamma**(ell-1))
tvbound=mp.sqrt(eta/(1-g))+M*g**(ell-1)/(1-eta)**ell
for p0 in ("1e-120", ".37", ".63"):
    p=mp.mpf(p0)
    theta=lam+(1-lam)*p
    assert theta**u>=1-eta and mu**u<=g
    num=theta**(ell*u)+mu**(ell*u)
    prob=num/den
    # single-slice conditional trace mixture: top is exactly e_j, other
    # eigenvector on the two-state phase has reversed local weights .6,.4
    actual_tv=mp.mpf(".2")*mu**(ell*u)/num
    assert prob>=bound and actual_tv<=tvbound
    print("phase",p0,"circle acceptance",mp.nstr(prob,10),
          "lower",mp.nstr(bound,10),"exact slice TV",mp.nstr(actual_tv,5),
          "upper",mp.nstr(tvbound,5))

# Enumerate full stationary paths of a finite phase chain at ordinary
# floating scale (different delta) to check the Doob-moment/whole-exit identities.
lamf=.97; muf=.2; uf=3; df=1-lamf**uf
P=np.tile(pi,(len(pi),1))*(1-lamf)+np.eye(len(pi))*muf
for i in range(len(pi)):
    for j in range(len(pi)):
        if labels[i]==labels[j]: P[i,j]+=(lamf-muf)*pi[j]/p_phase[labels[i]]
assert np.max(np.abs(P.sum(axis=1)-1))<1e-12
assert np.max(np.abs(pi[:,None]*P-P.T*pi[None,:]))<1e-12
assert np.max(np.abs(P@F-F*np.array([1.,lamf,lamf])))<1e-9
maxmom=0.; survive=np.zeros(r)
for path in itertools.product(range(len(pi)),repeat=uf+1):
    weight=pi[path[0]]
    for i,j in zip(path,path[1:]): weight*=P[i,j]
    maxmom+=weight*np.max(np.sum((F[list(path)]-F[path[0]])**2,axis=1))
    if all(labels[x]==labels[path[0]] for x in path):
        survive[labels[path[0]]]+=weight
assert maxmom<=66*r*df
for j in range(r):
    theta=lamf+(1-lamf)*p_phase[j]
    assert abs(survive[j]/p_phase[j]-theta**uf)<1e-11
print(f"stationary path exact enumeration: max vector displacement moment {maxmom:.8g}, bound {66*r*df:.8g}")
print("conditional all-step survival:",*(f"{x:.9g}" for x in survive/p_phase))

# Explicit rare zero-momentum phase countercontrol and massless oscillator
a=mp.mpf(".001"); t=mp.mpf("1"); uu=int(mp.ceil(t/a))
la=mp.exp(-a*a); rho=mp.exp(-1/(a*a)); eperiod=3
ratio=(la+(1-la)*rho)**(eperiod*uu)/(1+la**(eperiod*uu))
assert rho<mp.mpf("1e-100") and ratio>mp.mpf(".49")
heat=1/(1-mp.exp(-uu*a*a)); assert heat>100
print("rare two-state zero-gap control: stationary rho ~ e^-1000000; circle rare probability",
      mp.nstr(ratio,8),"massless oscillator heat",mp.nstr(heat,9))
