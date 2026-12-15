"""Finite controls for cylinder11. No Wilson limit."""
import numpy as np
from math import exp

for n in (8,32,128,512):
    p=1/n**2
    mu=np.array([1-p,p])
    o=np.sqrt(mu)
    P=np.outer(o,o)
    v=np.array([-o[1],o[0]])
    h=v/o
    assert abs(mu@h)<1.e-12 and abs(mu@(h*h)-1)<1.e-12
    r=exp(-1/n)
    R=P+r*(np.eye(2)-P)
    assert np.allclose(R@v,r*v)
    assert abs(v@np.linalg.matrix_power(R,n)@v-exp(-1))<1.e-12
    # Exact complement of all-common history vs union bound.
    visits=1-(1-p)*(1-(1-r)*p)**(3*n)
    assert 0<visits<=4*p
    # Raw power normalization must use the same top.
    T=3.25*R
    for j in (3,5,9):
        assert abs(np.trace(np.linalg.matrix_power(T,j))/3.25**j-(1+r**j))<1.e-12
    # Crossing obstruction via a full probability observable.
    A=np.diag([-1.,1.])
    C=(o@A@v)**2*r**n
    assert abs(C-(o@A@np.linalg.matrix_power(R,n)@A@o-(o@A@o)**2))<1.e-12
    assert C<=r**n
print("Rare state, stationary covariance and raw normalization passed")
for K in (2,5,17):
    for n in range(4,100):
        m=1<<(K*n-1).bit_length()
        assert K*n<=m<2*K*n
        assert exp(-m/n)<=exp(-K)
print("Dyadic scale and crossing inequality passed")
