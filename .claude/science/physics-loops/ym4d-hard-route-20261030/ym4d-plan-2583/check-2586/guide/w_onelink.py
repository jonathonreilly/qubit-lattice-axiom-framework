# Guide for (W): one-link law density exp(beta U.S), U in S^3.  Check beta Cov(v.U,f)=E<R v,grad f>
# with R from the return: v perp eta: R v = v etabar/s ; R eta = beta h(t) I_U eta/(1-t^2), by quadrature.
# Also size of |R - I_U/6| when S = 6 U0 + small.
import numpy as np, os
from numpy.polynomial.legendre import leggauss
assert os.environ.get("OPENBLAS_NUM_THREADS")=="1"
rng=np.random.default_rng(7)
def qm(a,b):
    a0,a1,a2,a3=np.moveaxis(a,-1,0); b0,b1,b2,b3=np.moveaxis(b,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0],-1)
def conj(a): c=a.copy(); c[...,1:]*=-1; return c
def test(beta,S,nt=160,nth=40,nph=80):
    s=np.linalg.norm(S); eta=S/s; a=beta*s
    # t=U.eta in [-1,1] density sqrt(1-t^2)exp(a t); use substitution near t=1
    y,w=leggauss(nt); 
    lo=max(-1.0,1-60/a); t=lo+(y+1)*(1-lo)/2; wt=w*(1-lo)/2
    rho=np.sqrt(1-t**2)*np.exp(a*(t-1)); Zt=(wt*rho).sum(); rho/=Zt
    m=(wt*rho*t).sum()
    # h(t)=rho^-1 int_t^1 (y-m)rho dy by fine quadrature
    h=np.empty_like(t)
    for i,ti in enumerate(t):
        # upper integral above the mean, the equivalent lower integral below it (the direct
        # upper integral is a cancelling difference divided by an exponentially small density)
        if ti>=m:
            yy=ti+(y+1)*(1-ti)/2; ww=w*(1-ti)/2
            r=np.sqrt(1-yy**2)*np.exp(a*(yy-ti))
            h[i]=(ww*(yy-m)*r).sum()/np.sqrt(1-ti**2)
        else:
            l0=max(-1.0,ti-60/a); yy=l0+(y+1)*(ti-l0)/2; ww=w*(ti-l0)/2
            r=np.sqrt(1-yy**2)*np.exp(a*(yy-ti))
            h[i]=(ww*(m-yy)*r).sum()/np.sqrt(1-ti**2)
    c,wc=leggauss(nth); ph=2*np.pi*(np.arange(nph)+0.5)/nph
    # orthonormal frame perpendicular to eta
    Q,_=np.linalg.qr(np.column_stack([eta,rng.standard_normal((4,3))])); Q=Q*np.sign((Q[:,0]*eta).sum()) if (Q[:,0]*eta).sum()<0 else Q
    E=Q[:,1:]
    T,Cc,P=np.meshgrid(t,c,ph,indexing='ij')
    W=(wt*rho)[:,None,None]*(wc/2)[None,:,None]*np.ones(nph)[None,None,:]/nph
    sn=np.sqrt(1-Cc**2); om=np.stack([sn*np.cos(P),sn*np.sin(P),Cc],-1)
    U=T[...,None]*eta+np.sqrt(1-T**2)[...,None]*(om@E.T)
    H=np.broadcast_to(h[:,None,None],T.shape)
    # test function f(U)=U^T M U + b.U + (d.U)^3 ; left gradient grad_a f = Df . (e_a U)
    M=rng.standard_normal((4,4)); b=rng.standard_normal(4); d=rng.standard_normal(4)
    f=np.einsum('...i,ij,...j',U,M,U)+U@b+(U@d)**3
    DF=U@(M+M.T)+b+3*((U@d)**2)[...,None]*d
    units=np.eye(4)[1:]
    grad=np.stack([(DF*qm(np.broadcast_to(units[k],U.shape),U)).sum(-1) for k in range(3)],-1)
    IU=lambda v: qm(np.broadcast_to(v,U.shape),conj(U))[...,1:]     # Im(v Ubar)
    out=[]; op=0
    cols=[]
    for v in np.eye(4):
        vl=(v@eta); vp=v-vl*eta
        Rv=np.broadcast_to(qm(vp,conj(eta))[1:]/s,U.shape[:-1]+(3,)) + vl*(beta*H/(1-T**2))[...,None]*IU(eta)
        lhs=beta*((W*(U@v)*f).sum()-(W*(U@v)).sum()*(W*f).sum())
        rhs=(W[...,None]*Rv*grad).sum()
        out.append((lhs,rhs)); cols.append(Rv-IU(v)/6)
    D=np.stack(cols,-1)       # ... 3x4
    fro=np.sqrt((W*(D**2).sum((-1,-2))).sum())
    return out,fro
print("identity beta Cov(v.U,f) = E<R v, grad f> (four basis v):")
for beta,S in ((0.9,np.array([1.3,-0.4,0.2,0.9])),(3.0,np.array([2.0,1.0,-0.5,1.5])),(12.0,np.array([5.0,1.0,0.7,-0.4]))):
    o,_=test(beta,S)
    print(" beta",beta," max |lhs-rhs|",max(abs(x-y) for x,y in o)," sizes",[round(x,5) for x,_ in o])
print("size of R - I_U/6 (L2, Frobenius), S = sum of six staples at chord ~ beta^-1/2 from a common link:")
for beta in (25,100,400,1600,6400):
    vals=[]
    for _ in range(6):
        U0=rng.standard_normal(4); U0/=np.linalg.norm(U0)
        S=np.zeros(4)
        for j in range(6):
            x=U0+rng.standard_normal(4)*0.7/np.sqrt(beta); S+=x/np.linalg.norm(x)
        vals.append(test(beta,S)[1])
    print(f" beta {beta:5d}  mean {np.mean(vals):.5f}  times sqrt(beta) {np.mean(vals)*np.sqrt(beta):.4f}")
