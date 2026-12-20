"""Exact small controls for AP118 (5)-(7), including the cyclic closing gap."""
from fractions import Fraction as F
from itertools import product
from math import prod

def mul(A, B):
    return [[sum(x*y for x, y in zip(a, b)) for b in zip(*B)] for a in A]

def tr(A):
    return sum(a[i] for i, a in enumerate(A))

# Three slabs. A periodic spatial Markov measure with one rare label.
p, r, N = F(1, 65), F(1, 2**18), 3
mu, f = (1-p, p), (-F(1, 8), F(8))
assert sum(w*x for w,x in zip(mu, f)) == 0
assert sum(w*x*x for w,x in zip(mu, f)) == 1
Pi = [list(mu)]*2
Q = [[r*(int(i == j)-mu[j]) for j in range(2)] for i in range(2)]
K = [[a+b for a,b in zip(u,v)] for u,v in zip(Pi,Q)]
labels = list(product(range(2), repeat=N))
Z = sum(prod(K[x[i]][x[i-1]] for i in range(N)) for x in labels)
assert Z == 1+r**N
def entry(u, v):
    def score(i,j):
        return f[j]**(u[i]+v[i])
    direct = sum(prod(K[x[i]][x[i-1]]*score(i, x[i]) for i in range(N))
                 for x in labels)/Z
    terms = []
    for gaps in product((Pi,Q), repeat=N):
        P = [[1,0],[0,1]]
        for i,g in enumerate(gaps):
            P = mul(P, [[score(i,j)*z for z in g[j]] for j in range(2)])
        terms.append(tr(P))
    assert sum(terms) == direct*Z
    assert terms[0] == int(u == v)
    return direct
G = [[entry(u,v) for v in labels] for u in labels]
assert max(sum(abs(z-int(i == j)) for j,z in enumerate(a))
           for i,a in enumerate(G)) < F(1,100)
assert G[-1][-1] > 1  # independence at finite separation is false

# Independent temporal bits. Compute returns directly from the transition.
a, D = F(1,7), 2
T = [[a*int(i==j)+(1-a)*mu[j] for j in range(2)] for i in range(2)]
ret = sum(mu[i]*T[i][j]*f[i]*f[j] for i,j in product(range(2), repeat=2))
subtotal = sum(prod(ret if k else 1 for k in word)
               for word in product(range(D+1), repeat=N))
assert subtotal == (1+D*a)**N < tr(T)**(N*D)
assert subtotal > (1+a)**N  # dropping within-slab locations loses mass
assert (F(21,2)-F(80,21))/11 == F(281,462)
print("AP118 cyclic expansion, raw Gram, single-occupation trace and adverse controls passed")
