"""G4b. Diagnosis of the (13) hit in G4. Same random stream of (k, frame, f). Two causes are possible: (13) is wrong, or the
quadrature of G4 (pole at x0, not at w) is too coarse for concentrated laws.
Fixed before the run: if the error comes from resolution, (a) refining G4's own grid must reduce it geometrically, and
(b) a grid with its pole at w (angular part exact for degree 3) must satisfy (13) to 1e-10. If (b) fails, (13) is wrong."""
import numpy as np
def grid(nt,nu,nv):
    gt,wt=np.polynomial.legendre.leggauss(nt); th=(gt+1)*np.pi/2; wt=wt*np.pi/2*np.sin(th)**2
    gu,wu=np.polynomial.legendre.leggauss(nu); ph=2*np.pi*np.arange(nv)/nv
    T,Uu,V=np.meshgrid(th,gu,ph,indexing='ij'); W=(wt[:,None,None]*wu[None,:,None]*np.ones(nv)[None,None,:])
    s=np.sqrt(1-Uu**2); X=np.stack([np.cos(T),np.sin(T)*Uu,np.sin(T)*s*np.cos(V),np.sin(T)*s*np.sin(V)],-1).reshape(-1,4)
    return X,W.reshape(-1)
def run(nt,nu,nv,pole):
    rng=np.random.default_rng(2559); X0,W=grid(nt,nu,nv); m13=0; mp_=0; kw=0
    for trial in range(60):
        k=float(10**rng.uniform(-1,1.7)); R,_=np.linalg.qr(rng.normal(size=(4,4))); wh=R[0]
        X=X0@R if pole else X0
        rho=W*np.exp(k*(X@wh-1)); rho/=rho.sum()
        c0=rng.normal(size=4); C2=rng.normal(size=(4,4)); C3=rng.normal(size=(4,4,4))
        f=X@c0+np.einsum('ni,ij,nj->n',X,C2,X)+np.einsum('ni,nj,nk,ijk->n',X,X,X,C3)
        g=c0+X@(C2+C2.T)+np.einsum('nj,nk,ijk->ni',X,X,C3)+np.einsum('nj,nk,jik->ni',X,X,C3)+np.einsum('nj,nk,jki->ni',X,X,C3)
        v=R[1]; A=np.outer(v,wh)-np.outer(wh,v)
        lhs=k*(rho*(X@v)*f).sum(); rhs=(rho*np.einsum('ni,ni->n',g,X@A.T)).sum()
        e=abs(lhs-rhs)/(abs(lhs)+1e-3)
        if e>m13: m13=e; kw=k
        Zt=X-np.outer(X@wh,wh); ez=(rho[:,None]*Zt*f[:,None]).sum(0); s2=(rho*(X@v)**2).sum()
        lin=X@R[1:].T; G=np.einsum('n,na,nb->ab',rho,lin,lin); b=np.einsum('n,na,n->a',rho,lin,f)
        mp_=max(mp_,abs(b@np.linalg.solve(G,b)-ez@ez/s2)/(ez@ez/s2+1e-9))
    return m13,kw,mp_
for a in ((80,24,24),(100,36,36),(120,48,48),(140,64,64)): print('pole x0, nodes',a,'(13) %.1e at kappa %.1f, projection %.1e'%run(*a,False))
print('pole w,  nodes (200,8,12)','(13) %.1e at kappa %.1f, projection %.1e'%run(200,8,12,True))
