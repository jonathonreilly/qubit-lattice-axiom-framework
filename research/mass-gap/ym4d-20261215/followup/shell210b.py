"""HS210b. Python 3 and NumPy. Deterministic finite Hilbert-space tests."""
import numpy as np
from math import cosh, exp, log, sqrt

def S(H):
    w = np.linalg.eigvalsh(H)
    assert w.min() > -1e-12
    w = w[w>1e-14]
    return -w @ np.log(w)

def split(H,X):
    a,V = np.linalg.eigh(H)
    assert a.min()>0
    Y = abs(V.conj().T @ X @ V)**2
    lo = np.minimum(a[:,None],a)
    hi = np.maximum(a[:,None],a)
    U = (lo*Y).sum()
    z = np.log(hi/lo)
    B = np.divide(z,-np.expm1(-z),out=np.ones_like(z),where=z>0)
    W = (lo*Y*B).sum()
    assert U<=W+1e-11 and W <= U*(1+log(2/U))+1e-11
    # Reconstruct the threshold integral independently on its constant pieces.
    ans = 0.
    for j,step in enumerate(np.diff(np.r_[0,a])):
        P = V[:,j:] @ V[:,j:].conj().T
        ans += step * np.linalg.norm(P@X@P)**2
    assert abs(ans-U)<1e-11
    return U,W

def descend(H,d):
    if d==0:
        return S(H),0.
    red = np.trace(H.reshape(2,-1,2,len(H)//2),axis1=1,axis2=3)
    _,V = np.linalg.eigh(red)
    J = np.kron(V@np.array([[1.,1.],[1.,-1.]])/sqrt(2),np.eye(len(H)//2))
    K = J.conj().T @ H @ J
    signs = np.repeat([1.,-1.],len(H)//2)
    assert abs(np.diag(K)@signs)<1e-12
    U,B = split(K,np.diag(signs))
    n=len(H)//2
    children = [2*K[:n,:n],2*K[n:,n:]]
    loss=S(H)-sum(map(S,children))/2
    assert (2*log(2)-1)*B<=loss+1e-11 and loss<=B+1e-11
    tail,j = np.mean([descend(A,d-1) for A in children],axis=0)
    return tail, U+j

z = np.arange(16)
A=np.eye(16)+np.sin(1+z[:,None]*(z+3))+.2j*np.cos(z[:,None]+z)
H=A @ A.conj().T
H=H/np.trace(H)
tail,J=descend(H,3)
assert (2*log(2)-1)*J <= S(H)-tail <= J*(1+log(6/J))
assert tail>0 and abs(tail-descend(H,4)[0])>.01
print("entropy, terminal entropy, J",S(H),tail,J)
X=np.array([[0.,1.],[1.,0.]])
for p in (.5,.1,1e-4,1e-8):
    U,V=split(np.diag([p,1-p]),X)
    assert abs(U-2*p)<1e-14 and np.diag(X).sum()==0
    print("two-level p, U, loss/U",p,U,S(np.diag([p,1-p]))/U)
for j in range(201):
    for t in (.01,.1,.4,1.):
        assert sum(exp(2*t*(j-2*l)) for l in range(j+1))/(j+1)>=exp(t*j)/4
for beta in (1,4,100,1e5):
    for r in (1,2,8,100):
        L=64*(sqrt(beta*r)+r)
        for h in (1,2,8,64,1000):
            a=L*h**(1/3)/2
            t=min(1.,a/(12*beta))
            assert 6*beta*(cosh(t)-1)-a*t <= -16*r*h**(1/3)+1e-9
print("shell and conjugacy controls passed")
