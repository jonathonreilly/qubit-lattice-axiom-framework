"""Exact finite algebra for SD101. Two Ising spins per row, no Wilson inference."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import prod

rows = tuple(product((-1, 1), repeat=2))
two = F(2)
B = 6
def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def add(a, b):
    return tuple(x+y for x, y in zip(a, b))

def transfer(x, y):
    return two**(prod(x)+prod(y)+2*dot(x, y))

def likelihood(a, t, z):
    # Precision t log 2, actual observation z log 2, relative to centered noise.
    return two**(dot(z, a)-t*(dot(a, a)//2))

def mean(p, fun):
    return sum(w*fun(x) for x, w in p.items())/sum(p.values())

def vector(p, fun):
    return tuple(mean(p, lambda x: fun(x)[i]) for i in range(2))

def condition(p, fun):
    groups = defaultdict(dict)
    for x, w in p.items():
        groups[fun(x)][x] = w
    return groups

def mse(p, fun):
    m = vector(p, fun)
    return mean(p, lambda x: dot(fun(x), fun(x)))-dot(m, m)

def rank_one(p):
    return all(p[x, y]*p[u, v] == p[x, v]*p[u, y]
               for x, y, u, v in product(rows, repeat=4))

# Sum raw periodic words before inserting either reading. Keep correlations
# across each spatial row and between the two marked seams.
raw = defaultdict(F)
for a, b, c, x, y, z in product(rows, repeat=B):
    seq = a, b, c, x, y, z
    raw[add(a, b), x, y] += prod(transfer(seq[i-1], seq[i]) for i in range(B))
arm = lambda key: key[1]
other = lambda key: key[2]
H = lambda key: add(key[1], key[2])
A = lambda key: key[0]

def observed(w, v):
    return {k: p*likelihood(A(k), w, (2, -1) if w else (0, 0))
            *likelihood(H(k), v, (1, 1)) for k, p in raw.items()}

def arms(p):
    return {(x, y): sum(w for (a, u, b), w in p.items() if (u, b)==(x, y))
            for x, y in product(rows, repeat=2)}

assert rank_one(arms(observed(2, 2)))
assert not rank_one(arms(observed(2, 1)))
assert not rank_one(arms(observed(1, 2)))
print("Two terminal pins factor the arms. Reducing either precision breaks the factorization.")

# Verify the conditional squared-error identity in -F' for genuinely
# correlated arms. This checks the algebra at fixed Z, not monotonicity
# after averaging over the Gaussian observation.
for v in (1, 2):
    p = observed(0, v)
    m = vector(p, arm)
    assert m == vector(p, other)
    groups = condition(p, arm)
    weights = {x: sum(q.values()) for x, q in groups.items()}
    conditional = {x:vector(q, other) for x, q in groups.items()}
    left = mse(p, H)/2-mean(weights, lambda x: mse(groups[x], other))
    cross = mean(p, lambda k: dot(arm(k), other(k)))-dot(m, m)
    bonus = mse(weights, conditional.get)
    assert left == cross + bonus and cross > 0 and bonus > 0
print("Both conditional covariance terms are needed at both precisions.")

# Differentiate the finite posterior rational function by collecting
# Laurent coefficients in a multiplicative shift of Z. Independently
# compute H prediction gain by a binary probe of each A component.
p = observed(1, 2)
t = F(1, 4)
for i in (0, 1):
    grad = []
    for j in (0, 1):
        num, den = defaultdict(F), defaultdict(F)
        for k, w in p.items():
            power = H(k)[j]
            num[power] += w*A(k)[i]
            den[power] += w
        def d(poly):
            return sum(n*c for n, c in poly.items())
        grad.append((d(num)*sum(den.values())-d(den)*sum(num.values())) /
                    sum(den.values())**2)
    branches = [{k: w*(1+sign*t*A(k)[i])/2 for k, w in p.items()} for sign in (-1, 1)]
    gain = mse(p, H)-sum(sum(q.values())*mse(q, H) for q in branches)/sum(p.values())
    assert gain*(1-(t*vector(p, A)[i])**2) == t*t*dot(grad, grad)
    assert all(grad)
print("Each finite response matches both columns of the posterior gradient.")

# Multiplicity matters. Every singleton plus the whole row gives
# overlap two and fails a bound with overlap one on nonzero derivatives.
squares = [x*x for x in grad]
total = sum(sum(squares[i] for i in block) for block in ((0,), (1,), (0, 1)))
assert total > sum(squares) and total == 2*sum(squares)
print("Dropping the overlap factor fails the gradient counting test.")
