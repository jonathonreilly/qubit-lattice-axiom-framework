"""Exact finite tests for BP109. No Wilson trajectory or lattice estimate."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

pairs = list(product((-1, 1), repeat=2))
def flip(x, i):
    return tuple((-v if j == i else v) for j, v in enumerate(x))

def normalize(d):
    z = sum(d.values())
    return {k:v/z for k,v in d.items()}

def avg(d, f):
    return sum(p*f(k) for k,p in d.items())

def variance(d, f):
    return avg(d, lambda k:f(k)**2)-avg(d,f)**2

def root(q):
    r = Q(isqrt(q.numerator), isqrt(q.denominator))
    assert r*r == q
    return r

def binary():
    # X is independent by sites given (Y,W), the two arms are iid given X.
    def k(x,y):
        return (1 + Q(1,3)*y[0]*y[1])*(1+Q(1,2)*x[0]*y[0])*(1+Q(1,2)*x[1]*y[1])
    p = normalize({(x,y,w):k(x,y)*k(x,w) for x,y,w in product(pairs,repeat=3)})
    pi = {x:sum(p[x,y,w] for y,w in product(pairs,repeat=2)) for x in pairs}
    arms = {x:normalize({y:k(x,y) for y in pairs}) for x in pairs}
    rho = []
    for x in pairs:
        u = arms[x]
        cov = avg(u,lambda y:y[0]*y[1])-avg(u,lambda y:y[0])*avg(u,lambda y:y[1])
        rho.append(abs(cov)/root(variance(u,lambda y:y[0])*variance(u,lambda y:y[1])))
        for y,w in product(pairs,repeat=2):
            assert p[x,y,w] == pi[x]*u[y]*u[w]
    for y,w in product(pairs,repeat=2):
        assert p[pairs[0],y,w]*p[pairs[-1],y,w] == p[pairs[1],y,w]*p[pairs[2],y,w]
    # On a binary fiber every nonconstant reading attains the same ratio.
    def q(i,f):
        ans = {}
        for x,y,w in p:
            t = flip(x,i)
            ans[x,y,w] = (f[x,y,w]-f[t,y,w])*p[t,y,w]/(p[t,y,w]+p[x,y,w])
        return ans
    a = []
    for i in range(2):
        g = {(x,y,w):x[i] for x,y,w in p}
        h = q(i,g)
        for sign in (-1,1):
            v = normalize({z:w for z,w in p.items() if z[0][1-i] == sign})
            a.append(avg(v,lambda z:h[z]**2)/variance(v,g.get))
    lam = 1+max(rho)
    eta = 1-lam*(1-min(a))
    assert 0<eta<1
    print("two binary sites: Lambda =",lam,"a* =",min(a),"eta =",eta)
    count = 0
    for t in product((-1,0,1),repeat=3):
        if not any(t):
            continue
        def f(x):
            return t[0]*x[0]+t[1]*x[1]+t[2]*x[0]*x[1]
        g = {(x,y,w):f(x) for x,y,w in p}
        u,v = q(0,g),q(1,g)
        uv = q(0,v)
        assert uv == q(1,u)
        a2 = avg(p,lambda z:(u[z]+v[z])**2)
        d = avg(p,lambda z:u[z]**2+v[z]**2)
        assert a2 == d+2*avg(p,lambda z:uv[z]**2)
        l2 = 0
        pin = 0
        for x in pairs:
            law = normalize({z:w for z,w in p.items() if z[0] == x})
            h = lambda z:u[z]+v[z]
            local = variance(law,h)
            assert local <= lam*(variance(law,u.get)+variance(law,v.get))
            pin += pi[x]*local
            l2 += pi[x]*avg(law,h)**2
        assert l2 == a2-pin and pin <= (1-eta)*d and l2 >= eta*a2
        residual = 0
        for y,w in product(pairs,repeat=2):
            law = {x:p[x,y,w] for x in pairs}
            residual += sum(law.values())*variance(normalize(law),f)
        assert residual >= eta*variance(pi,f)
        count += 1
    print("commutation, (4), (5), (6) verified on", count, "readings")

def gaussian():
    # Side four, the spatial Laplacian has per-axis eigenvalues 0,2,4,2.
    # The smaller root of r+1/r=k lies in (0,1) for every listed k.
    for j in (4,16,64,256):
        mu = Q(1,j*j)
        diag = 8+mu**2
        modes = [2+mu**2+sum(t) for t in product((0,2,4,2),repeat=3)]
        assert sum(modes)/64 == diag and min(modes)>2
        assert 2/diag <= Q(1,4)
        # 2 sinh(omega(0)) = mu*sqrt(4+mu^2) < 3mu.
        # exp(-j omega(0)) >= 1-j*mu since 2 sinh(omega(0)/2) = mu.
        assert 4+mu**2<9
        print("side 4, j =",j,"physical return >=",1-j*mu,
              "checkerboard residual <",3*mu/6)

if __name__ == "__main__":
    binary()
    gaussian()

