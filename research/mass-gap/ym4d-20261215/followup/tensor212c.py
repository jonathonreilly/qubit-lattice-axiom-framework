"""TP212c. Sine compression and a correlated product. Python 3 + NumPy."""
import numpy as np
from itertools import product
from math import pi
for r,b in product((.01,.2,.9,.999), (1,2,5,20)):
    t=np.arange(1,b+1)
    theta=t*pi/(b+1)
    S=np.sqrt(2/(b+1))*np.sin(np.outer(t,theta))
    d=r*(1-r)/(1+r)
    Gram=r*r**abs(t[:,None]-t[None,:])-d*np.eye(b)
    a=(1-r)**2/(4*r)
    lower=d*np.cos(theta/2)**2/(a+np.sin(theta/2)**2)
    assert np.linalg.eigvalsh(Gram-(S*lower)@S.T)[0]>-1.e-10
    if b==1:
        assert lower[0]<Gram[0,0]
# Mixed temporal derivative test on noncommuting positive D,J in two dimensions.
D=np.diag([2.,3.])
J=np.array([[1.,.5],[.5,1.]])
for z in np.linspace(-1,1,400):
    H=np.eye(2)-D/4
    L=(D+z*J)/2+3*(D-J)+12*H
    assert np.linalg.eigvalsh(14*np.eye(2)-L)[0]>-1.e-12
# Genuine circle integral by trigonometric quadrature.
x=np.arange(16)*pi/8
h=np.sqrt(2)*np.cos(x)
u=-np.sqrt(2)*np.sin(x)
ones=np.ones_like(x)
for c in (.01,.3,.495):
    w=(1+c*np.outer(h,h)).ravel()/len(x)**2
    f=np.array([np.outer(i,j).ravel() for i,j in product((ones,h),repeat=2)])
    G=(f*w)@f.T
    K=np.zeros_like(G)
    for p in range(2):
        zero=0*h
        df=np.array([np.outer(*[ ((zero,u)[e] if a==p else (ones,h)[e])
                          for a,e in enumerate(pair)]).ravel()
                  for pair in product(range(2),repeat=2)])
        K+=(df*w)@df.T
    W=np.linalg.solve(G,K)
    assert abs(np.trace(W)-4/(1-c*c))<1.e-9 and np.trace(W)>4
    alpha=(1+2*c)/(1-2*c)
    assert np.all(np.cumsum(np.sort(np.linalg.eigvals(W).real)) <=
                  alpha*np.array([0,1,2,4])+1.e-9)
print("Sine compression, gradient coefficients and overlap price consistent.")
