# Auxiliary elimination on all surrounding plaquettes, direct star curl
from itertools import product,combinations
import numpy as np
axes=range(4)
def hop(x,i,d=1): return tuple(y+d*(j==i) for j,y in enumerate(x))
idx={(x,i):4*(12*x[0]+6*x[1]+3*x[2]+x[3])+i for x in product(range(2),range(2),range(2),range(3)) for i in axes}
def vals(x,i,j):
    return [(x,i,1),(hop(x,i),j,1),(hop(x,j),i,-1),(x,j,-1)]
faces=[(x,i,j) for x in product(range(-1,3),range(-1,3),range(-1,3),range(-1,4)) for i,j in combinations(axes,2) if any((z,l) in idx for z,l,_ in vals(x,i,j))]
even=lambda a:not sum(a)%2
def corners(x,i,j):
    return [x,hop(hop(x,i),j)] if even(x) else [hop(x,i),hop(x,j)]
allcorners=sorted({z for p in faces for z in corners(*p)})
def h(x): return (13*pow(48271,1+allcorners.index(x),2147483647)%2147483647)%1009
def tet(i):return np.ones(3,dtype=np.int64) if not i else 2*np.eye(3,dtype=np.int64)[i-1]-1
def col(x,i,j):
    rot=np.roll(np.prod([tet(k)**(x[k]%2) for k in axes],axis=0),-1)
    return h(x)*rot*(tet(i)-tet(j))
B=np.zeros((288,len(faces)),dtype=np.int64)
for k,p in enumerate(faces):
    x,i,j=p
    # opposite-star contributions have matching signs in the boundary orientation
    C=sum(col(z,i,j) for z in corners(*p))
    for z,l,d in vals(*p):
        if (z,l) in idx:
            a=idx[z,l]
            B[3*a:3*a+3,k]=d*C
for p in (1009,1013,1019):
    A=B.T.copy()%p
    rank=0
    for j in range(A.shape[1]-1,-1,-1):
        c=np.flatnonzero(A[rank:,j])
        if not len(c): continue
        r=rank+c[-1]
        A[[r,rank]]=A[[rank,r]]
        A[rank+1:]=(A[rank+1:]-A[rank+1:,j,None]*(A[rank]*pow(int(A[rank,j]),-1,p)%p))%p
        rank+=1
    assert rank==len(faces)==276
    print(p,rank)
