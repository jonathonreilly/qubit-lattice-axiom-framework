import numpy as np
from itertools import combinations
edges=[(i,j) for i,j in combinations(range(6),2) if i//2!=j//2]
tree={0}; off=[]
for i,(a,b) in enumerate(edges):
    if not {a,b}<=tree: tree.update([a,b])
    else: off.append(i)
k=2**len(off)
sg=np.array([[1 if i not in off or not (j&(1<<off.index(i))) else -1 for i in range(12)] for j in range(k)])
F=(-1.)**np.array([[(j&i).bit_count() for j in range(k)] for i in range(k)])
M=np.zeros((k,6,6))
for i,(a,b) in enumerate(edges): M[:,a,b]=M[:,b,a]=sg[:,i]
def lp(A,p=448/257): return np.sum(abs(A)**p,axis=0)**(1/p)
def compute(x):
    d=(1+3*x*x)*np.eye(6)-x*M
    H=(1-x*x)*np.linalg.inv(d)
    Z=((1-x*x)**6*np.linalg.det(d))**-2
    H=H-np.eye(6)
    h=np.einsum('ab,bij->aij',F,H)/k
    w=np.einsum('ab,b,bij->aij',F,Z,H)/k
    z=F@Z/k
    print('x',x,'star weights l1/inf/p',sum(z),z.max(),lp(z), 'third',sorted(z)[-3])
    forA=[('path',h),('with closed',w)]
    for label,A in forA:
        print(label,'[self,opp,adj] sum/max/p',A.sum(0)[0,:3],A.max(0)[0,:3],lp(A)[0,:3], 'all row',A.sum(0)[0].sum(),'p-row',lp(A)[0].sum())
    multi=np.ones(k)
    for v in [2,3,4,5,6]:
        multi=np.ones(k)
        best=[0]*7
        # mixed norm by Minkowski-Fourier conjugate
        q=448/191
        print('multi',v,'HY',(np.mean(abs(H[:,0,2])**(q*v)))**(1/(q*v)),'actual',lp(F@(H[:,0,2]**v)/k)**(1/v))
for x in [.207,.212,.22,.23,.24]: compute(x)
