# F1: ell^2 tail of the plaquette kernel when the lattice Green function field is cut at radius R (abelian, free).
import os,math
for o in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS"): os.environ[o]="1"
import numpy as np
N=40
k=2*np.pi*np.fft.fftfreq(N); s=(2-2*np.cos(k)).astype(np.float32)
lap=s[:,None,None,None]+s[None,:,None,None]+s[None,None,:,None]+s[None,None,None,:]
lap[0,0,0,0]=1; g=1/lap; g[0,0,0,0]=0
G=np.fft.ifftn(g).real.astype(np.float32); del g,lap
def bd(f,a): return f-np.roll(f,1,a)
def fd(f,a): return np.roll(f,-1,a)-f
# link field A = d^* G delta_{(0,1)}: curl of A reproduces the projector on closed 2-forms
A=np.zeros((4,)+G.shape,np.float32); A[0]=-(-bd(G,1))*1.0; A[1]=-bd(G,0)
# sign check through equipartition: (dA)_{01}(0) should be +-1/2
def curl(A,a,b): return fd(A[b],a)-fd(A[a],b)
c=curl(A,0,1)[0,0,0,0]
if abs(abs(c)-0.5)>0.02: A[0]*=-1; c=curl(A,0,1)[0,0,0,0]
print("(P)_{pp} =",c,"(free value 1/2)")
if c<0: A=-A
x=(np.arange(N)+N//2)%N-N//2
r2=np.zeros(G.shape,np.float32)
X=np.meshgrid(x,x,x,x,indexing='ij',sparse=True)
mid=[]
for a in range(4):
    Y=[X[i]+(0.5 if i==a else 0)-(0.5 if i<2 else 0) for i in range(4)]
    mid.append(np.sqrt(sum(y.astype(np.float32)**2 for y in Y)))
def tail(psi):   # psi = 1 - chi on links
    B=np.stack([A[a]*psi(mid[a]) for a in range(4)]); t=0.0
    for a in range(4):
        for b in range(a+1,4): t+=float((curl(B,a,b)**2).sum(dtype=np.float64))
    return t
for R in (4,5,6,8,10):
    sharp=tail(lambda r:(r>R)*1.0)
    lin=tail(lambda r:np.clip(2*r/R-1,0,1))
    best=tail(lambda r:np.minimum(1,(r/R)**4))
    print(R,"R^4*tail: sharp %.3f  linear from R/2 %.3f  best radial %.3f   (R^3*sharp %.3f)"%(sharp*R**4,lin*R**4,best*R**4,sharp*R**3))
for n in range(1,8): print("n",n,"one factor",round((n+1)/(n+3),3),"both",round(2*(n+1)/(n+5),3))
