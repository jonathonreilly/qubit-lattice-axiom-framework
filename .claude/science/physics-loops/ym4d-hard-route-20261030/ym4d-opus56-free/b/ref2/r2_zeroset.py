# Referee 2: random-start minimisation of the twisted SU(2) action (all configurations, not only constant ones) and holonomies at S=0.
import numpy as np, itertools, sys
from scipy.optimize import minimize
rng=np.random.default_rng(20261222)
def qm(p,q):   # quaternion product, q0 + q.(i sigma):  (i s_a)(i s_b) = -delta - i eps_abc s_c
    p0,pv,q0,qv=p[...,0:1],p[...,1:],q[...,0:1],q[...,1:]
    return np.concatenate([p0*q0-(pv*qv).sum(-1,keepdims=True), p0*qv+q0*pv-np.cross(pv,qv)],-1)
def qc(p): return p*np.array([1,-1,-1,-1.])
def lattice(dims,tw):
    st=list(itertools.product(*map(range,dims))); ix={v:i for i,v in enumerate(st)}
    def sh(v,m): w=list(v); w[m]=(w[m]+1)%dims[m]; return tuple(w)
    P=[];s=[]
    for v in st:
        for m,r in itertools.combinations(range(4),2):
            P.append((4*ix[v]+m,4*ix[sh(v,m)]+r,4*ix[sh(v,r)]+m,4*ix[v]+r)); s.append(-1. if (m,r) in tw and v[m]==0 and v[r]==0 else 1.)
    return st,ix,np.array(P),np.array(s)
def fg(z,P,s):
    q=z.reshape(-1,4); r=np.linalg.norm(q,axis=1,keepdims=True); W=q/r
    A,B,C,D=W[P[:,0]],W[P[:,1]],qc(W[P[:,2]]),qc(W[P[:,3]])
    val=(1-s*qm(qm(A,B),qm(C,D))[:,0]).sum()
    G=np.zeros_like(W); S=-s[:,None]
    np.add.at(G,P[:,0],S*qc(qm(B,qm(C,D)))); np.add.at(G,P[:,1],S*qc(qm(qm(C,D),A)))
    np.add.at(G,P[:,2],S*qm(qm(D,A),B));     np.add.at(G,P[:,3],S*qm(qm(A,B),C))
    G=(G-(G*W).sum(1,keepdims=True)*W)/r
    return val,G.ravel()
def loop(W,ix,dims,mu,base=(0,0,0,0)):
    M=np.array([1.,0,0,0]); v=list(base)
    for k in range(dims[mu]):
        M=qm(M,W[4*ix[tuple(v)]+mu]); v[mu]=(v[mu]+1)%dims[mu]
    return M
for dims,tw,nt in (((2,2,3,3),{(0,1)},40),((2,2,3,4),{(0,1)},16),((3,3,3,3),{(0,1)},8),((2,2,3,3),{(0,1),(2,3)},24)):
    st,ix,P,s=lattice(dims,tw); vals=[]; hol=set(); worst=0
    for t in range(nt):
        z=rng.normal(size=4*4*len(st))
        if t%2: # start close to the identity instead of a hot start
            z=np.tile([1.,0,0,0],4*len(st))+0.4*z
        r=minimize(fg,z,args=(P,s),jac=True,method="L-BFGS-B",options=dict(maxiter=20000,maxfun=40000,ftol=1e-16,gtol=1e-11,maxcor=30)); vals.append(r.fun)
        if r.fun<1e-10:
            q=r.x.reshape(-1,4); W=q/np.linalg.norm(q,axis=1,keepdims=True); h=[loop(W,ix,dims,m) for m in range(4)]
            worst=max(worst,abs(h[0][0]),abs(h[1][0]),abs((h[0][1:]*h[1][1:]).sum()),1-abs(h[2][0]),1-abs(h[3][0]))
            hol.add((int(np.sign(h[2][0])),int(np.sign(h[3][0]))))
    v=np.sort(vals); print("dims",dims,"twists",sorted(tw),"starts",nt,"reached S<1e-10:",int((v<1e-10).sum()),"other local minima:",np.unique(np.round(v[v>=1e-10],4))[:8],"smallest S %.4g"%v[0])
    if hol: print("   at S=0: (P3,P4) signs seen",sorted(hol)," max deviation of tr P1, tr P2, u.w, |P3|-1, |P4|-1: %.1e"%worst)
