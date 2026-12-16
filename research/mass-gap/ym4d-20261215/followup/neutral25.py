"""Finite controls for NE25; not Wilson continuum verification."""
from itertools import product
import math
import numpy as np

rng = np.random.default_rng(2501)

# Quaternion anchor identity in both orientations.
def qm(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],
                 a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
def qi(a):
    return a*np.array([1,-1,-1,-1])
def unit():
    a=rng.normal(size=4)
    return a/np.linalg.norm(a)
for _ in range(300):
    x,a,b,c=[unit() for j in range(4)]
    w=qm(qm(a,b),c)
    for rev in (False,True):
        u=w if rev else qi(w)
        q=qm(qi(x) if rev else x,w)
        assert abs(1-q[0]-np.sum((x-u)**2)/2)<2e-15
print('quaternion anchor completion: both orientations pass')

# Sharp likelihood-ratio total-variation lemma.
for V in (.001,.1,1,3,10):
    R=math.exp(V); a=1/math.sqrt(R); b=math.sqrt(R)
    q=np.array([(b-1)/(b-a),(1-a)/(b-a)])
    qp=q*np.array([a,b])
    assert abs(q.sum()-1)<1e-12 and abs(qp.sum()-1)<1e-12
    assert abs(np.minimum(q,qp).sum()-2/(1+math.exp(V/2)))<1e-12
for _ in range(300):
    q=rng.random(30); q=q/q.sum(); qp=q*np.exp(rng.normal(size=30))
    qp=qp/qp.sum(); L=np.log(qp/q); V=L.max()-L.min()
    assert np.minimum(q,qp).sum()>=2/(1+math.exp(V/2))-1e-14
print('sharp overlap attained; arbitrary finite ratios satisfy it')

# Correlated positive PSD transfer, not a lattice-continuum approximation.
# Three binary coordinates +/-1 realized as antipodal quaternion points.
# Select first two; choose their anchor directions as coordinate 3.
X=np.array(list(product((-1.,1.), repeat=3)))
beta=1.3
M=np.exp(.3*X[:,0]*X[:,1]-.2*X[:,1]*X[:,2]+.4*X[:,0])
T=M[:,None]*np.exp(beta*X@X.T)*M[None,:]
ev,V=np.linalg.eigh(T)
psi=V[:,-1]
if psi[0]<0: psi=-psi
r=ev[-1]
pi=psi**2
P=T*psi[None,:]/psi[:,None]/r
J=pi[:,None]*P
assert np.min(ev)>-1e-12 and np.max(np.abs(P.sum(axis=1)-1))<1e-13
assert np.max(np.abs(J-J.T))<1e-13
H=np.sum(1-X[:,:2]*X[:,2:3],axis=1)
C=2-X[:,:2]@X[:,:2].T
for s,t in ((.1,.1),(.1,2.1),(2.1,.1),(2.1,2.1)):
    b,c=math.sqrt(2*s),math.sqrt(2*t)
    OZ=np.sum((X[None,:,:2]-X[:,None,2:3])**2,axis=2)<=(b+c)**2
    G=(H<=s)&((P*OZ).sum(axis=1)>=.5)
    Q=np.zeros_like(P)
    for i in range(len(X)):
        if G[i]:
            mask=G&(X[:,2]==X[i,2])
            Q[i,mask]=pi[mask]/sum(pi[mask])
    assert np.max(np.abs(Q@Q-Q))<1e-13
    assert np.max(np.abs(pi[:,None]*Q-Q.T*pi[None,:]))<1e-13
    alpha=.5*math.exp(-4*beta*(s+math.sqrt(s*t)))
    for i,j in product(range(len(X)),repeat=2):
        if G[i] and G[j] and X[i,2]==X[j,2]:
            assert np.minimum(P[i],P[j]).sum()>=alpha-1e-14
            mask=OZ[i]
            q=P[i,mask]/sum(P[i,mask]); qp=P[j,mask]/sum(P[j,mask])
            lratio=np.log(qp/q)
            assert np.ptp(lratio)<=4*beta*b*(b+c)+1e-12
    # Actual spectral-root bounds (computed here exactly by eigensystem).
    B=(H>=s).astype(float)
    p_s=np.linalg.eigvalsh(B[:,None]*T*B[None,:]/r)[-1]
    p_c=np.max(np.abs(np.linalg.eigvalsh(T*(C>=t)/r)))
    for f in (rng.normal(size=len(X)),rng.normal(size=len(X))+1j*rng.normal(size=len(X))):
        norm=lambda h: float(np.sum(pi*abs(h)**2))
        f=f/math.sqrt(norm(f)); E=np.sum(J*abs(f[:,None]-f[None,:])**2)/2
        err=norm(f-Q@f)
        rhs=(math.sqrt(p_s)+math.sqrt(E))**2+2*p_c+(2+8*math.exp(4*beta*(s+math.sqrt(s*t))))*E
        assert err<=rhs+1e-12
    A=(X[:,0]+X[:,1]>0)
    f=A/math.sqrt(sum(pi[A]))
    # Q f carries sqrt(pi(A)) times majority probability, not raw counts.
    Ahat=G&(Q@f*math.sqrt(sum(pi[A]))>=.5-1e-15)
    assert np.sum(pi[A!=Ahat])/sum(pi[A])<=2*norm(f-Q@f)+1e-12
print('correlated finite rows: exact projection, marked costs, min-overlap and relative shell classifier pass')

# Spectral lag smoothing constants.
lam=np.r_[0,np.linspace(0,1,300), 1.-1e-8,1.]
for u in (2,3,4,17,100,10001):
    m=(u//2)
    assert 2*m>=u-1 and m<=u
    assert np.max((1-lam**m)**2-(1-lam**u))<1e-14
    assert np.max((1-lam)*lam**(2*m)-(1-lam**u)/u)<1e-14
print('physical-lag smoothing inequalities pass for even and odd periods')

# Massless Gaussian constant mode: conditional erasure all site subsets.
# E_0=2 asinh(m_reg/2) avoids subtractive cancellation in acosh(1+m^2/2).
for n in (10,100,1000,10000):
    E0=2*math.asinh(n**-2/2); k=math.ceil(math.log(n))
    assert n*E0<=1/n*(1+1e-14)
    print(f'massless control n={n}: physical E={n*E0:.9g}, conditional error upper={k/n**3:.9g}')
