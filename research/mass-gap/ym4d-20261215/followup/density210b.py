"""HD210b. Python 3 with NumPy. Finite law only."""
import numpy as np
from itertools import product
from math import sin, log

angles=np.linspace(1/3,2,101)
assert min(abs(np.exp(1j*angles)-1))>=2*sin(1/6)-1e-14
assert abs(np.exp(2j*np.pi)-1)<1e-14  # a lower displacement alone would fail
M=3
X=np.array(list(product([-1.,1.],repeat=M+1)))
signs=np.array(list(product([-1.,1.],repeat=M)))
f=.4*X[:,0,None]+.55*X[:,1:]
channel=np.prod((1+f[:,None,:]*signs)/2,axis=2)
conditional=channel/channel.sum(axis=0)
means=conditional.T@f
prior=channel.mean(axis=0)
D=np.zeros_like(f)
for i in range(M):
    for j,s in enumerate(signs):
        mask=np.all(signs[:,:i]==s[:i],axis=1)
        p=prior[mask]@signs[mask,i]/prior[mask].sum()
        D[:,i]+=channel[:,j]*(s[i]-p)
    assert np.mean(D[:,i]*f[:,i])>=.55**2-1e-12
assert np.linalg.norm(D-f)>0.01
for rho in (.1,.6,.93):
    P=np.prod((1+rho*X[:,None,:]*X)/2,axis=2)
    for u in (1,2,5):
        A=np.linalg.matrix_power(P,u)
        joint=channel.T@A/len(X)
        info=(joint*np.log(joint*len(X)/prior[:,None])).sum()
        heat=log((A*A).sum())
        total=(D*(A@D)).sum()/len(X)
        assert total*total <= 2*M*info+1e-12
        assert info<=heat+1e-12
        print(rho,u,round(total,8),round(info,8),round(heat,8))
