"""Finite checks of IL194. Python 3, NumPy."""
from itertools import product
from math import cos, sin, sqrt
import numpy as np

def mul(x,y):
    a,b=x[0],x[1:]
    c,d=y[0],y[1:]
    return np.r_[a*c-b@d, a*d+c*b+np.cross(b,d)]

def path(t):
    # One shared link in six faces with a fixed nonzero first derivative.
    x=np.array([cos(2.2),sin(2.2),0.,0.])
    q=mul(np.array([cos(t),sin(t),0.,0.]),x)
    return 6*(1-q[0])

for t in (1.,.1,.001):
    h=sqrt(t/128)
    assert (path(h)+path(-h))/2 <= path(0)-t*t/1024
    assert max(path(h),path(-h))>path(0) # one fixed sign need not work
    assert 1+2*sqrt(96/t) <= 21/sqrt(t)

# A cycle with dependent adjacent bits from independent vertex labels.
# An edge is marked iff both incident labels equal one.
n=9
p=.065
for q in range(1,n+1):
    cost=0
    for x in product((0,1),repeat=n):
        marked=[x[i]*x[i-1] for i in range(n)]
        if any(sum((marked+marked)[i:i+q])==q for i in range(n)):
            cost+=p**sum(x)*(1-p)**(n-sum(x))
    assert cost <= n*2**(2*(q-1))*(p*p)**(q/3)

for r in (.01,.55,.99999):
    T=np.array([[1+r,1-r],[1-r,1+r]])/2
    eps=.05
    B=T*(1-eps*np.eye(2))
    s=np.linalg.svd(B,compute_uv=False)
    assert abs(s[1]/s[0]-r)<=2*eps
    if r==.01:
        assert np.linalg.det(B)<0
    for k in (2,3,7):
        z=np.trace(np.linalg.matrix_power(B/s[0],k))
        assert abs(np.log(z/(1+r**k)))<=-k*np.log1p(-eps)
print("IL194 fourth-order descent, dependent marks and top division passed")
