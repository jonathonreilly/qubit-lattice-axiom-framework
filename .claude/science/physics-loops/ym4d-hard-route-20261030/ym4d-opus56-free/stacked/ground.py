# Ground state of H = -Laplace/2 + (1/2) sum_{i<j}|x_i cross x_j|^2 on R^9, functions of the singular values s1>=s2>=s3>=0 only.
# Wanted: E0, <r^2>, Var(W).  Quadrature: s3=a, s2=a+b, s1=a+b+c, Gauss-Legendre in a,b,c.   (GUIDE)
import numpy as np, scipy.linalg as la, sys
def run(deg,om,n=44,R=7.0):
    x,w=np.polynomial.legendre.leggauss(n); x=(x+1)/2; w=w/2
    ra,rb,rc=0.55*R,0.75*R,R
    a,b,c=np.meshgrid(ra*x,rb*x,rc*x,indexing='ij'); wt=np.einsum('i,j,k->ijk',ra*w,rb*w,rc*w)
    s3=a.ravel(); s2=(a+b).ravel(); s1=(a+b+c).ravel(); wt=wt.ravel()
    J=(s1**2-s2**2)*(s1**2-s3**2)*(s2**2-s3**2)
    r2=s1**2+s2**2+s3**2; e2=s1**2*s2**2+s1**2*s3**2+s2**2*s3**2; e3=(s1*s2*s3)**2; W=.5*e2
    g=np.exp(-om*r2/2); mu=wt*J*g*g
    S=(s1,s2,s3)
    d1=[2*s for s in S]; d2=[2*s*(r2-s*s) for s in S]; d3=[2*s1*s1*s2*s2*s3*s3/np.maximum(s,1e-300) for s in S]
    F=[];D=[]
    for i in range(deg+1):
        for j in range(deg//2+1):
            for k in range(deg//3+1):
                if i+2*j+3*k<=deg:
                    p=r2**i*e2**j*e3**k
                    dp=[]
                    for q in range(3):
                        t=-om*S[q]*p
                        if i: t=t+i*r2**(i-1)*e2**j*e3**k*d1[q]
                        if j: t=t+j*r2**i*e2**(j-1)*e3**k*d2[q]
                        if k: t=t+k*r2**i*e2**j*e3**(k-1)*d3[q]
                        dp.append(t)
                    nrm=np.sqrt((mu*p*p).sum()); F.append(p/nrm); D.append([t/nrm for t in dp])
    F=np.array(F); D=np.array(D)
    G=(F*mu)@F.T; K=.5*sum((D[:,q]*mu)@D[:,q].T for q in range(3)); V=(F*mu*W)@F.T
    ev,U=la.eigh(G); keep=ev>1e-11*ev.max(); X=U[:,keep]/np.sqrt(ev[keep])
    e,Y=la.eigh(X.T@(K+V)@X); v=X@Y[:,0]; f=v@F; rho=mu*f*f
    m=lambda q:(rho*q).sum()/rho.sum()
    return len(F),keep.sum(),e[:3],m(r2),m(W),m(W*W)-m(W)**2
for deg,om in ((6,1.6),(8,1.7),(10,1.8),(12,1.9),(12,2.1),(14,2.1)):
    N,k,e,r2,W,vW=run(deg,om)
    print("deg %2d om %.1f basis %3d/%3d  E0=%.6f E1=%.4f  <r2>=%.5f  <W>=%.5f (E0/3=%.5f)  Var W=%.5f  Var W - <r2>/2 = %+.5f"%(deg,om,k,N,e[0],e[1],r2,W,e[0]/3,vW,vW-r2/2),flush=True)
