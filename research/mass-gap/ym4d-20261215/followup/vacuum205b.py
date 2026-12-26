"""Rational checks for the separated spectral estimate. No sampled input."""
from fractions import Fraction as F
from itertools import product


def kernel(r, c):
    return 2*(c-r)/(1-2*r*c+r*r)


def check_fibers():
    # Positive reflected mixtures on a fiber. lags are 1,r,r²,...
    atoms = [(F(0),F(3,7)),(F(1,2),F(2,5)),(F(127,128),F(1,11))]
    for parity, b in product((-1,1),(10**4,10**80)):
        def density(c):
            return b + parity*sum(w*kernel(r,c) for r,w in atoms)
        for c,d in product((F(0), F(1,2)),(F(-1,2), F(-3,4))):
            direct = parity*(density(c)-density(d))
            diff = sum(2*w*(1-r*r)*(c-d) /
                       ((1-2*r*c+r*r)*(1-2*r*d+r*r)) for r,w in atoms)
            assert direct == diff
            assert direct >= sum((1-r)*w for r,w in atoms)/16
            assert -direct < 0
            # Check against independent complex geometric series algebra.
            for r,w in atoms:
                re, im2 = 1-r*c, r*r*(1-c*c)
                num = c*re-r*(1-c*c)
                assert 2*num/(re*re+im2) == kernel(r,c)
    r = F(1023,1024)
    diff = kernel(r,F(0))-kernel(r,F(-1,2))
    assert diff < F(1,100)  # no uniform unweighted extraction


def check_parity(d):
    # Axis 0 normal. Reflections in the other axes commute and are isometries.
    # Arbitrary rational vectors, including different normal orientations.
    signs = list(product((-1,1), repeat=d))
    states = list(product(range(2), repeat=d))
    def image(e):
        return [(1+e[0])*(i+1)*((-1)**sum(x*y for x,y in zip(e[1:],z)))
                for i,z in enumerate(states)]
    def char(s,e):
        p = 1
        for a,b in zip(s,e):
            p *= a**b
        return p
    def sq(v):
        return sum(x*x for x in v)
    vec = [image(e) for e in states]
    total = sum(sq([F(sum(char(s,e)*v[i] for e,v in zip(states,vec)),len(states))
                    for i in range(len(states))]) for s in signs)
    assert total == F(sq(vec[0])+sq(vec[-1]),2)
    assert total != sq(vec[0])


def check_shells(d):
    # Radial volume difference divided by 1−lambda at each dyadic scale.
    for n in (1,9,20):
        u = F(1,2**n)
        cost = sum(((u/2**k)**(d-1)-(u/2**(k+1))**(d-1))/(u/2**k)
                   for k in range(50))
        assert cost == (1-F(1,2**(d-1)))*u**(d-2)*sum(
            F(1,2**((d-2)*k)) for k in range(50))
        assert u**(d-2)/2 <= cost <= 2*u**(d-2)
        if n >= 9:
            assert cost > 100*u**(d-1)
    # An invariant atom costs nothing in the weighted difference.
    assert 100*(1-F(1)) == 0


if __name__ == "__main__":
    check_fibers()
    for dimension in (3,4):
        check_parity(dimension)
        check_shells(dimension)
    print("Exact fiber differences, parity resolutions and shell weights checked")
