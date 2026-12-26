"""Finite binary transfer, exact path and prefix sums in floating point."""
from itertools import product
from math import log, sqrt

H, r, g, h = 36, 4, 9, 4
bits = (0, 1)
paths = list(product(bits, repeat=r+1))
signs = list(product((-1, 1), repeat=3))
pairs = ((0, 1), (0, 2), (1, 2))
rho = .83

def K(t, x, y):
    return (.5 + (.5 if x == y else -.5)*rho**t)

def Z(t):
    return 1+rho**t

def law(x, u):
    a = {s: 0. for s in signs}
    for p in paths:
        if (p[0], p[r]) != (x, u):
            continue
        w = 1.
        for i in range(r):
            w *= K(1, p[i], p[i+1])
        marks = [.87*(p[i]-p[i-1]) for i in (1, 2, 4)]
        for s in signs:
            v = w
            for m, b in zip(marks, s):
                v *= (1+b*m)/2
            a[s] += v
    return a

def pred(a, s, i):
    p = [t for t in signs if t[:i] == s[:i]]
    return sum(t[i]*a[t] for t in p)/sum(a[t] for t in p)

A = {(x, u): law(x, u) for x, u in product(bits, repeat=2)}
base = {x: {s: sum(A[x, u][s]*K(H-r, u, x) for u in bits)/K(H, x, x)
            for s in signs} for x in bits}

def residual(x, s, i):
    return s[i]-pred(base[x], s, i)

M = {(x, u, i, k): sum(A[x, u][s]*residual(x, s, i)*residual(x, s, k)
                          for s in signs)/4
     for x, u in product(bits, repeat=2) for i, k in pairs}

def direct(gap):
    return sum(M[x, u, i, k]*K(gap, u, v)*M[z, v, i, k]*K(H-2*r-gap, z, x)
               for x, u, z, v in product(bits, repeat=4) for i, k in pairs)/Z(H)

def check(t):
    R = log(Z(h)/Z(H))
    post = {}
    expD = drift_error = omitted = 0.
    for x, y in product(bits, repeat=2):
        b = {s: sum(A[x, u][s]*K(t, u, y) for u in bits)/K(r+t, x, y)
             for s in signs}
        D = sum(b[s]*log(b[s]/base[x][s]) for s in signs)
        w = K(r+t, x, y)*K(H-r-t, y, x)/Z(H)
        expD += w*(D+D*D)
        d = {(s, i): pred(b, s, i)-pred(base[x], s, i)
             for s in signs for i in range(3)}
        assert sum(b[s]*v*v for (s, i), v in d.items()) <= 2*D+1.e-14
        B = 0.
        for i, k in pairs:
            value = sum(b[s]*residual(x, s, i)*residual(x, s, k) for s in signs)
            post[x, y, i, k] = value/4
            B += value*value
            drift = sum(b[s]*d[s, i]*d[s, k] for s in signs)
            cross = sum(b[s]*(s[i]-pred(b,s,i))*d[s, k] for s in signs)
            drift_error = max(drift_error, abs(value-drift))
            assert abs(value-drift-cross) < 1.e-13
        assert B <= 4*(D+D*D)+1.e-13
        for u in bits:
            lr = K(t,u,y)*K(H,x,x)/(K(H-r,u,x)*K(r+t,x,y))
            truth = K(r,x,u)*K(t,u,y)/K(r+t,x,y)
            old = K(r,x,u)*K(H-r,u,x)/K(H,x,x)
            assert abs(lr*old-truth) < 1.e-13
            omitted = max(omitted, abs(lr*old*K(H-r,u,x)-truth))
    assert drift_error > 1.e-5 and omitted > .1
    total = 0.
    for z, y in product(bits, repeat=2):
        for i, k in pairs:
            arm = sum(K(H//2-r-t,z,x)*K(r+t,x,y)*post[x,y,i,k] for x in bits)
            total += arm*arm/Z(H)
    assert abs(total-direct(2*t)) < 1.e-13
    assert 0 < total <= expD/4 <= R*R+2*R
    for l in (H-r, r+t):
        check_exp = sum(sqrt(K(h,x,x)*K(h,y,y))*K(H-l,y,x)
                        for x, y in product(bits, repeat=2))/Z(H)
        assert abs(check_exp-Z(h)/Z(H)) < 1.e-13

if __name__ == '__main__':
    check(g//2)
    check(g//2+1)
    assert 0 < direct(g)**2 <= direct(g-1)*direct(g+1)+1.e-20
    print('PA197 cut, posterior, prefix, reciprocal kernels and odd-gap tests passed')

    # Independent components at a fixed even separation, with differenced mark.
    horizon = 32
    def cor(a):
        return (rho**a+rho**(horizon-a))/(1+rho**horizon)
    t = 4
    val = 0.
    for x, z, u, y in product(bits, repeat=4):
        weight = K(3,x,z)*K(1,z,u)*K(t,u,y)*K(horizon-t-4,y,x)/Z(horizon)
        val += weight*(u-z-(cor(4)-cor(3))*(2*x-1)/2)*(2*y-1)
    assert abs(2*val-(cor(t)-cor(t+1)-(cor(4)-cor(3))*cor(4+t))) < 1.e-13
    assert val > 0
