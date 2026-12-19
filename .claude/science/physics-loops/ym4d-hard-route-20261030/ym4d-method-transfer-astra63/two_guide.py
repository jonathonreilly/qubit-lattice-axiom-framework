import numpy as np
from itertools import product, permutations
N=256
ids=np.arange(N)
hw=np.array([i.bit_count() for i in range(2*N)])
edg=[(i*3+j,((i+1-d)%3)*3+((j+d)%3)) for d in range(2) for i in range(3) for j in range(3)]
M=np.array([((ids>>i)^(ids>>j))&1 for i,j in edg])
W=hw[ids[:,None]^ids]
def reps():
    reps=set()
    def trop(z,perm,flip):
        return sum(((z>>(3*(a if not flip else b)+(b if not flip else a)))&1)<<(3*perm[0][a]+perm[1][b]) for a in range(3) for b in range(3))
    for n in range(512):
        if n.bit_count()%2:continue
        if n==min(trop(n,p,flip) for p in product(permutations(range(3)),repeat=2) for flip in (0,1)):reps.add(n)
    return reps
def err(h):
    return sum(x<<i for i,x in enumerate(h))
def defect(mask):
    out=0
    for z in range(18):
        if mask>>z&1:
            i,j=divmod(z%9,3)
            out^=(1<<(3*i+j))^(1<<(3*i+(j-1)%3) if z<9 else (1<<(3*((i-1)%3)+j)))
    return out
def getmasks():
    r=reps();a={}
    for n in sorted(range(2**18),key=int.bit_count):
        if not r:break
        k=defect(n)
        if k in r:a[k]=n;r.remove(k)
    return a
def cost(t,v):
    Q=t**W+t**(9-W)
    Z=[]
    for j in [0,511,511<<9,2**18-1]:
        z=v^j
        D=t**(np.sum(M ^ np.array([(z>>i)&1 for i in range(18)])[:,None],axis=0))
        Y=np.sum(Q*Q*D[:,None]*D[None,:])
        Z.append(Y)
    return Z,sum(y**1.5 for y in Z)
if __name__=='__main__':
    for n,k in getmasks().items():
        z,y=cost(.415,k);print(n, format(n,'09b'),n.bit_count(),k,[round(r,6) for r in z],round(y,6),'one layer',round(y**(1/3),4))
