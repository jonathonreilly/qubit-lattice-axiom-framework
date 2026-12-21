"""Finite control for DC128. Python 3, standard library. No field samples."""
from itertools import product
from math import sqrt, log, exp, isclose


def close(x, y):
    assert isclose(x, y, rel_tol=2e-10, abs_tol=1e-12), (x, y)


def trial(lam, flip):
    # Binary Markov kernel at half period, counting reference
    def k(i, j):
        return (1 + (1 if i == j else -1) * lam) / 2

    z = sum(k(i, j) ** 2 for i, j in product(range(2), repeat=2))
    t = {}
    for u in product(range(2), repeat=4):
        a, b, c, d = u
        t[u] = k(a, b) * k(b, c) * k(c, d) * k(d, a)
    z2 = sum(t.values())
    close(z2, 1 + lam ** 4)
    heat = log(z*z/z2)

    def ch(i, j):
        return 1 - flip if i == j else flip

    def observed(u, v):
        r = 1.
        for i, j in zip(u, v):
            r *= ch(i, j)
        return r

    f = {(i,j): sum(k(a,b)**2*ch(a,i)*ch(b,j)/z
                    for a,b in product(range(2), repeat=2))
         for i,j in product(range(2), repeat=2)}
    table = {u: sum(t[v]*observed(v,u)/z2 for v in t) for u in t}
    aff = {(i,j): sum(2*sqrt(f[i,b]*f[j,b]) for b in range(2))
           for i,j in f}
    q2 = sum(c*c/4 for c in aff.values())
    defect = sum((1-c)/4 for c in aff.values())
    assert defect-1e-14 <= 1-q2 <= 2*defect+1e-14
    triple = {(i,b,j): sum(table[i,b,j,d] for d in range(2))
              for i,b,j in product(range(2), repeat=3)}
    alpha = {(i,j): sum(triple[i,b,j] for b in range(2)) for i,j in f}
    budget = sum(p*log(4*p) for p in alpha.values())
    for (i,b,j),p in triple.items():
        for x in (i,j):
            budget += p*log(p/alpha[i,j]/(2*f[x,b]))
    assert -log(q2)-1e-11 <= budget <= heat+1e-11
    moment = sum(p/aff[i,j] for (i,j),p in alpha.items())
    twice = sum(p/aff[i,j]**2 for (i,j),p in alpha.items())
    assert twice <= exp(heat)+1e-10
    if not flip:
        close(budget, heat)
        close(moment, z/z2)
        close(twice, z*z/z2)
        close(alpha[0,1]+alpha[1,0], (1-lam**2)**2/(2*z2))


for eigenvalue in (.05, .25, .75, .97):
    for noise in (0, 1/16, .5):
        trial(eigenvalue, noise)
for s in (16, 256, 4096):
    lam = 1-s**-2
    price = -s**3*(1-lam**2)**2/(1+lam**4)*log((1-lam**2)/(1+lam**2))
    drop = s**3*log((1+lam**2)/(1+lam**4))
    assert .98 < drop/s < 1.02
    print(s, "middle price", price, "drop/side", drop/s)
assert price < .01
