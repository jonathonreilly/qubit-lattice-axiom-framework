"""Small finite checks for LP130. Python 3, no simulation or Wilson data."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, exp, log, sqrt

def pairs(xs):
    return product(xs, repeat=2)

def check_chain(r):
    # Nonuniform reference detects missing endpoint densities.
    pi = [Q(1, 2), Q(1, 3), Q(1, 6)]
    space = range(len(pi))
    k = {(i, j): 1 - r + r * (i == j) / pi[i] for i, j in pairs(space)}
    t = {(i, j): sum(pi[z] * k[i,z] * k[z,j] for z in space)
         for i, j in pairs(space)}
    z = 1 + 2 * r**4
    f = {(i, j): pi[i] * pi[j] * t[i,j]**2 / z for i, j in pairs(space)}
    mu = [sum(f[i,j] for j in space) for i in space]
    assert sum(mu) == 1
    aff = sum(sqrt(f[i,j] * mu[i] * mu[j]) for i, j in pairs(space))
    assert z**(-1.5) <= aff <= z**(-0.5)

    words = list(product((0, 1), repeat=2))
    def channel(i, x):
        flips = sum(a != b for a, b in zip(words[i], x))
        return Q(15**(2 - flips), 16**2)

    # Actual pin laws for the two bridges. Each numerator uses a fresh arc.
    b = {((u, v), x): sum(pi[j] * k[u,j] * k[j,v] * channel(j,x)
                          for j in space) / t[u,v]
         for u, v in pairs(space) for x in words}
    ff = {(x, y): sum(f[h] * b[h,x] * b[h,y] for h in f)
          for x, y in pairs(words)}
    assert all(ff[x,y] == sum(f[i,j] * channel(i,x) * channel(j,y)
                               for i, j in pairs(space)) for x, y in ff)
    marg = {x: sum(ff[x,y] for y in words) for x in words}
    aa = sum(sqrt(ff[x,y] * marg[x] * marg[y]) for x, y in ff)
    assert aff < aa <= 1
    hs = {}
    same_draw_excess = Q(0)
    for x, y in ff:
        H = Q(0)
        for i in range(2):
            ys = [w for w in words if y[:i] == w[:i]]
            weights = {h: f[h] * sum(b[h,w] for w in ys) for h in f}
            q = {h: f[h] * sum(b[h,w] * w[i] for w in ys) / weights[h]
                 for h in f}
            w1 = {h: weights[h] * b[h,x] for h in f}
            a = sum(w1[h] * q[h] for h in f) / sum(w1.values())
            c = sum(weights[h] * q[h] for h in f) / sum(weights.values())
            assert a == sum(ff[x,w] * w[i] for w in ys) / sum(ff[x,w] for w in ys)
            assert c == sum(marg[w] * w[i] for w in ys) / sum(marg[w] for w in ys)
            H += (a - c)**2
            same_draw_excess += ff[x,y] * sum(w1[h] * (q[h] - a)**2 for h in f) / sum(w1.values())
        hs[x,y] = H
    assert same_draw_excess > 0 and max(hs.values()) > 0
    # Omitting all of X in the first forecast gives a false zero on this chain.
    assert sum(ff[w] * exp(-256 * hs[w] / 45) for w in ff) < aa**(2/3)
    assert aa**3 < sum(ff[w] * exp(-hs[w] / 2) for w in ff)
    return len(ff)

def binary(r):
    signs = (-1, 1)
    K = lambda u, x: 1 + r*u*x
    Z = 1 + r**4
    f = {(x, y): (1 + r*r*x*y)**2 / (4*Z) for x, y in pairs(signs)}
    a, b2 = 0, 0
    for u, v in pairs(signs):
        b = {x: K(u,x)*K(x,v)/(2*(1+r*r*u*v)) for x in signs}
        b2 += f[u,v] * sum(sqrt(val/2) for val in b.values())**2
        for x, y in pairs(signs):
            a += f[u,v] * sqrt(b[x]*b[y]*f[x,y])
    assert abs(b2 - (1-r*r*(1+r*r)/(2*Z))) < 1e-12
    assert abs((1-a)/(r*r)-0.5) < 4*r*r

def batch_pass(n, troot, a):
    # X ~ Bernoulli(a), Y ~ Bernoulli(1-a) independently.
    # sum(X-Y) is Binomial(2n,a) shifted by -n.
    u, v = a.numerator, a.denominator-a.numerator
    margin = n*troot // 2
    weight = v**(2*n)
    total = 0
    for j in range(n+margin+1):
        if j >= n-margin:
            total += weight
        weight = weight * (2*n-j)*u // ((j+1)*v)
    return Q(total, (u+v)**(2*n))

def trials():
    # Four bits and both scales. Evaluate the uncapped Poisson experiment
    # by exact binomial counts, including the conditional cost of passing.
    M, L = 4, 2
    assert 2**(L-1) < log(2*M) <= 2**L
    reject_rate, work = Q(0), Q(0)
    for a in (Q(1,2), Q(9,16), Q(3,4), Q(7,8)):
        for root in (Q(1), Q(1,2)):
            t, remaining, used = root**2, Q(1), 0
            for l in range(L+1):
                n = ceil(256 * 2**l / t)
                prob = batch_pass(n, root, a)
                used += 2*n
                work += t * remaining * prob * used
                remaining *= 1-prob
            if abs(2*a-1) <= root/4:
                assert remaining < 2*exp(-8*2**L)
            if abs(2*a-1) >= root:
                assert remaining > Q(1,2)
            reject_rate += t * remaining
    assert 0 < reject_rate < 2 and work > 0
    print(f"Poisson success {exp(-reject_rate):.8f} conditional draws {float(work):.3f}")

if __name__ == "__main__":
    assert sum(check_chain(Q(i, 8)) for i in (1, 3, 5, 7)) == 64
    for n in (8, 16, 32, 64):
        binary(Q(1,n))
    print("64 pinned histories, four binary controls, source reuse detected")
    trials()
