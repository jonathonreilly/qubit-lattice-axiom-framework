"""FI56. Finite diagnostics for fixed thresholds and unoriented wall kernels."""
import math
from fractions import Fraction as F
from itertools import product
import numpy as np

assert F(2,44)/(1+F(1,44))**2 == F(88,2025)
assert math.log(44) > 3.775
for k in [1,2,5,500]:
    s = 44**(-1/k)
    assert abs((1+s*s)/(1+s)**2+2*s/(1+s)**2-1)<1.e-14
    if k==2:
        assert 2*s/(1+s)**2>.22
    print("shape k, limiting ordered threshold",k,format(2*s/(1+s)**2,'.10g'))
assert 2*math.exp(.04)/.97 < 2.15
assert .999**2*.8**2/2.15 > .29
assert F(115,100)*F(996,1000)**998 < F(1,44)
assert 2*(.29**2-.21**2)**2/(.29**2+.21**2) > .01

rng=np.random.default_rng(65512)
T=rng.random((7,10))+.1
J=np.eye(10)[np.arange(10)^1]
U=T@J@T.T
eig,vec=np.linalg.eigh(U)
phi=vec[:,-1]
if phi[0]<0: phi=-phi
T/=np.sqrt(eig[-1])
U/=eig[-1]
f,g=T,T@J
h=np.sqrt((phi@f)*(phi@g))
scale=h/(phi@f)
f=f*scale[None,:]
g=g/scale[None,:]
assert np.max(abs(f@ g.T-U)) < 1.e-12
assert np.max(abs(phi@f-phi@g))<1.e-12
v,d=(f+g)/2,(f-g)/2
X=np.einsum('ij,kj->jik',v,v)-np.einsum('ij,kj->jik',d,d)
assert np.max(abs(X.sum(axis=0)-U))<1.e-12
S=v@v.T
assert np.max(abs(S@phi-phi))<1.e-12
t=np.trace(U@U)
P=np.einsum('iab,jba->ij',X,X)/t
assert np.min(P)>0 and abs(P.sum()-1)<1.e-12
assert np.max(P-2*(v.T@v)**2/t)<1.e-12
assert np.linalg.norm(np.sqrt(P),2)**2<=2/t+1.e-12
for bits in product([0,1],repeat=len(phi)):
    if not any(bits) or all(bits):
        continue
    q=phi*np.array(bits)
    p=q@q
    eps=1-(q@U@q)/p
    a,b=q@f/h,q@g/h
    mask=a+b>=1
    assert np.all(mask==mask[np.arange(10)^1])
    assert (h*h)@(a*b*mask)>=p*(1-2*eps)-1.e-12
    assert P[mask,:][:,mask].sum()>=max(1-2*eps,0)**2/t-1.e-12
print("balanced reversal, Gram, mean occupancy and 126 cuts passed")

# Multiplicity trap. Pick r^2=1/2 and d=L^2 to use N=2^d exactly.
for L in [4,10,30,100]:
    d=L**2
    # x=(1+2^(-d-L))^(2^d)-1 <= exp(2^-L)-1.
    upper=math.expm1(2.**(-L))
    # c^2=(2^-d)(1+2^-L)^2/(1+2^(-d-L))^2.
    assert (1+F(1,2**L))**2 >= (1+F(1,2**(d+L)))**2
    print("L, true excess upper, observed D lower",L,format(upper,'.6g'),
          format(1-math.exp(-.5),'.8g'))
