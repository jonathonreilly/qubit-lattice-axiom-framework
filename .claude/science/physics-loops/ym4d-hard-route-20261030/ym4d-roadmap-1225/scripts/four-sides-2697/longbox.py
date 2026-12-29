# weak-coupling end for boxes N^3 x (tau N), twist m in the space planes, neutral states: S(tau) = tau V + thermal(tau); D_tw = 15 S(tau)
import math, itertools, numpy as np
from math import gcd
from weakend import colours, basis, Svac
def Sth(n,cols,chars,tau,cut=3):
    m=np.arange(-cut,cut+1); X,Y,Z=[a.ravel() for a in np.meshgrid(m,m,m,indexing='ij')]
    occ=[np.exp(-2*math.pi*tau*np.sqrt((X+s[0]/n)**2+(Y+s[1]/n)**2+(Z+s[2]/n)**2)) for s in cols]
    L=[sum(-2*np.log(1-np.exp(2j*math.pi*((c[0]*s[0]+c[1]*s[1]+c[2]*s[2])%n)/n)*x).sum() for s,x in zip(cols,occ)) for c in chars]
    return math.log(np.mean(np.exp(np.array(L))).real)
for n in range(2,10):
    best=None; seen=set()
    for m in itertools.product(range(0,n),repeat=3):
        if gcd(gcd(m[0],m[1]),gcd(m[2],n))!=1 or tuple(sorted(m))!=m: continue
        cols=colours(n,m); V=Svac(n,m,cols)
        if best is None or V<best[0]-1e-9: best=(V,m,cols)
    V,m,cols=best; ch=basis(n,cols); row=[]
    for tau in (1,1.5,2,3):
        row.append((tau,round(15*(tau*V+Sth(n,cols,ch,tau)),2)))
    print("n=%d m=%s V=%.4f"%(n,m,V),"15 S(tau):",row)
