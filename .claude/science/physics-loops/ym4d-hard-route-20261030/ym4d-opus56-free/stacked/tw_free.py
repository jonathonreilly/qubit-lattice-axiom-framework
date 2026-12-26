# one-site box 1^4, F_tw = log Z - log Z_tw for the twist eta_12 = eta_30 = -1 (no flat connections); F_tw/beta at small beta from reweighting Haar samples (GUIDE)
import numpy as np
rng=np.random.default_rng(5); n=4000000
q=rng.normal(size=(4,n,4)); q/=np.linalg.norm(q,axis=2,keepdims=True)
def comm(a,b): # (1/2) tr(a b a^-1 b^-1) = 1 - 2 |va x vb|^2
    c=np.cross(a[:,1:],b[:,1:]); return 1-2*(c*c).sum(1)
c={ (m,k):comm(q[m],q[k]) for m in range(4) for k in range(m+1,4)}
S=sum(c.values()); T=S-2*c[(1,2)]-2*c[(0,3)]
print('means',S.mean(),T.mean(),' Var(S)-Var(T) = %.4f (by hand: 2)'%(S.var()-T.var()))
for b in (.05,.2,.5,1.,1.5,2.,3.): print('beta',b,' F_tw/beta = %.4f'%((np.log(np.exp(b*S).mean())-np.log(np.exp(b*T).mean()))/b))
