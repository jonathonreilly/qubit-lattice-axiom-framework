import math, numpy as np, itertools, sys
from weakend import colours, basis
from shapes import V
# thermal part at time 2N with few momenta, vectorised over characters through the group Fourier transform of log-terms
def th2(n,cols,tau=2,cut=1):
    r=np.arange(-cut-1,cut+1); X,Y,Z=[a.ravel() for a in np.meshgrid(r,r,r,indexing='ij')]
    occ=np.array([[math.exp(-2*math.pi*tau*math.sqrt((x+s[0]/n)**2+(y+s[1]/n)**2+(z+s[2]/n)**2)) for x,y,z in zip(X,Y,Z)] for s in cols])
    S=np.array(cols); ch=basis(n,cols); tot=[]
    P=np.array([occ**j for j in range(1,60)]).sum(axis=2)            # (j, colour): sum_k x^j
    for c in ch:
        ph=(S@np.array(c))%n; l=0.0
        for j in range(1,60): l+=2.0/j*(np.cos(2*math.pi*j*ph/n)*P[j-1]).sum()
        tot.append(l)
    tot=np.array(tot); mx=tot.max(); return mx+math.log(np.mean(np.exp(tot-mx)))
for n,m in ((8,(1,2,4)),(16,(1,3,5)),(17,(1,3,5)),(18,(1,3,8)),(19,(1,3,7)),(20,(2,5,6)),(22,(1,3,8))):
    cols=colours(n,m); v=V(n,cols,(1,1,1)); print(n,m,"V=%.3f 15 S(N^3x2N)=%.2f"%(v,15*(2*v+th2(n,cols))),flush=True)
