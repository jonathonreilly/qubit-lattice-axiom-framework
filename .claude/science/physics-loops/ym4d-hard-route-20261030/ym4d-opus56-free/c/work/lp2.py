# GUIDE only (floating point). Largest dyonic weight c(v0) compatible with the exact constraints on one cube.
import sys, time
from math import log,exp,cos,pi
sys.path.insert(0,sys.argv[1]); from simplex import solve
def rels(K,mode):
    out=[]
    for j in range(1,int(K)+1,2):
        if j==1: out.append((1,0)); continue
        for l in range(2,j+1,2):
            r=l*l%j
            if r==1 or (mode=='rot' and r==j-1): out.append((j,l))
    return out
def build(K,s0,v0,mode):
    d=(1+s0)/2; Emin=-K*log(d); Ec=log(2/(1+s0**K))
    g=[0]+[0.02*1.22**i for i in range(48)]
    g=sorted(set([round(x,6) for x in g if x<250]+[Emin,Ec]+[Emin*f for f in (1.05,1.1,1.2,1.4,1.7,2.,2.5,3.)]))
    var=[]
    for En in g:
        for p in range(0,5):
            if p>0 and En<Emin-1e-12: continue
            var+= [('e',En,p),('a',En,p)]
            if En>=Ec-1e-12: var.append(('c',En,p))
            if En>0: var.append(('N',En,p))
        if En>=Emin-1e-12: var+=[('D',En,h+.5) for h in range(4)]
    R=rels(K,mode); vs=sorted(set([1/K*(K**(i/9)) for i in range(10)]+[1.5,2.,3.]))
    if mode=='pos': R=[(1,0)]
    cu=[];ce=[];cost=[]
    for (k,En,p) in var:
        u=[]; q=[]
        for (j,l) in R:
            w=exp(-En/j)*cos(2*pi*p*l/j); q.append(w*({'e':1,'a':1,'c':1,'D':2,'N':-1}[k]))
        for v in vs:
            w=exp(-En*v)
            u.append(w*{'e':1,'a':1,'c':1,'D':-2,'N':-1}[k])
            u.append(w*{'e':-3,'a':1,'c':1,'D':2,'N':-1}[k])
            u.append(w*{'a':-3,'e':1,'c':1,'D':2,'N':-1}[k])
            u.append(w*{'c':-3,'e':1,'a':1,'D':2,'N':-1}[k])
            u.append(w*{'c':1,'a':-1}.get(k,0))
            for t in 'eaD': u.append(w*(1 if k==t else -1 if k=='N' else 0))
        u.append(exp(-En/K) if k=='N' else 0)
        cu.append(u); ce.append(q); cost.append(exp(-En*v0) if k=='c' else 0)
    bu=[]
    for v in vs: bu+= [1,1,1,1,0,1,1,1]
    bu.append(s0)
    return var,cu,ce,cost,bu,[1.0]*len(R),R
if __name__=='__main__':
    for s0 in (1e-2,1e-4):
        for K in (4,6,8,12,16,20,24,32):
            row=[]
            for mode in ('pos','swap','rot'):
                t=time.time(); var,cu,ce,cost,bu,be,R=build(K,s0,.5,mode)
                st,val,sol,y=solve(cu,ce,cost,bu,be)
                row.append('%s:%s %.3g (%.0fs)'%(mode,st,val,time.time()-t))
            print('s0=%g K=%d  sup c(n/2)  '%(s0,K)+'   '.join(row),flush=True)
