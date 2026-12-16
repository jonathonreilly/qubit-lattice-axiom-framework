from fractions import Fraction
from itertools import product
from math import exp,log
import numpy as np
# local positivity, fugacity occurrence, insertion domination
j=3.0; r=exp(-j); t=0.1
L0=np.array([[1,r],[r,1]])
D=np.diag([1,0.5])
L1=t**4*D@L0@D
assert np.linalg.eigvalsh(L0).min()>0 and np.linalg.eigvalsh(L1).min()>0
for eta in (0,0.2,1):
    L=L0+eta**4*L1
    assert np.linalg.eigvalsh(L).min()>0
    assert (eta**4*L1/L<=(eta*t)**4+1e-16).all()
    assert (L1/L0<=t**4+1e-16).all()
# Small ring analogue; actual full traces via diagonalization, no projection assumed.
# Connectedness gives count of disagreement sets, here E=N rather than 3N.
N=5
states=list(product((0,1),repeat=N))
for eta in (0,1):
    J=10.0;r=exp(-J); t=0.4
    L=np.array([[1,r],[r,1]])
    L=L+(eta*t)**4*np.diag([1,0.5])@L@np.diag([1,0.5])
    a=(1+(eta*t)**4)**N
    m=np.array([exp(-J*sum(x[i]!=x[(i+1)%N] for i in range(N))) for x in states])
    C=np.array([[np.prod([L[x[i],y[i]] for i in range(N)]) for y in states] for x in states])
    T=np.sqrt(m[:,None]*m[None,:])*C
    A=np.zeros_like(T);A[np.ix_([0,len(states)-1],[0,len(states)-1])]=T[np.ix_([0,len(states)-1],[0,len(states)-1])]
    S=m.sum()-2
    assert S <= 2*((1+exp(-J))**N-1)+1e-12
    delta=(4*S+S*S)**0.5
    assert np.linalg.norm(T-A,'fro')/a <= delta+1e-10
    eigen=np.linalg.eigvalsh(T)
    assert eigen[-3]/eigen[-1]<=delta+1e-10
    u=1000
    heat=np.sum((eigen/eigen[-1])**u)
    assert (abs(heat-2)<1e-3 if eta==0 else abs(heat-1)<1e-3)
# Rate test without constructing exponential-size matrices.
c=1.0;d=1.0;gamma=0.2615610648;K=6.0
assert 3*c+d>4*gamma and K>3*c+2*d
for beta in (10,20,100):
    assert exp((d+(3*c-K)/2)*beta)<0.01
    assert exp(-(3*c+d-4*gamma)*beta)<0.01
print("Strict local marked PSD crossings, nested deletion and normalized conditional-soft rarity: pass")
print("Actual finite heat (full ring analogue), disagreement count and HS spectral-tail control: pass")
print("Exponential-scale comparison and linear bare-coupling margins: pass")
