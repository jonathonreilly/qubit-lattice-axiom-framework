# Sign of Cov(E(t),B(0)) in the vacuum of the twisted cube (m=(1,1,1), continuum, infinite time side), g -> 0 with tau = g^2 t/(16 pi^2 L) fixed.
# Only the lowest shell of gluons (|k| = sqrt2 pi/L) contributes.  Cov = (1/4) sum_n (p_n - q_n) e^{-E_n t},
# p_n, q_n = squared matrix elements of the action densities E+B, E-B between vacuum and two-gluon state n (levels and vectors from levels2g.py).
import numpy as np, itertools, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import levels2g as L
gam=(-5.43,-1.16)
def run(gam):
    lev=[]
    Ks=[np.array(K,float) for K in itertools.product((0,1,-1),repeat=3)]
    for K in Ks:
        S=L.states(K)
        if not S: continue
        H=L.matrix(K,gam,L.sg); w,U=np.linalg.eigh((H+H.T)/2)
        vp=np.zeros(len(S)); vm=np.zeros(len(S))
        for i,(a,k1,k2,l1,l2,same) in enumerate(S):
            e1=L.pols(k1)[l1][1:]; e2=L.pols(k2)[l2][1:]
            el=L.om**2*(e1@e2); mg=np.cross(k1,e1)@np.cross(k2,e2)
            f=(np.sqrt(2) if (same and l1==l2) else 2.0)
            vp[i]=f*(el-mg); vm[i]=f*(el+mg)
        P=(U.T@vp)**2; Q=(U.T@vm)**2
        for n in range(len(S)): lev.append((w[n],P[n],Q[n],int(round(K@K))))
    return np.array(lev)
for g in (gam,gam[::-1]):
    A=run(g); tot=A[:,1].sum()
    print('one-gluon shifts (in-plane, along colour axis):',g,' number of states',len(A))
    print(' total strength E+B, E-B (must agree):',A[:,1].sum()/tot,A[:,2].sum()/tot)
    for kk in (0,1,2):
        B=A[A[:,3]==kk]; vals=sorted(set(np.round(B[:,0],2)))
        print('  |K|^2 =',kk,':',' '.join('%.2f:(%.4f,%.4f)'%(x,B[abs(B[:,0]-x)<.02,1].sum()/tot,B[abs(B[:,0]-x)<.02,2].sum()/tot) for x in vals))
    slope=-(A[:,0]*(A[:,1]-A[:,2])).sum()/tot; print(' slope at tau=0 of (P-Q):',slope)
    tau=np.concatenate([np.linspace(0,.2,2001),np.linspace(.2,5,2001)])
    d=((A[:,1]-A[:,2])[None,:]*np.exp(-np.outer(tau,A[:,0]))).sum(1)/tot; r=(A[:,1][None,:]*np.exp(-np.outer(tau,A[:,0]))).sum(1)/(A[:,2][None,:]*np.exp(-np.outer(tau,A[:,0]))).sum(1)
    print(' min over tau in (0,5] of P-Q:',d[1:].min(),' min of ratio R:',r.min(),'  R at tau=.01,.02,.05,.1:',[float('%.4g'%np.interp(x,tau,r)) for x in (.01,.02,.05,.1)])
