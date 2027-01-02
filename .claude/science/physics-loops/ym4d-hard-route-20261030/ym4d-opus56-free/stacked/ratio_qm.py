# GUIDE: Proposition F and Theorem A on solvable models with W homogeneous of degree 4:  R(u;s)=<W-K;W-K>_u/Var_s(H) >= 1/9,
# and C(s/2;s) = (R-1)/4 * Var_s(H).   Models: x^2y^2/2 on R^2 (flat valley, like SU(2) constant modes) and x^4 on R.
import numpy as np, scipy.sparse as sp, scipy.linalg as la
def osc(n,w):
    a=sp.diags(np.sqrt(np.arange(1,n+6)),1); q=(a+a.T)/np.sqrt(2*w); d=np.sqrt(w/2)*(a-a.T); q2=q@q
    return q2.toarray()[:n,:n],(-.5*d@d).toarray()[:n,:n],(q2@q2).toarray()[:n,:n]
def spec(K,W):
    e,U=la.eigh(K+W); return e,U.T@W@U,U.T@K@U
def rep(blocks,s,us):
    # ground-state values subtracted from H and W-K first, so that nothing cancels when s is large
    g=min(range(len(blocks)),key=lambda i:blocks[i][0][0]); e0=blocks[g][0][0]; A0=(blocks[g][1]-blocks[g][2])[0,0]
    B=[(e-e0,W-K-A0*np.eye(len(e))) for e,W,K in blocks]
    Z=sum(np.exp(-s*e).sum() for e,A in B); mean=lambda f: sum((np.exp(-s*e)*f(e,A)).sum() for e,A in B)/Z
    H=mean(lambda e,A:e); V=mean(lambda e,A:e*e)-H*H; l=mean(lambda e,A:np.diag(A)); out=[]
    for u in us:
        t=sum((A*A*np.exp(-u*e)[:,None]*np.exp(-(s-u)*e)[None,:]).sum() for e,A in B); out.append((t/Z-l*l)/V)
    return out
q2,k,q4=osc(72,2.2); I=np.eye(36); bl=[]
for p in (0,1):
    for r in (0,1):
        i=np.arange(p,72,2); j=np.arange(r,72,2)
        bl.append(spec(np.kron(k[np.ix_(i,i)],I)+np.kron(I,k[np.ix_(j,j)]),.5*np.kron(q2[np.ix_(i,i)],q2[np.ix_(j,j)])))
q2,k,q4=osc(120,3.0); b1=[spec(k,q4)]
for name,b in (("x^2y^2/2 on R^2",bl),("x^4 on R",b1)):
    for s in (.4,.7,1.,1.5,2.,3.,5.): print("%-16s s=%.1f  R(u/s=.1,.25,.5)="%(name,s),["%.4f"%x for x in rep(b,s,[.1*s,.25*s,.5*s])])
for s in (8.,12.,16.,20.,30.,40.): print("x^4 on R  s=%g  R(s/2)=%.6f   (1/9=.111111)"%(s,rep(b1,s,[.5*s])[0]))
