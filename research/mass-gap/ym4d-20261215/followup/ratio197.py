"""Unequal arcs in a two-state circle with a nonconstant Perron function."""
from itertools import product
from math import exp, log, sqrt

p = (.23, .77)
indices = range(2)
rho = .87

def k(t, x, y):
    return 1 + rho**t*((1/p[x] if x == y else 0)-1)

def Z(t):
    return 1+rho**t

def check(r, t, b):
    H = r+t+b
    W = log(Z(2*t)*Z(2*b)/Z(H)**2)
    P = Abar = rootC = moment = D1 = D2 = bridge = naive = 0.
    for x,y in product(indices, repeat=2):
        m = p[x]*p[y]*k(r+t,x,y)*k(b,x,y)/Z(H)
        D = R = 0.
        for u in indices:
            post = p[u]*k(r,x,u)*k(t,u,y)/k(r+t,x,y)
            old = p[u]*k(r,x,u)*k(H-r,u,x)/k(H,x,x)
            a = k(H,x,x)/k(H-r,u,x)
            c = k(t,u,y)/k(r+t,x,y)
            assert abs(post/old-a*c) < 1.e-13
            P += m*post
            Abar += m*post*a
            rootC += m*post*sqrt(c)
            moment += m*post*(a*c)**(1/3)
            D += post*log(post/old)
            R += p[u]*k(r,x,u)*k(t,u,y)**2
            naive += m*post*a*sqrt(p[x]/p[u])
        bridge += p[x]*p[y]*k(b,x,y)*sqrt(R)/Z(H)
        D1 += m*exp(D/3)
        D2 += m*D*(D+6)
    assert abs(P-1) < 1.e-13 and abs(Abar-1) < 1.e-13
    # In raw symmetric transfer coordinates A picks up psi(x)/psi(u).
    assert abs(naive-1) > 1.e-5
    assert rootC-1.e-13 <= bridge <= exp(W/2)+1.e-13
    f = [sqrt(k(2*t, u, u)) for u in indices]
    F = [sum(k(r,x,u)*p[u]*f[u] for u in indices) for x in indices]
    damp = sum(p[x]*(k(H,x,x)*k(2*b,x,x)*F[x]**2)**(1/3)
               for x in indices)/Z(H)
    norm = sum(p[x]*F[x]**2 for x in indices)
    mid = (Z(2*b)*norm/Z(H)**2)**(1/3)
    assert D1-1.e-13 <= moment <= damp+1.e-13
    assert damp <= mid+1.e-13 and mid < exp(W/3)-1.e-10
    assert 0 < D2 <= W*(W+6)+1.e-13
    if 2*b > H:
        assert W < log(Z(2*t)/Z(H))
    if b == t:
        assert abs(W-2*log(Z(2*t)/Z(H))) < 1.e-13

if __name__ == '__main__':
    for legs in ((2, 5, 9), (5, 7, 12), (4, 5, 5), (6, 12, 4), (3, 2, 27)):
        check(*legs)
    print('RR197 posterior exponential, two heat powers and Perron control passed')
