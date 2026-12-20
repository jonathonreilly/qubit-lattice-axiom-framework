"""PR107 deterministic checks. No Wilson or vacuum simulation."""
from itertools import product
from math import exp, log, pi, sin, cos
import numpy as np

def op(x):
    return np.linalg.svd(x, compute_uv=False)[0]

def star(x):
    return x.conjugate().T

def unit(x):
    return x / np.sqrt(np.linalg.det(x).real)

def su(a,b,c,d):
    return np.array([[a+1j*b,c+1j*d],[-c+1j*d,a-1j*b]])

I = np.eye(2)
Q = [sign*su(*x) for x in np.eye(4) for sign in (-1,1)]
s = .5
for x,y in product(Q,repeat=2):
    B = y@star(x)
    R,F = unit(x+s*y),unit(s*x+y)
    D = (s*I+B)@np.linalg.inv(I+s*B)
    assert np.allclose(F,D@R)
    assert np.allclose((D-s*I)@np.linalg.inv(I-s*D),B)
print("64 shared-link changes of variables pass")

kron=np.kron
omega = np.array([0,1,-1,0])/np.sqrt(2)
J = np.outer(omega,omega)
J2=kron(J,J)
def double(T):
    return kron(T,T.conjugate())

def W(x,y):
    return kron(x,y)

out = sum(double(W(I,d)) for d in Q)/8
assert np.allclose(sum(W(r,r) for r in Q)/8,J)
assert abs(op(out@J2)-.5)<1e-12
for d,r,u in product(Q, repeat=3):
    U=kron(W(r,d@r),W(u,d@u).conjugate())
    assert abs(op(out@U@J2)-.5)<1e-12
print("independent input and simultaneous output projections pass")

raw=np.arange(1,65,dtype=float).reshape(8,8)**2
raw/=raw.sum()
der=np.sin(np.arange(64).reshape(8,8)+.2)
der-=np.sum(raw*der)
r0=raw.sum(axis=1)
d0=(raw*der).sum(axis=1)/r0
rep=raw[:,:,None]*raw[:,None,:]/r0[:,None,None]
score=der[:,:,None]+der[:,None,:]-d0[:,None,None]
assert abs(rep.sum()-1)<1e-12
assert abs((rep*score**2).sum()-2*(raw*der**2).sum()+(r0*d0**2).sum())<1e-12
T = [sum(p*W(r,d@r) for p,r in zip(row/rd,Q))
     for row,rd,d in zip(raw,r0,Q)]
A=sum(p*double(t) for p,t in zip(r0,T))
assert op(A)<1
assert np.allclose(sum(rep[i,j,l]*kron(W(r,d@r),W(u,d@u).conjugate())
                       for i,d in enumerate(Q) for j,r in enumerate(Q)
                       for l,u in enumerate(Q)),A)
L,H=T[0],T[-1]
frob=np.linalg.norm
direct=sum(r0[i]*r0[j]*frob(L@ti@tj@H)**2 for i,ti in enumerate(T)
           for j,tj in enumerate(T))
lift=np.vdot((star(L)@L).ravel(),A@A@(H@star(H)).ravel()).real
assert abs(lift-direct)<1e-13
assert direct <= op(A)**2*frob(L)*frob(H)+1e-13
print("replica score and middle matrix pass, squared norm %.9g"%lift)

for d in range(2,70):
    for i in range(1,201):
        th=pi*i/201
        assert 1-(sin(d*th)/(d*sin(th)))**2 >= sin(th)**2/3-1e-11
print("adjacent-weight leakage checks pass")

for t in (0.1,1e-4,1e-10):
    # Exceptional shape of mass t. Haar-centered sign scaled by t^(-1/2)
    # supported on this shape, whose conditional sign mean is 0.9.
    assert (.9*t/np.sqrt(t))**2 <= 2*.9*t
for j in (100,1000,10000):
    wait=20*log(j)
    tiny=j**-4
    # A slow hidden component of initial squared norm tiny overtakes energy one.
    slow=tiny*exp(-2*wait/j)
    fast=(1-tiny)*exp(-2*wait)
    assert slow/(slow+fast)>1-1e-10
    assert abs(exp(-1/j)**j-exp(-1))<1e-11
    assert exp(-1/(j*j))**j>1-2/j
print("tiny support and normalized wait controls pass")
