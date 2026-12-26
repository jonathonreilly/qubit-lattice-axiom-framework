# G_0 V^2 = beta^2 V^2 (<E;E>+<B;B>) at tree level, time distance N/2, continuum twisted box T=L=1 and N x S^3 lattice (time part), to set the scale of c_1 (GUIDE)
import numpy as np
def cont(T=1.,n=12):
    r=np.arange(-n,n); tot=0
    for a in range(3):
        sh=[0. if j==a else .5 for j in range(3)]
        k=[2*np.pi*(r+sh[j]) for j in range(3)]
        K=np.stack(np.meshgrid(*k,indexing='ij'),-1).reshape(-1,3); k2=(K**2).sum(1); w=np.sqrt(k2)
        ok=w>0; K,k2,w=K[ok],k2[ok],w[ok]; f=1/(2*w*np.sinh(np.minimum(w*T/2,300)))
        M=np.einsum('i,ij,ik->jk',f,-K,K)+np.eye(3)*(k2*f).sum(); tot+=(M**2).sum()
    return tot*T*T   # V^2 = T^2 for L=1
for T in (1.,.5,1.5,3.): print('T/L =',T,' G0 V^2 =',cont(T))
