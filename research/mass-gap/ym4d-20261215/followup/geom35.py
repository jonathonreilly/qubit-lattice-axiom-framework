"""Exact enumeration on a small latent two-time model for GI35 (3).
Self-test of the public positions and private coins, not Wilson dynamics.
"""
from fractions import Fraction as F
from itertools import product
from math import prod, log

sites = tuple(range(3))
theta, rho = F(1, 2), F(2, 3)
# Joint states of a three-state reversible chain with translation symmetry.
v = (F(1), F(-1, 2), F(-1, 2))
M = len(sites)
states = [(a, b, (rho*(a == b)+(1-rho)/M)/M) for a, b in product(sites, repeat=2)]
assert sum(p for _, _, p in states) == 1
assert sum(v) == 0


def g(i, a):
    return v[(i+a) % M]


def records(x):
    # Compute probabilities of each sign transcript with public list x held fixed.
    joint, marginal, xor = {}, {}, {}
    for y in product((-1, 1), repeat=2*len(x)):
        left, right = y[:len(x)], y[len(x):]
        p = sum(prob*prod((1+theta*g(i,a)*b)*(1+theta*g(i,d)*c)/4
                          for i, b, c in zip(x, left, right))
                for a, d, prob in states)
        joint[left, right] = p
        marginal[left] = marginal.get(left, 0) + p
        key = tuple(b*c for b, c in zip(left, right))
        xor[key] = xor.get(key, 0) + p
    assert sum(joint.values()) == sum(xor.values()) == 1
    fair_all = sum(p*p for p in joint.values())*4**len(x)
    fair_xor = sum(p*p for p in xor.values())*2**len(x)
    independent = sum(p*p/(marginal[b]*marginal[c]) for (b,c),p in joint.items())
    return fair_all, fair_xor, independent


def compare(m):
    estimates = list(map(records, product(sites, repeat=m)))
    A, K, Z = [sum(col)/len(estimates) for col in zip(*estimates)]
    # Independent enumeration using just two latent chains and spatial averages.
    r2 = sum(t*t for t in v)/M
    assert all(sum(g(i,a)*g(i,b)*p for a,b,p in states) == rho*r2 for i in sites)
    full, masked = 0, 0
    for (a,b,p), (c,d,q) in product(states, repeat=2):
        keep = 1 + theta**4*sum(g(i,a)*g(i,b)*g(i,c)*g(i,d) for i in sites)/M
        singles = sum(g(i,a)*g(i,c)+g(i,b)*g(i,d) for i in sites)/M
        full += p*q*(keep+theta**2*singles)**m
        masked += p*q*keep**m
    assert A == full and K == masked
    assert 1 <= K <= A
    assert 1 <= Z <= 1+2*rho**2  # endpoint trace prior to observation
    wrong = (1+theta**4*(rho*r2)**2)**m
    assert K > wrong  # resampling latent states at every site changes the answer
    print(f'm={m} fair={A} masked={K} independent-site surrogate={wrong} '
          f'log second moment vs product={log(Z):.7g}')


if __name__ == '__main__':
    compare(2)
    compare(3)
