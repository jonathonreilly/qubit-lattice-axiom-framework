import os
import numpy as np
N=512
ids=np.arange(N)
hamm=np.array([i.bit_count() for i in ids])
def horizontaledges(tilts):
    cost=0
    for i in range(3):
        for j in range(3):
            for d in range(2):
                k=(i+(1-d))%3
                l=(j+d)%3
                cost=cost+(((ids>>(3*i+j))^(ids>>(3*k+l))^((tilts>>d)&1 if i*(1-d)+j*d==2 else 0))&1)
    return cost
H=[horizontaledges(j) for j in range(4)]
W=hamm[ids[:,None]^ids]
def zt(q):
    total=0.
    vk=q**W
    u=vk+vk[::-1]
    D=[]
    for j in [0,1,3]:
        g=q**H[j]
        V=g[:,None]*vk
        p=.5*np.sum(((V@V)*g[None,:])*u)
        total+=p*(2 if j==1 else 1)
        D.append(p)
    return total
for q in [.165,.17,.3,.35,.38,.39,.40,.405,.410,.42,.43,.44,.45,.46,.47,.48,.5]:
    z=zt(q)
    dz=(zt(q+1e-5)-zt(q-1e-5))/2e-5
    print(q,'Z',round(z,5),'Zp',round(q*z+(1-q*q)*dz/81,5),'mean',round(q*dz/z,4))
