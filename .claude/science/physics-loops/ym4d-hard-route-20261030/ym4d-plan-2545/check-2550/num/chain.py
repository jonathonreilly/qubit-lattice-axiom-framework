# G3: circle-valued chain theta_0=x fixed, theta_1..theta_{m-1} free, theta_m=R fixed, l = beta sum cos(theta_{k+1}-theta_k).
# F = beta v sin(theta_1-x) (tangent component of the first staple). Flat torus: no Ricci term.
# Fourier-spectral differentiation after conjugation with sqrt(density).
# Independent paths: Var F by quadrature; one-form operator W in Bochner form; scalar operator L_e by its own diagonalisation.
import numpy as np, itertools, sys
from scipy.linalg import eigh, solve
def dmat(n):                      # spectral derivative, n odd
    h=2*np.pi/n; i=np.arange(n); d=i[:,None]-i[None,:]
    D=np.zeros((n,n)); o=d!=0; D[o]=0.5*(-1.0)**d[o]/np.sin(d[o]*h/2); return D
def setup(m,n,beta,x,R):
    g=2*np.pi*np.arange(n)/n; k=m-1
    T=np.meshgrid(*([g]*k),indexing='ij'); T=[t.ravel() for t in T]
    th=[np.full(n**k,x)]+T+[np.full(n**k,R)]
    l=beta*sum(np.cos(th[i+1]-th[i]) for i in range(m))
    rho=np.exp(l-l.max()); rho/=rho.sum()
    D1=dmat(n); I=np.eye(n); D=[]
    for a in range(k):
        M=np.eye(1)
        for b in range(k): M=np.kron(M,D1 if a==b else I)
        D.append(M)
    gl=[beta*(-np.sin(th[a+1]-th[a])+np.sin(th[a+2]-th[a+1])) for a in range(k)]
    return th,rho,D,gl
def ops(m,n,beta,x,R):
    k=m-1; th,rho,D,gl=setup(m,n,beta,x,R); N=n**k
    A=[(D[a]-0.5*np.diag(gl[a]))/np.sqrt(beta) for a in range(k)]
    Le=sum(a.T@a for a in A)
    H=np.zeros((k,k,N)); U=np.zeros((k,N))
    for e in range(m):             # edge between layer e and e+1 ; free layers 1..m-1 have index 0..k-1
        c=np.cos(th[e+1]-th[e]); i=e-1; j=e
        for s in (i,j):
            if 0<=s<k: H[s,s]+=c; U[s]+=1-c
        if 0<=i and j<k: H[i,j]-=c; H[j,i]-=c
    return th,rho,A,Le,H,U
def oneform(Le,H,idx=None):
    k=H.shape[0]; N=Le.shape[0]; W=np.zeros((k*N,k*N))
    for a in range(k):
        W[a*N:(a+1)*N,a*N:(a+1)*N]+=Le
        for b in range(k): W[a*N:(a+1)*N,b*N:(b+1)*N]+=np.diag(H[a,b])
    return W
def report(m,n,beta,R,rs):
    x=0.0; v=1.0
    th,rho,A,Le,H,U=ops(m,n,beta,x,R); k=m-1; N=n**k; sq=np.sqrt(rho)
    F=beta*v*np.sin(th[1]-x); F=F-(rho@F); var=rho@F**2
    b=np.zeros(k*N); b[:N]=np.sqrt(beta)*v*np.cos(th[1]-x)*sq
    W=oneform(Le,H); Um=U.ravel()
    p=solve(W,b,assume_a='sym'); vW=b@p
    HH=W+np.diag(Um)
    q,Z=eigh(np.diag(Um),HH); c2=(Z.T@b)**2; 
    mass=c2.sum(); v2=(c2/(1-q)).sum()
    lam,E=eigh(Le); a2=(E.T@(F*sq))**2
    out=dict(var=var,vW=vW,v2=v2,mass=mass/(beta*v*v),qmax=q.max(),lam1=lam[1])
    print(" m=%d n=%d beta=%.1f R=%.2f: Var=%.6f  one-form=%.6f  via sigma=%.6f  mass/(beta v^2)=%.4f (<=1)  q_max=%.5f  lam_1=%.4f  Var/(beta v^2)=%.3f"%(m,n,beta,R,var,vW,v2,out['mass'],out['qmax'],lam[1],var/beta))
    ok=abs(vW/var-1)<2e-3 and out['mass']<=1+1e-9
    # (K8) upper direction for several delta
    for de in (0.05,0.2,0.5,1.0):
        Rd=(c2/(1-q))[1-q<de].sum(); ok&= var<=Rd+beta/de*(1+1e-9)
    # (K11) with the chain's own Dirichlet constant: H(w) >= (2-2cos(pi/m)) |w|^2
    lm=2-2*np.cos(np.pi/m); worst=0
    for theta in (0.05,0.2,0.5,1.0,2.0):
        Pl=a2[(lam>1e-9)&(lam<theta)].sum()
        for ep in (0.05,0.2,0.5,1.0):
            Re=(c2/(1-q))[1-q<ep].sum(); rhs=np.sqrt(Re)+np.sqrt(theta/(ep*lm))*np.sqrt(var)
            worst=max(worst,np.sqrt(Pl)/rhs)
    print("    (K11) worst left/right = %.4f"%worst); ok&=worst<=1+1e-6
    # (K9): one box = layers 1..r ; localisation constant e_r = 2-2cos(pi/(2r)); theta = e_r + gamma
    for r in rs:
        er=2-2*np.cos(np.pi/(2*r)); gam=1.0/r**2; theta=er+gam
        Ph=a2[lam>=theta].sum()
        # conditional problem on the box with layers r+1.. frozen
        sh=[n]*k; idx=np.arange(N).reshape(sh); outer=list(itertools.product(range(n),repeat=k-r)); tot=0; wm=0; rat=0; wk=np.zeros(r)
        L1=[None]*r
        for o in outer:
            ii=idx[(slice(None),)*r+o].ravel(); nb=len(ii); w=rho[ii]; mu=w.sum()
            if mu<1e-13: continue
            s2=np.sqrt(w/mu)
            gl=[beta*(-np.sin(th[a+1][ii]-th[a][ii])+np.sin(th[a+2][ii]-th[a+1][ii])) for a in range(r)]
            D1=dmat(n); I=np.eye(n); Lz=np.zeros((nb,nb))
            for a in range(r):
                M=np.eye(1)
                for bb in range(r): M=np.kron(M,D1 if a==bb else I)
                Az=(M-0.5*np.diag(gl[a]))/np.sqrt(beta); Lz+=Az.T@Az
            Hz=H[:r,:r][:,:,ii]; Wz=oneform(Lz,Hz)+gam*np.eye(r*nb)
            bz=np.zeros(r*nb); bz[:nb]=np.sqrt(beta)*v*np.cos(th[1][ii]-x)*s2
            Yz=bz@solve(Wz,bz,assume_a='pos'); tot+=mu*Yz
            Vz=np.maximum(U[:r][:,ii]-gam/2,0).ravel(); pz=solve(Wz+np.diag(Vz),bz,assume_a='pos')
            amp=np.abs(pz.reshape(r,nb))/np.maximum(s2,1e-300); good=s2**2>1e-8*(s2**2).max()
            wk=np.maximum(wk,(amp*good).max(axis=1)/np.sqrt(beta))
        lim=[1-(j+1)/(r+1) for j in range(r)]
        print("    r=%d theta=%.3f: P_high=%.5f  2 P_box=%.5f ; sup|p_k|/M by layer = %s  (source: <=1; Green function: %s)"%(r,theta,Ph,2*tot,np.round(wk,4),np.round(lim,4)))
        ok&= Ph<=2*tot*(1+1e-9) and (wk<=1+1e-6).all()
    print("    all inequalities satisfied:",bool(ok)); return ok
allok=True
for beta in (1.0,3.0,8.0):
    for R in (0.0,np.pi/2,2.8,np.pi):
        allok&=report(3,31,beta,R,(1,2))
print("ALL:",allok)
