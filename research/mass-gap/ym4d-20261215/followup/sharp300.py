"""SH300. Frequency, time-zero and vertex controls. Keep switch300.py alongside."""
from cmath import exp
from math import acosh, ceil, pi, sqrt
from itertools import product
from switch300 import quat, mul


def h(k,j,z):
    if z == 0:
        return 1-j/k
    w = acosh(1+z*z/2)
    return (exp(-j*w)*(1-exp(-2*(k-j)*w))/(1-exp(-2*k*w))).real


def check_spectrum(k):
    r = ceil(sqrt(k))
    n = 8*k
    for ps in product([0,1,3,r,k,2*k,3*k,4*k],repeat=3):
        v = [2*pi*j/n for j in ps]
        z = sqrt(sum(abs(1-exp(1j*p))**2 for p in v))
        S = 1
        for p in v:
            S *= abs(sum(exp(1j*j*p) for j in range(r))/r)**2
        if z:
            assert (1-S)/z <= 2*r
            assert h(k,k-1,z)*(1-S) <= 16*r*r/k**3
        for j in [0, 1, k//2, k-1]:
            u = h(k,j,z)
            assert (z*u+abs(h(k,j+1,z)-u))*(j+1) < 6
    if k >= 64:
        assert 1/k > 16*r*r/k**3


def check_end():
    x,y = quat(0,.3),quat(1,-.8)
    h0 = [a-b for a,b in zip(x[1:],y[1:])]
    z = [a-b-c for a,b,c in zip(x,y,[0]+h0)]
    assert z[1:] == [0.,0.,0.] and 0 < abs(z[0]) <= 2-x[0]-y[0]
    q = (0,1,0,0)
    a = quat(1,.72)
    tangent = [u-v for u,v in zip(mul(q,a),mul(a,q))]
    assert abs(sum(u*v for u,v in zip(a,tangent))) < 1e-14
    assert sum(u*u for u in tangent)>1


if __name__ == "__main__":
    for k in [2,5,11,64,91]:
        check_spectrum(k)
    check_end()
    print("SH300 finite frequency, time-zero and vertex checks passed")
