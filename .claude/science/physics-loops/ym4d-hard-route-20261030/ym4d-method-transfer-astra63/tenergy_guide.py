import numpy as np
ids=np.arange(512)
hw=np.array([i.bit_count() for i in ids])
def hor(d):
    out=0
    for i in range(3):
        for j in range(3):
            k,l=(i+(1-d))%3,(j+d)%3
            out=out+(((ids>>(3*i+j))^(ids>>(3*k+l)))&1)
    return out
H=hor(0)
R=hor(1)
W=hw[ids[:256,None]^ids[:256]]
def tr(t):
    M=t**W+t**(9-W)
    sums=0
    exact=0
    for j in range(3):
        D=t**((H if j<1 else 9-H)+(R if j<2 else 9-R))[:256]
        T=D[:,None]*M
        e=(T*T.T).sum()
        g=(T@T*T.T).sum()
        print('frob',j,round(e,5),round(e**1.5,6),round(g,6))
        sums+= (2 if j==1 else 1)*e**1.5
        exact+= (2 if j==1 else 1)*g
    print('t',t,'bound',sums,'exact',exact)
for t in [.415,.42,.43,.44,.5]:tr(t)
