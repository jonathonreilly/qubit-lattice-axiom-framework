# sharp cut of G itself (with the torus constant and r^2 term removed so that G ~ 1/(4 pi^2 r^2)) against sharp cut of dG
import numpy as np
N=32
k=2*np.pi*np.fft.fftfreq(N)
K=np.meshgrid(k,k,k,k,indexing='ij')
lap=sum(2-2*np.cos(q) for q in K); lap[0,0,0,0]=1.0
Gh=1/lap; Gh[0,0,0,0]=0.0
G=np.real(np.fft.ifftn(Gh))
x=np.arange(N); x=np.where(x>N//2,x-N,x)
X=np.meshgrid(x,x,x,x,indexing='ij')
r2=sum(q.astype(float)**2 for q in X); r=np.sqrt(r2)
Ginf0=0.1549333902
G=G+(Ginf0-G[0,0,0,0])-r2/(8*N**4)      # Lap of r^2/(8V) = 1/V
for R in (4,8,12): print("R",R,"G*4pi^2R^2",G[R,0,0,0]*4*np.pi**2*R*R)
fwd=lambda f,m: np.roll(f,-1,axis=m)-f
bwd=lambda f,m: f-np.roll(f,1,axis=m)
mask=(r<15)
def norm_from_links(L,mask):
    tot=0
    for a in range(4):
        for b in range(a+1,4):
            T=-(bwd(L[b],a)-bwd(L[a],b)); tot+=np.sum((T**2)[mask])
    return tot
def links(f):
    z=np.zeros_like(f); return [-fwd(f,1),fwd(f,0),z,z]
prevA=prevB=None
for R in (3,4,5,6,7,8,9,10,11,12,13):
    cut=(r>R).astype(float)
    A=norm_from_links(links(cut*G),mask)
    LB=[cut*l for l in links(G)]
    B=norm_from_links(LB,mask)
    print(R,"A*R",A*R,"A*R^3",A*R**3,"  B*R^3",B*R**3)
