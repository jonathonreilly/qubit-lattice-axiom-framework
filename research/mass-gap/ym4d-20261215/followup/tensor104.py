"""OW104 finite algebra. Python 3, exact rational tests, no Wilson simulation."""
from fractions import Fraction as Q
from itertools import product
from math import prod

bits = (0, 1)

def reversible(p, r):
    pi = (1-p, p)
    return [[pi[i]*((1-r)*pi[j]+r*(i == j)) for j in bits] for i in bits]

def centered_squared(table):
    p, q = sum(table[1]), sum(row[1] for row in table)
    return (table[1][1]-p*q)**2 / (p*(1-p)*q*(1-q))

def checks():
    for r in (Q(4, 5), Q(99999, 100000)):
        p = Q(1, 10**18)
        table = reversible(p, r)
        phi = table[1][0]/p
        assert phi == (1-p)*(1-r)
        assert 1-2*phi <= r <= 1-phi**2/2
        assert centered_squared(table) == r*r
        assert centered_squared(reversible(p, 0)) == 0
        assert centered_squared(reversible(p, 1)) == 1
        # Joint mass p*r of a rare copied transition, rescaled by L2 norms.
        bad = p*r
        assert bad < Q(1, 10**17) and bad/p == r
    # Independent binary boxes with arbitrary, internally correlated endpoint weights.
    states = list(product(bits, repeat=3))
    def mass(x,y):
        return (1+17*(sum(x) == 1))*(1+19*(sum(y) == 2))*prod(
              (101 if a == b else 100) for a,b in zip(x,y))
    rows = {x: sum(mass(x,y) for y in states) for x in states}
    cols = {y: sum(mass(x,y) for x in states) for y in states}
    z = sum(rows.values())
    bound = Q(101,100)**6
    ratios = [Q(mass(x,y)*z,rows[x]*cols[y]) for x,y in product(states,repeat=2)]
    assert 1/bound <= min(ratios) < 1 < max(ratios) <= bound
    # Cell likelihoods for two external conditions, calculated by finite products.
    # Single-coordinate log oscillations <= log(101/100) <= 1/100.
    weights = [prod(101 if i == sign else 100 for i in x)
                for sign in bits for x in states]
    a, b = ([Q(v,201**3) for v in weights[offset:offset+8]] for offset in (0,8))
    assert sum(a) == sum(b) == 1
    chi = lambda p,q: sum((x-y)**2/y for x,y in zip(p,q))
    mix = [(u+v)/2 for u,v in zip(a,b)]
    assert 0 < chi(a,mix) <= chi(a,b)/2
    x = Q(45*3,600**2)
    assert chi(a,b) <= x  # stronger than exp(x)-1 for this example
    print("rare mass",p,"normalized bad insertion",bad/p)
    print("3-box density ratio bounds", min(ratios), max(ratios))
    print("cell chi-square",chi(a,b),"mixture",chi(a,mix))
    print("OW104 exact algebra passed")
if __name__ == '__main__':
    checks()
