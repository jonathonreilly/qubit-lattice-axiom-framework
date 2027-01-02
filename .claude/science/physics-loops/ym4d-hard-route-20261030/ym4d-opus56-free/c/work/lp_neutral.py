# GUIDE only (floating point). One cube n^3, levels x=exp(-E) at period n, period v in units of n.
# Classes (averaged over the slice chi_1=m_1=0): e, a, c (electric, magnetic, dyonic), D (misaligned, p=+-1/2,..), N (neutral excited).
# Exact: for odd j, even l with l^2 = +-1 mod j, at v=1/j:  sum_{e,a,c} cos + 2 sum_D cos = 1 + sum_N cos ,  phase cos(2 pi p l/j)
# Positivity at every v:  a+c+e-2D <= 1+N ; c <= a ; every class <= 1+N ; plus the three one-type positivities.
import sys, numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
def run(K,s0,vobj=0.5,use_rot=True,verbose=False):
    E=np.unique(np.concatenate([np.linspace(0,12,121),np.linspace(12,60,97),np.linspace(60,240,46)]))
    d=(1+s0)/2; Emin=-K*np.log(d)            # paired levels: x^(1/K) <= (1+s0)/2
    var=[]                                    # (class,E,p)
    for p in range(0,6):
        for En in E:
            if p>0 and En<Emin-1e-9: continue
            for cl in 'ea': var.append((cl,En,p))
            if En>=np.log(2/(1+s0**K))-1e-9: var.append(('c',En,p))
            if En>0: var.append(('N',En,p))
    for h in range(0,5):
        for En in E:
            if En>=Emin-1e-9: var.append(('D',En,h+.5))
    # make the boundary levels available exactly
    for p in range(1,6):
        for cl in 'eac': var.append((cl,Emin,p))
    for h in range(0,5): var.append(('D',Emin,h+.5))
    var.append(('c',np.log(2/(1+s0**K)),0))
    cl=np.array([v[0] for v in var]); En=np.array([v[1] for v in var]); p=np.array([v[2] for v in var],float)
    I={c:(cl==c).astype(float) for c in 'eacDN'}
    Aeq=[];beq=[];Aub=[];bub=[]
    for j in range(1,int(K)+1,2):
        for l in range(0,j+1,2):
            r=(l*l)%j if j>1 else 0
            ok = j==1 or r==1%j or (use_rot and r==(j-1)%j)
            if not ok or (j==1 and l>0): continue
            w=np.exp(-En/j)*np.cos(2*np.pi*p*l/j)
            Aeq.append(w*(I['e']+I['a']+I['c']+2*I['D']-I['N'])); beq.append(1.0)
    vs=np.unique(np.concatenate([np.linspace(1/K,1,40),np.linspace(1,3,9)]))
    for v in vs:
        w=np.exp(-En*v)
        Aub.append(w*(I['e']+I['a']+I['c']-2*I['D']-I['N'])); bub.append(1.0)
        for (q,r,t) in (('e','a','c'),('a','e','c'),('c','a','e')):
            Aub.append(w*(-3*I[q]+I[r]+I[t]+2*I['D']-I['N'])); bub.append(1.0)
        Aub.append(w*(I['c']-I['a'])); bub.append(0.0)
        for q in 'eaD': Aub.append(w*(I[q]-I['N'])); bub.append(1.0)
    Aub.append(np.exp(-En/K)*I['N']); bub.append(s0)
    obj=-(np.exp(-En*vobj)*I['c'])
    res=linprog(obj,A_ub=np.array(Aub),b_ub=np.array(bub),A_eq=np.array(Aeq),b_eq=np.array(beq),bounds=(0,None),method='highs')
    if verbose and res.status==0:
        for i in np.argsort(-res.x)[:25]:
            if res.x[i]>1e-6: print(var[i][0],round(var[i][1],3),var[i][2],round(res.x[i],5))
    return res.status, (-res.fun if res.status==0 else None)
if __name__=='__main__':
    for s0 in (1e-2,1e-4):
        for K in (3,4,5,6,8,10,13,16,20,24,28,32):
            a=run(K,s0,use_rot=False); b=run(K,s0)
            print('s0=%g K=%d  sup c(n/2): swap only %s | with rotation %s'%(s0,K,a[1],b[1]),flush=True)
