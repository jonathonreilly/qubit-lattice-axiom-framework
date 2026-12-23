# Guide: best c in 48<grad f,grad L f> >= c |C grad f|^2 for translation-invariant quadratic f in the Gaussian law.
# With H(k)=p^2 Pi_k and K=Pi K Pi the ratio is 2-(1/12) sum_mu (p^2 a+p'^2 a')(a+a') / (tr K^2+tr K'^2), a=diag K,
# k'=k+(pi,pi,pi,pi).  Min of tr K^2 at fixed diagonal a is a^T G^{-1} a, G_{mu nu}=|Pi_{mu nu}|^2.
import numpy as np, os
from scipy.optimize import minimize
assert os.environ.get("OPENBLAS_NUM_THREADS")=="1"
def ratio(k):
    k=np.asarray(k,float); v=np.exp(1j*k)-1; w=-np.exp(1j*k)-1
    p=(abs(v)**2).sum(); q=(abs(w)**2).sum()
    if p<1e-14 or q<1e-14: return np.nan
    G=abs(np.eye(4)-np.outer(v,v.conj())/p)**2; Gq=abs(np.eye(4)-np.outer(w,w.conj())/q)**2
    def rt(A): e,U=np.linalg.eigh(A); return U@np.diag(np.sqrt(np.clip(e,0,None)))@U.T
    R=np.zeros((8,8)); R[:4,:4]=rt(G); R[4:,4:]=rt(Gq)
    B=np.kron(np.array([[p,8.],[8.,q]]),np.eye(4))
    return 2-np.linalg.eigvalsh(R@B@R)[-1]/12
rng=np.random.default_rng(3); vals=[(ratio(k),k) for k in rng.uniform(-np.pi,np.pi,(20000,4))]
soft=[(ratio(k),k) for k in rng.normal(size=(20000,4))*1e-3]
vals.sort(key=lambda t:t[0]); soft.sort(key=lambda t:t[0])
print("generic momenta: min ratio",round(vals[0][0],5)," max",round(vals[-1][0],5))
print("soft momenta |k|~1e-3: min ratio",round(soft[0][0],5),"direction",np.round(soft[0][1]/np.linalg.norm(soft[0][1]),3))
best=min([minimize(lambda x:ratio(x),v[1],method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-12,maxiter=4000)).fun for v in vals[:3]]+[soft[0][0]])
for name,n in (("axis",(1,0,0,0)),("face",(1,1,0,0)),("cube",(1,1,1,0)),("diag",(1,1,1,1))):
    print("  soft limit, direction",name,":",round(ratio(1e-4*np.array(n)),6))
print("smallest ratio found",round(best,6)," (sharp constant 1 fails, a constant below this is not excluded here)")
