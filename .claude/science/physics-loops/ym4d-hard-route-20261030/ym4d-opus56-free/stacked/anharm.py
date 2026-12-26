# H = p^2/2 + x^2/2 + lam x^4 (lam < 0 only to first order): C(s/2;s) = -Cov_{s/2}(K,V), the analogue of the covariance at N/2. Exact diagonalization, and first order in lam.
import numpy as np
def C(lam,s,n=120):
    a=np.diag(np.sqrt(np.arange(1,n)),1); x=(a+a.T)/np.sqrt(2); p2=-(a-a.T)@(a-a.T)/2; X2=x@x; V=X2/2+lam*X2@X2; K=p2/2; m=n-12
    H=(K+V)[:m,:m]; K=K[:m,:m]; V=V[:m,:m]; E,U=np.linalg.eigh(H); E=E-E[0]; k=U.T@K@U; v=U.T@V@U; w=np.exp(-s*E/2); Z=(w*w).sum()
    return -((k*v.T*np.outer(w,w)).sum()/Z-(np.diag(k)*w*w).sum()/Z*(np.diag(v)*w*w).sum()/Z)
for s in (1,3,6): print("s = %g: C(s/2;s) for lam = 0, .001, .01, .1, 1:"%s,' '.join('%+.6f'%C(l,s) for l in (0,.001,.01,.1,1)),'  derivative at lam = 0: %+.5f'%((C(1e-4,s)-C(0,s))/1e-4))
