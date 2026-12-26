"""LK212c. Finite diagnostics only. Python 3 + NumPy."""
import numpy as np
from math import cos, pi, sqrt

for n in (2,3,7,19):
    v=sqrt(2/(n+1))*np.sin(np.arange(1,n+1)*pi/(n+1))
    c=cos(pi/(n+1))
    a=cos(pi/(2*(n+1)))
    D=np.eye(n+1,n)+np.eye(n+1,n,-1)
    e=D@v/(2*a)
    assert np.allclose(D.T@e,2*a*v) and np.isclose(e@e,1)
    assert np.isclose(e[:-1]@v,a) and np.isclose(e[1:]@v,a)
    adj=D.T@D-2*np.eye(n)
    assert np.allclose(adj@v/c,2*v)
    assert np.isclose(np.linalg.norm(np.kron(D,D.T),2)/a**2,4)
    # Omitting the overlap correction gives a false positive on the massless control.
    assert np.linalg.eigvalsh(2*np.eye(n)-adj)[0]>0
    assert abs(np.linalg.eigvalsh(2*np.eye(n)-adj/c)[0])<1e-12

z=np.linspace(-1,1,20001)
for k in (0,.001,.1,1,6,10,100,10000):
    q=8*k/(3*k+30+sqrt((3*k+30)**2+16*k*k))
    for a in (1,2):
        dz=k*(-a+q*z)/5
        ss=-(1-z*z)*(dz**2+k*q/5)+(5*z-k*(1-z*z))*dz+a*k*z
        assert ss.min()>=k*q-1e-7
        assert np.isclose(ss.max() if k==0 else ss[0],k*q)
    t=.5/(3+2*k+sqrt((3+2*k)**2+2))
    assert np.isclose((3+2*k)*t+2*t*t,.25)
    u=z[1:]
    ss=-2*(1-u*u)/(1+u)**2-(5*u-k*(1-u*u))/(1+u)+k*u
    assert np.allclose(ss,k-3+1/(1+u)) and ss.min()>=k-2.5-1e-8
    ss+=3+t*(2+3*u)-(k*t+t*t)*(1-u*u)
    assert ss.min()>=k+.5+5*t-1e-8
    if k<=.1:
        s1=-k/5+2*k*k*z/75+2*k**3*(1-z*z)/875
        s2=2*k*k/75-4*k**3*z/875
        err=-(1-z*z)*(s2+s1*s1+k*s1)+5*z*s1+k*z-2*k*k/15
        assert abs(err).max()<=.01*k**4+1.e-15
# Angular Rayleigh upper using h=(one transverse coordinate).
t=(np.arange(5000)+.5)*pi/5000
for k in (.01,1,5,20,100):
    p=np.sin(t)**2*np.exp(k*(np.cos(t)-1))
    v=(p@np.sin(t)**2)/(3*p.sum())
    q=8*k/(3*k+30+sqrt((3*k+30)**2+16*k*k))
    assert 1/v-1>=max(3+k*q,k+.5)-1e-10
# Center twists and highest-frequency curl.
from itertools import product, combinations
for x in product(range(2),repeat=4):
    for mu,nu in combinations(range(4),2):
        t=lambda x,m:(-1)**sum(x[:m])
        y=np.array(x)+np.eye(4,dtype=int)
        assert t(x,mu)*t(y[mu],nu)*t(y[nu],mu)*t(x,nu)==-1
d=2*np.ones(4)
L=np.dot(d,d)*np.eye(4)-np.outer(d,d)
assert np.allclose(np.linalg.eigvalsh(6*np.eye(4)-L),[-10,-10,-10,6])
print("Products, two supersolutions, Rayleigh upper and false mass consistent.")
