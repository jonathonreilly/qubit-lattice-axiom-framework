"""HS300. Python 3 standard library. Finite identities, no simulation."""
from fractions import Fraction as Q
from itertools import product
from math import sin, cos, log, exp, atanh, isclose


def extension(k, z, a):
    h = [Q(0)] * (k + 1)
    h[k - 1] = Q(1)
    for t in range(k - 1, 0, -1):
        h[t - 1] = (2 + z) * h[t] - h[t + 1]
    return [a * u / h[0] for u in h]


def energy(u, z):
    return sum((x-y)**2 for x, y in zip(u, u[1:])) + z*sum(x*x for x in u[1:-1])


def check_quadratic():
    failures = 0
    for k, z in product(range(1, 10), [Q(0), Q(1, 16), Q(1), Q(5), Q(12)]):
        x = [Q((3*t+7)**2 % 19, 11) for t in range(k+1)]
        y = [Q(2-5*t, 13) for t in range(k+1)]
        h = extension(k, z, x[0]-y[0])
        assert 0 < h[-2]/h[0] <= Q(1, k)
        u = [a+b for a, b in zip(y, h)]
        v = [a-b for a, b in zip(x, h)]
        assert (u[0], v[0], u[-1], v[-1]) == (x[0], y[0], y[-1], x[-1])
        cost = (energy(u,z)+energy(v,z)-energy(x,z)-energy(y,z))/2
        assert cost == h[-2]*(x[-1]-y[-1])
        if k > 1:
            u[1] += Q(1,5)
            v[1] -= Q(1,5)
            bad = (energy(u,z)+energy(v,z)-energy(x,z)-energy(y,z))/2
            failures += bad != cost
    assert failures >= 36


def mul(x,y):
    a,b,c,d = x
    e,f,g,h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def quat(i, theta):
    return (cos(theta),) + tuple(sin(theta) if j == i else 0 for j in range(3))


def switch(x,y,h):
    return (mul(h,y), mul((h[0],-h[1],-h[2],-h[3]),x))


def check_group():
    for a,b,c in product([.02, .4, 1.25, -1.76], repeat=3):
        x, y, h = quat(0,a), quat(1,b), quat(2,c)
        u,v = switch(x,y,h)
        xx,yy = switch(u,v,h)
        assert max(abs(i-j) for i,j in zip(x+y,xx+yy)) < 2e-15
    err = []
    for p in range(4,12):
        r = 2.**(-p)
        x = mul(mul(quat(0,r),quat(1,2*r)),quat(2,3*r))
        err.append(abs(2*(1-x[0])-14*r*r))
    assert all(6.5 < a/b < 9 for a,b in zip(err,err[1:]))


def check_tilt():
    for n in [2, 9, 10**6]:
        m = [Q(1,n), 1-Q(1,n)]
        var = m[0]*m[1]
        for r in (Q(1,5),Q(2,3), Q(999,1000)):
            P = [[(1-r)*m[j]+r*(i==j) for j in range(2)] for i in range(2)]
            den = eq = overlap = mean = cost = bad = 0
            for i,j,k,l in product(range(2),repeat=4):
                mass = m[i]*m[j]*P[i][k]*P[j][l]
                q = (P[i][l]*P[j][k])/(P[i][k]*P[j][l])
                A, B = i-j, k-l
                w = A*A/(2*var)
                den += mass*w
                eq += mass*w*q
                cost += mass*(A-B)**2/(4*var)
                overlap += mass*w*q/(1+q)
                mean -= float(mass*w)*log(float(q))
                bad -= float(mass)*log(float(q))
            assert den == eq == 1
            assert cost == 1-r and cost >= overlap
            assert float(overlap) >= .5*exp(-mean)-1e-14
            if n == 10**6 and r > Q(9,10):
                assert .5*exp(-bad) > 100*float(cost)
            if n == 2:
                assert isclose(bad, 2*float(r)*atanh(float(r)))


if __name__ == "__main__":
    check_quadratic()
    check_group()
    check_tilt()
    print("HS300 quadratic identity, group switch, tilt and adverse controls passed")
