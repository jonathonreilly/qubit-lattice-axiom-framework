#!/usr/bin/env python3
"""Test 3: profiles of B.4 and the membership (B.3).
 (a) (B.2) on the whole boundary of the unit square for all 4 edges, w=-2..2 (SU(2) matrices);
     all profiles have d_mu f = 0 outside (1/10,9/10).
 (b) (B.3): random alpha, alpha' in (R/4piZ)^4 (also extreme/adversarial values), check that the quotient
     Phi_alpha' Phi_alpha^{-1} on the boundary of the cell equals exp((theta_b + 4 pi w varpi_iota)J3) with |b_X|<=12pi, |w|<=2
     for both orientations of the cell (reflections), and record the extremal |b|, |w|, |w'|.
 (c) reflection invariance of the set P.
"""
import math, random, cmath
pi=math.pi
rng=random.Random(3)
def sm(x):  # smooth step 0->1 on [0,1]
    if x<=0: return 0.0
    if x>=1: return 1.0
    a=math.exp(-1/x); b=math.exp(-1/(1-x)); return a/(a+b)
def eta(t):
    if t<=0.4: return 0.5*sm((t-0.2)/0.2)
    if t<=0.6: return 0.5
    return 1-0.5*sm(((1-t)-0.2)/0.2)
def psih(t):
    if t<=0.4: return 0.0
    if t<=0.6: return sm((t-0.4)/0.2)
    if t<=0.8: return 1.0
    return 1-sm((t-0.8)/0.1)
fh=lambda t: 4*pi*min(eta(t),1-eta(t))
# SU(2) matrices
def expJ(k,a):  # exp(a J_k), J_k=-i sigma_k/2
    c,s=math.cos(a/2),math.sin(a/2)
    if k==1: return ((c,-1j*s),(-1j*s,c))
    if k==2: return ((c,-s),(s,c))
    return ((c-1j*s,0),(0,c+1j*s))
def mul(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def dist(A,B): return max(abs(A[i][j]-B[i][j]) for i in range(2) for j in range(2))
# edges iota: (direction mu, side c): points z with z_{1-mu}=c ; tau=z_mu ; n = |z_{1-mu}-c|
edges=[(0,0),(0,1),(1,0),(1,1)]
def f_i(i,z): mu,c=i; return fh(z[mu])*(1-eta(abs(z[1-mu]-c)))
def psi_i(i,z): mu,c=i; return psih(z[mu])*(1-eta(abs(z[1-mu]-c)))
def varpi(i,z): mu,c=i; return eta(z[mu]) if z[1-mu]==c else 0.0
bd=[]
M=400
for a in range(M+1):
    t=a/M; bd+=[(t,0.0),(t,1.0),(0.0,t),(1.0,t)]
mx=0
for i in edges:
    for w in range(-2,3):
        for z in bd:
            L=mul(mul(expJ(1,pi*psi_i(i,z)),expJ(3,w*f_i(i,z))),expJ(1,-pi*psi_i(i,z)))
            mx=max(mx,dist(L,expJ(3,4*pi*w*varpi(i,z))))
print("(B.2): max defect over boundary, all edges, w in -2..2: %.2e"%mx)
# derivative condition
h=1e-4; bad=0
for i in edges:
    for fun in (f_i,psi_i):
        for a in range(101):
            for b in range(101):
                z=(a/100,b/100)
                for mu in (0,1):
                    if z[mu]<=0.1-h or z[mu]>=0.9+h:
                        zp=list(z); zp[mu]=min(1,z[mu]+h); zm=list(z); zm[mu]=max(0,z[mu]-h)
                        bad=max(bad,abs(fun(i,tuple(zp))-fun(i,tuple(zm)))/(2*h))
print("max |d_mu f| where z_mu outside (1/10,9/10): %.2e"%bad)
print("eta(1-t)+eta(t)-1 max: %.1e"%max(abs(eta(1-t/1000)+eta(t/1000)-1) for t in range(1001)))
# (b)
def ell(x):  # representative in [-2pi,2pi) of x mod 4pi
    y=math.fmod(x+2*pi,4*pi)
    if y<0: y+=4*pi
    y-=2*pi
    if y>=2*pi: y-=4*pi
    return y
def Phi(al,z):  # al: dict corner->alpha ; z boundary point (coordinates x=sk+z)
    if z[1] in (0.0,1.0):
        c=int(z[1]); a,b=al[(0,c)],al[(1,c)]; return a+eta(z[0])*ell(b-a)
    c=int(z[0]); a,b=al[(c,0)],al[(c,1)]; return a+eta(z[1])*ell(b-a)
def lifts(al):
    b1=al[(0,0)]; b2=b1+ell(al[(1,0)]-al[(0,0)]); b4=b1+ell(al[(0,1)]-al[(0,0)]); b3=b2+ell(al[(1,1)]-al[(1,0)])
    wp=(b3-b4-ell(al[(1,1)]-al[(0,1)]))/(4*pi); w=round(wp); assert abs(wp-w)<1e-9
    return {(0,0):b1,(1,0):b2,(0,1):b4,(1,1):b3},w
def theta(b,z): return sum(b[(p,q)]*(eta(z[0]) if p else 1-eta(z[0]))*(eta(z[1]) if q else 1-eta(z[1])) for p in (0,1) for q in (0,1))
mxd=0; mb=0; mw=0; mw1=0; mrefl=0
iota=(0,1) # side from X4=(0,1) to X3=(1,1)
bdc=[z for k,z in enumerate(bd) if k%7<4]
special=[0,2*pi,2*pi-1e-9,2*pi+1e-9,4*pi-1e-9,pi,3*pi,1e-9]
for trial in range(3000):
    pick=(lambda: rng.uniform(0,4*pi)) if trial%2 else (lambda: rng.choice(special))
    al={(p,q):pick() for p in (0,1) for q in (0,1)}; al2={(p,q):pick() for p in (0,1) for q in (0,1)}
    b,w=lifts(al); b2,w2=lifts(al2)
    d={k:b2[k]-b[k] for k in b}; dw=-(w2-w)
    mb=max(mb,max(abs(x) for x in d.values())); mw=max(mw,abs(dw)); mw1=max(mw1,abs(w2),abs(w))
    for z in rng.sample(bdc,12):
        A=Phi(al2,z)-Phi(al,z); B=theta(d,z)+4*pi*dw*varpi(iota,z)
        mxd=max(mxd,abs(cmath.exp(0.5j*A)-cmath.exp(0.5j*B)))
        # reflection z_0->1-z_0 of the cell: must again be of the form P with w-> -w and permuted corner values
        zr=(1-z[0],z[1]); dr={(1-p,q):v for (p,q),v in d.items()}
        B1=theta(d,zr)+4*pi*dw*varpi(iota,zr); B2=theta(dr,z)-4*pi*dw*varpi(iota,z)
        mrefl=max(mrefl,abs(cmath.exp(0.5j*B1)-cmath.exp(0.5j*B2)))
print("(B.3): max defect %.1e ; max|beta'_X-beta_X|/pi = %.6f (<=12) ; max|w'-w| = %d (<=2) ; max|w| = %d (<=1)"%(mxd,mb/pi,mw,mw1))
print("reflection invariance of P: defect %.1e"%mrefl)
