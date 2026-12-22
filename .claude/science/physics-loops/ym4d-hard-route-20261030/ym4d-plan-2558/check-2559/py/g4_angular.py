"""G4. One-link law exp(kappa x0) on S^3 (guide, quadrature + mpmath).
Fixed before the run: FAIL if sigma^2 = I2(k)/(k I1(k)) differs from the quotient of sin^4/sin^2 integrals over 3 by > 1e-20,
if (1+k) sigma^2 leaves [1/4, 1.01], if (13) fails for random polynomial f by > 1e-10 relative, or if the squared norm of the
orthogonal projection onto the transverse linear functions differs from |E[z f]|^2/sigma^2."""
from mpmath import mp, mpf, besseli, quad, sin, cos, exp, pi
import numpy as np
mp.dps=30
worst=0; lo=10; hi=0
for k in [mpf(10)**e for e in (-6,-3,-1,0,1,2,3,4)]+[mpf(2),mpf(5),mpf(24),mpf(60)]:
    s=besseli(2,k)/(k*besseli(1,k)) if k<5000 else besseli(2,k,maxterms=10**6)/(k*besseli(1,k,maxterms=10**6))
    pts=[0]+[min(pi,c/ mp.sqrt(k)) for c in (1,3,8,20) if c/mp.sqrt(k)<pi]+[pi]
    n4=quad(lambda t: sin(t)**4*exp(-k*(1-cos(t))),pts); n2=quad(lambda t: sin(t)**2*exp(-k*(1-cos(t))),pts)
    worst=max(worst,abs(n4/n2/3-s)/s); v=(1+k)*s; lo=min(lo,v); hi=max(hi,v)
print('sigma^2 relative error %.1e, (1+k)sigma^2 in [%.6f, %.6f]'%(float(worst),float(lo),float(hi)))
# (13) and the projection by exact-degree quadrature on S^3
rng=np.random.default_rng(2559)
nt,nu,nv=80,24,24
gt,wt=np.polynomial.legendre.leggauss(nt); th=(gt+1)*np.pi/2; wt=wt*np.pi/2*np.sin(th)**2
gu,wu=np.polynomial.legendre.leggauss(nu); ph=2*np.pi*np.arange(nv)/nv
T,Uu,V=np.meshgrid(th,gu,ph,indexing='ij'); W=(wt[:,None,None]*wu[None,:,None]*np.ones(nv)[None,None,:])
s=np.sqrt(1-Uu**2); Xp=np.stack([np.cos(T),np.sin(T)*Uu,np.sin(T)*s*np.cos(V),np.sin(T)*s*np.sin(V)],-1).reshape(-1,4); W=W.reshape(-1)
bad=0; m13=0; mp_=0
for trial in range(60):
    k=float(10**rng.uniform(-1,1.7)); R,_=np.linalg.qr(rng.normal(size=(4,4))); wh=R[0]
    rho=W*np.exp(k*(Xp@wh-1)); rho/=rho.sum()
    c0=rng.normal(size=4); C2=rng.normal(size=(4,4)); C3=rng.normal(size=(4,4,4))
    f=Xp@c0+np.einsum('ni,ij,nj->n',Xp,C2,Xp)+np.einsum('ni,nj,nk,ijk->n',Xp,Xp,Xp,C3)
    g=c0+Xp@(C2+C2.T)+np.einsum('nj,nk,ijk->ni',Xp,Xp,C3)+np.einsum('nj,nk,jik->ni',Xp,Xp,C3)+np.einsum('nj,nk,jki->ni',Xp,Xp,C3)
    v=R[1]; A=np.outer(v,wh)-np.outer(wh,v)            # skew, A wh = v
    lhs=k*(rho*(Xp@v)*f).sum(); rhs=(rho*np.einsum('ni,ni->n',g,Xp@A.T)).sum()
    m13=max(m13,abs(lhs-rhs)/(abs(lhs)+1e-3))
    Zt=Xp-np.outer(Xp@wh,wh); ez=(rho[:,None]*Zt*f[:,None]).sum(0); s2=(rho*(Xp@v)**2).sum()
    lin=Xp@R[1:].T; G=np.einsum('n,na,nb->ab',rho,lin,lin); b=np.einsum('n,na,n->a',rho,lin,f)
    p1=b@np.linalg.solve(G,b); p2=ez@ez/s2
    mp_=max(mp_,abs(p1-p2)/(p1+1e-9), np.abs((rho[:,None]*lin).sum(0)).max())
print('(13) worst relative error %.1e ; projection norm vs |E z f|^2/sigma^2 worst %.1e'%(m13,mp_))
