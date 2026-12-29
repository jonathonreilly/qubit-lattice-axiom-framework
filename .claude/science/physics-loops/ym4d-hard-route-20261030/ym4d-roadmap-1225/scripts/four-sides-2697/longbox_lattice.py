# check of the N^3 x 2N values on finite lattices, from the Gaussian determinants (formula (1.1) with the time 2N)
import numpy as np, math
from weakend import colours, basis
def sigma(n,cols,chars,N,T):
    k=2*math.pi*np.arange(N)/N; X,Y,Z=[a.ravel() for a in np.meshgrid(k,k,k,indexing='ij')]; kap=[]
    for s in cols:
        w2=sum(4*np.sin((A+2*math.pi*si/(n*N))/2)**2 for A,si in zip((X,Y,Z),s)); kap.append(2*np.arcsinh(np.sqrt(w2)/2))
    vac=-T*sum(a.sum() for a in kap); L=[]
    for c in chars:
        L.append(sum(-2*np.log(np.abs(1-np.exp(2j*math.pi*((c[0]*s[0]+c[1]*s[1]+c[2]*s[2])%n)/n)*np.exp(-T*a))).sum() for s,a in zip(cols,kap)))
    L=np.array(L); mx=L.max(); return vac+mx+math.log(np.mean(np.exp(L-mx)))
for n,m,Ns in ((2,(1,1,1),(2,3,4,6,8,12)),(3,(1,1,1),(2,4,8,12)),(5,(1,1,2),(2,4,8,12)),(8,(1,2,4),(2,4,8))):
    cols=colours(n,m); ch=basis(n,cols)
    print(n,m,"cube:",[(N,round(16*sigma(n,cols,ch,N,N)-sigma(n,cols,ch,2*N,2*N),2)) for N in Ns]," N^3x2N:",[(N,round(16*sigma(n,cols,ch,N,2*N)-sigma(n,cols,ch,2*N,4*N),2)) for N in Ns])
