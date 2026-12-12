# GUIDE for row 2262. Floating point; a guide, never a proof step.
import math, random, itertools
import numpy as np
from mpmath import mp, besseli, log as mlog, mpf
mp.dps = 40

def modes(D):
    ks = 2*np.pi*np.arange(D)/D
    s = 4*np.sin(ks/2)**2
    k2 = (s[:,None,None]+s[None,:,None]+s[None,None,:]).ravel()[1:]  # drop k=0
    return np.arccosh(1+k2/2)

print("G1/G2: free photon (2 polarizations), cube D^3")
E = {}
for D in [4,6,8,12,16,24,32,48,64]:
    w = modes(D)
    E[D] = w.sum()                      # 2 pol * w/2
    th = math.expm1(-2*np.log1p(-np.exp(-w*D)).sum())
    print(f"  D={D:3d}  theta_0(period D)={th:.6f}   1/3000={1/3000:.6f}")
for D in [4,6,8,12,16,24,32]:
    V = 2*D*(E[2*D]-8*E[D])
    print(f"  D={D:3d}  V(D)=2D[E0(2D)-8E0(D)]={V:.5f}   V/15={V/15:.5f}")

print("G3/G4: 2D SU(2) exact")
def F2(A, beta):
    b = mpf(beta); i1 = besseli(1,b); tot = mpf(0); n=1
    while True:
        t = (besseli(n,b)/i1)**A
        tot += t
        if t < mpf(10)**(-35)*tot: break
        n += 1
    return mlog(tot)
def s2(D,beta): return 4*F2(D*D,beta)-F2(4*D*D,beta)
betas=[1,2,4,8,16,32,64,128,256]; Ds=[2,3,4,6,8,12,16,24,32]
tab={(D,b):s2(D,b) for D in Ds+[48,64] for b in betas}
bad=0; cnt=0
for b in betas:
    for D in Ds:
        cnt+=1
        if not tab[(2*D if 2*D in Ds+[48,64] else D,b)] < tab[(D,b)] and 2*D in Ds+[48,64]:
            if tab[(D,b)] > mpf(10)**(-30): bad+=1; print("  NOT decreasing:",D,b,tab[(D,b)],tab[(2*D,b)])
print(f"  doubling strict decrease: {cnt} points, failures (above 1e-30) = {bad}")
badb=0
for D in Ds:
    for b1,b2 in zip(betas[:-1],betas[1:]):
        if tab[(D,b2)] < tab[(D,b1)] and tab[(D,b1)]>mpf(10)**(-30): badb+=1; print("  s2 decreasing in beta at D=",D,b1,b2)
print("  monotone-in-beta failures:",badb)
print("  sample rows s2(D;beta): beta, then D=2,4,8,16,32")
for b in betas: print("   ",b,[float(tab[(D,b)]) for D in [2,4,8,16,32]])
print("  calibrated beta=D^2/rho^2:")
for rho in [0.5,1,2,3,4,6]:
    print("   rho=",rho,[f"{float(s2(D,D*D/rho**2)):.6g}" for D in [8,16,32,64,128]])

print("G5: Lemma E on random spectra")
random.seed(1); viol=0; n=0; worst1=0; worst2=0
while n<200000:
    m=random.randint(1,6)
    p0=1-random.random()**3*0.006
    rest=[random.random() for _ in range(m)]; sr=sum(rest); rest=[(1-p0)*x/sr for x in rest]
    P=p0*p0+sum(x*x for x in rest); a=-math.log(P)
    if a>0.01: continue
    n+=1; th=(1-p0)/p0
    worst1=max(worst1,th/a); worst2=max(worst2,a/th)
    if th>5000/9801*a*(1+1e-12) or a>2*th*(1+1e-12): viol+=1
print(f"  samples={n} violations={viol} max theta/a={worst1:.6f} (bound {5000/9801:.6f}) max a/theta={worst2:.6f} (bound 2)")
