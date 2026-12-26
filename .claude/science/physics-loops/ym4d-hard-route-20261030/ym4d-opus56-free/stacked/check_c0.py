# c_0(t) = (V^2/2) sum <F_0i^a(t) F_jk^a(0)>^2, and <F_0j F_jk> = (1/2) S^-3 sum_k khat_k^2 [D(t+1)-D(t)] with D(t) = propagator 1/khat^2 at fixed space momentum; so c_0(t) > 0 unless t+1/2 = N/2
import numpy as np
from fastc1 import Fast, planes
from Tgen import nus
def c0(N,L,tw):
    f=Fast(N,L,tw); B=[planes.index(p) for p in ((1,2),(1,3),(2,3))]; tot=np.zeros(N); err=0.
    for a in range(3):
        ks=[2*np.pi/L[j]*(np.arange(L[j])+nus(tw)[a][j]) for j in range(3)]; k=np.stack(np.meshgrid(*ks,indexing='ij'),-1).reshape(-1,3); kh2=(2*np.sin(k/2))**2; w=2*np.arcsinh(np.sqrt(kh2.sum(1))/2)
        for q in B:
            Y=f.gather(a,f.applyP(a,sum(f.unit(a,q,(0,0,0,0),i) for i in range(4)))).sum(0).reshape(6,*f.d)
            for i in (1,2,3):
                g=Y[planes.index((0,i)),:,0,0,0]; tot+=g**2
                j,l=planes[q]
                if i in (j,l):                      # common direction i, the other direction is o
                    o=l if i==j else j; D=lambda t: np.cosh(w*(N/2-t%N))/(2*np.sinh(w)*np.sinh(w*N/2))
                    pred=np.array([.5*np.mean(kh2[:,o-1]*(D(t+1)-D(t))) for t in range(N)]); err=max(err,min(abs(g-pred).max(),abs(g+pred).max()))
                else: err=max(err,abs(g).max())
    return f.V**2/2*tot,err
for N,L,tw in ((3,(2,2,2),'3'),(4,(2,2,2),'3'),(5,(2,3,4),'3'),(6,(1,1,1),'3'),(5,(1,2,1),'1'),(4,(2,1,3),'1')):
    c,e=c0(N,L,tw); print(N,L,tw,'c_0(t+1/2) =',np.round(c,6),' deviation from the formula %.0e'%e)
