# Proof that K_cube < 0 (Theorem E (iv), section 6.2.8): (1) tensor Gauss-Legendre rule with n = 32 nodes in each of the four variables (rho, v1, v2, v3),
# (2) the constants of the error bound (Bernstein ellipses with parameter 2).
import numpy as np, itertools, sys, time
from numpy.polynomial.legendre import leggauss
import cube_K as c
pi=np.pi
# ---------- (2) the bound M for |F| on the ellipses
t0=1/(4*pi); y2=4*(3*pi/8)**2; zmin=(7*pi/8)**2-(3*pi/8)**2; th=sum(np.exp(-pi*k*k) for k in range(-6,7))
S0=np.exp(t0*y2)*th**4                       # sum over n of |exp(-t0 z_n)|
S1=S0/(t0*zmin)                              # sum over n != 0 of |E1(t0 z_n)|
rat=1+2*y2/zmin                              # |(2 pi n+A)_0 (2 pi n+A)_mu / z_n|, n != 0
r0=(9/8)**2/(1-9/64)*np.exp(t0*y2)           # the same for n = 0, with the exponential
g1=lambda s: -np.exp(-pi*s)/(4*pi**2)*(pi/s+1/s**2)
g2=lambda s: np.exp(-pi*s)/(4*pi**2)*(pi**2/s+2*pi/s**2+2/s**3)
R=range(-7,8); U=Q=0.; H=0.
for m in itertools.product(R,repeat=4):
    s=sum(x*x for x in m); l1=sum(abs(x) for x in m)
    if s>0: G=1+np.exp(3*pi/8*l1); U+=np.exp(-pi*s)/pi**2*(1/s**2+pi/s)*G; Q+=abs(2*g1(s)+4*m[0]**2*g2(s))*G
    m0=m[0]+.5; s=m0*m0+sum(x*x for x in m[1:]); H+=4*abs(m0*m[1])*g2(s)*np.exp(3*pi/8*(abs(m0)+sum(abs(x) for x in m[1:])))
wmax=t0*4*(9*pi/8)**2; al=t0*y2; Ein=wmax*(np.exp(al/2)-1)/al+(1+np.exp(al))*np.log(2)
qb=r0+rat*S0+th**4/4+Q; hb=r0+rat*S0+H; Yb=6*hb**2+4*qb**2; a0=(9/8)**2/(1-9/64); Y0b=2*a0*(1+a0)+4*(a0+.25)**2
Db=np.exp(2*(S1+U+Ein)); N=Db*Yb+Y0b; Mr=N/(pi/8); Mv=N/.9/(1-9/64)**2; M=max(Mr,Mv)+100
print("zmin %.3f S0 %.4f S1 %.4f U %.4f Ein %.4f | q <= %.2f h <= %.2f Y <= %.0f e^{-2D} <= %.2e | N <= %.2e M <= %.2e"%(zmin,S0,S1,U,Ein,qb,hb,Yb,Db,N,M))
def err(n): one=2*M*2.**(-2*n)*2*(2+2/(4*n*n-1)); return one*(pi/2+3*pi/2)*64/(2*pi**2)
for n in (24,28,32): print("n = %d: |K - Q_n| <= %.1e"%(n,err(n)))
# ---------- (1) the quadrature
def Kq(n):
    x,wx=leggauss(n); v=(x+1)/2; wv=wx/2; r=pi*v; wr=pi*wv; tot=0.; tabs=0.
    for face,mult in ((0,16),(3,48)):
        if face==0: idx=[(i,j,k) for i in range(n) for j in range(i,n) for k in range(j,n)]
        else: idx=[(i,j,k) for i in range(n) for j in range(n) for k in range(j,n)]
        I=np.array(idx); w=wv[I].prod(1)
        if face==0:
            sym=np.array([6 if len({i,j,k})==3 else 3 if len({i,j,k})==2 else 1 for i,j,k in idx],float)
        else: sym=np.array([2 if j!=k else 1 for i,j,k in idx],float)
        w=w*sym; assert abs(w.sum()-1)<1e-12
        V=v[I]; n2=1+(V**2).sum(1); xi=np.ones((len(V),4)); xi[:,[i for i in range(4) if i!=face]]=V; y0=c.Y0(xi[:,0]**2/n2)
        s=(w/n2**2*.5*np.log(n2)*y0).sum()
        for a in range(0,len(V),1500):
            b=slice(a,a+1500)
            for ri,wi in zip(r,wr):
                D,q,h=c.fields(ri*xi[b]); f=(np.exp(-2*D)*(2*(h**2).sum(1)-4*q*q)-y0[b])/n2[b]**2/ri; s+=wi*(w[b]*f).sum(); tabs=max(tabs,abs(f).max())
        tot+=mult*s
    return 1/16+tot/(2*pi**2),tabs
# truncation of the lattice sums: compare with the default sets at random points
rng=np.random.default_rng(1); A=rng.uniform(0,pi,(400,4)); f0=c.fields(A)
for n in [int(a) for a in sys.argv[1:]] or [16]:
    t=time.time(); k,mx=Kq(n); print("n = %d: Q_n = %.12f   max |F| at the nodes %.3f   (%.0f s)"%(n,k,mx,time.time()-t),flush=True)
c.P=2*pi*np.array([p for p in itertools.product(range(-4,5),repeat=4) if sum(x*x for x in p)<=26],float); c.sg=np.where(np.round(c.P[:,0]/(2*pi)).astype(int)%2==0,1.,-1.); c.nz=(c.P**2).sum(1)>0
A=A[:60]; f1=c.fields(A); print("truncation of the sums over n: max change of D, q, h: %.1e %.1e %.1e"%tuple(abs(a[:60]-b).max() for a,b in zip(f0,f1)))
