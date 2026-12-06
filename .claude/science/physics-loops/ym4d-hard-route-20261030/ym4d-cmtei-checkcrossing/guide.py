# Floating-point GUIDES only (not proof steps) for row 2263.
import numpy as np, itertools
from scipy.special import ive
rng=np.random.default_rng(1)
# (a) spectral route to the convolution gap: eigenvalue on spin j block = I_{2j+1}(k)/I_1(k)
ks=np.concatenate([np.linspace(1e-6,5,500),np.logspace(0.7,4,500)])
r2=ive(2,ks)/ive(1,ks); worst=min((1-r2)*(1+ks)); print("min (1-I2/I1)(1+k) =",worst)
mono=all((ive(n,ks)/ive(1,ks)<=r2+1e-15).all() for n in range(3,40)); print("I_n/I_1<=I_2/I_1 for n=3..39:",mono)
# (b) identity (6) and comparison (4) on a toy log-affine kernel: |E|=2 'links', N points of S^3 each
N=5; E=2; beta=0.7
pts=rng.normal(size=(N,4)); pts/=np.linalg.norm(pts,axis=1)[:,None]
states=list(itertools.product(range(N),repeat=E)); S=len(states)
X=np.array([[pts[i] for i in st] for st in states])  # S x E x 4
sx=np.exp(0.3*rng.normal(size=S))                     # arbitrary positive 'spatial' half weight
dot=np.einsum('aek,bek->ab',X,X)
A=sx[:,None]*np.exp(beta*(dot-E))*sx[None,:]
w,V=np.linalg.eigh(A); lam0=w[-1]; psi=np.abs(V[:,-1])
print("A PSD (min eig):",w[0]>-1e-12)
Ev=rng.random(S)<0.4; ind=Ev.astype(float)
def crossing_B(t,B):
    cap=np.linalg.matrix_power(A,B)@sx
    At=np.linalg.matrix_power(A,t)
    Z=cap@At@cap; p=(cap*ind)@At@cap/Z
    Q=(cap*ind)@At@(cap*(1-ind))/Z
    return Q,p,cap,Z
for t in (1,2,3):
    Q,p,cap,Z=crossing_B(t,3)
    # pair transfer with tanh J
    diff=X[:,None,:,:]-X[None,:,:,:]          # (x,y) -> x-y, S x S x E x 4
    Df=diff.reshape(S*S,E*4)
    J=0.5*beta*(Df@Df.T)
    K2=np.kron(A,A)*np.tanh(J)
    d=(ind[:,None]-ind[None,:]).reshape(-1)
    c2=np.kron(cap,cap)
    num=(c2*d)@np.linalg.matrix_power(K2,t)@(c2*d)/Z**2
    print(f"t={t}: Q/(p(1-p))={Q/(p*(1-p)):.12f}  RHS(6)={1-num/(2*p*(1-p)):.12f}")
# (4): ratio of P_B to P_inf on the two-time marginal, vs C_delta from (3)
dstar=np.exp(-2*beta*E); delta=0.5
B=int(np.ceil(np.log(1/(delta*dstar))/dstar)); C=((1+delta)/(1-delta))**2
t=2; cap=np.linalg.matrix_power(A/lam0,B)@sx
At=np.linalg.matrix_power(A/lam0,t)
PB=np.outer(cap,cap)*At; PB/=PB.sum()
Pinf=np.outer(psi,psi)*At; Pinf/=Pinf.sum()
R=PB/Pinf; print("B=",B," ratio range",R.min(),R.max()," C_delta=",C)
# (c) Cheeger-type (10) on random reversible PSD chains, brute force over all sets
bad=0
for trial in range(200):
    n=8; G=rng.random((n,n)); K=G@G.T + np.diag(rng.random(n))  # PSD symmetric positive kernel
    pi0=rng.random(n)+0.1
    # build reversible M with stationary pi from symmetric positive W: M=W/rowsum
    W=K*np.outer(pi0,pi0); pi=W.sum(1)/W.sum(); M=W/W.sum(1)[:,None]
    Dh=np.diag(np.sqrt(pi)); Sym=Dh@M@np.linalg.inv(Dh); ev=np.sort(np.linalg.eigvalsh((Sym+Sym.T)/2))
    for t in (1,3):
        Mt=np.linalg.matrix_power(M,t); q=max(abs(ev[0]),ev[-2]); gap=1-q**t
        g=min(((pi*a)@Mt@(1-a))/((pi@a)*(1-pi@a)) for m in range(1,2**n-1) for a in [np.array([(m>>i)&1 for i in range(n)],float)])
        if not (g*g/8<=gap+1e-12 and gap<=g+1e-12): bad+=1
print("Cheeger (10) violations in 400 tests:",bad)
# (d) multiplicity example
for m in (2,10,1000):
    c=1.3; Dd=50; u=np.exp(-c/Dd); T=u*np.eye(m)+(1-u)*np.ones((m,m))/m; TD=np.linalg.matrix_power(T,Dd)
    a=np.zeros(m); a[:max(1,m//3)]=1; pa=a.mean(); Qd=(a/m)@TD@(1-a)
    print(f"m={m}: crossing ratio {Qd/(pa*(1-pa)):.6f} vs 1-e^-c {1-np.exp(-c):.6f}; excess (m-1)u^D={(m-1)*u**Dd:.4f}")
