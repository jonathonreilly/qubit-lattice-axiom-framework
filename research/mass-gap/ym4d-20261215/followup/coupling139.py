"""LC139 finite rational controls only."""
from fractions import Fraction as Q
from itertools import product


def checks():
    # 3 < pi < 22/7. Increasing 1-cos on [0,pi], Taylor lower at 3/10.
    a = Q(3, 10)
    assert 2+15*(a*a/2-a**4/24) > 1+Q(22, 7)**2/8
    # Finite geometric sum at a rational point on the unit circle.
    x, y = Q(3, 5), Q(4, 5)
    for r in range(2, 16):
        a, b, re, im = Q(1), Q(0), Q(0), Q(0)
        terms = []
        for _ in range(r):
            re, im = re+a, im+b
            terms.append(a)
            a, b = a*x-b*y, b*x+a*y
        assert re*re + im*im == r + 2*sum((r-j)*terms[j] for j in range(1, r))
        assert 0 <= (re*re+im*im)/(r*r) <= 1
    for ell in range(3, 32):
        assert (1-Q(1, 24*ell))**(2*ell) >= Q(11, 12)
    # Two measures matching through degree two. Conditional density and
    # auxiliary channel each have degree one in the replaced coordinate.
    old = {-1: Q(1, 8), 0: Q(3, 4), 1: Q(1, 8)}
    new = {Q(-1, 2): Q(1, 2), Q(1, 2): Q(1, 2)}
    bad = {0: Q(1)}
    for degree in range(3):
        assert sum(w*z**degree for z, w in old.items()) == sum(
            w*z**degree for z, w in new.items())
    def joint(law, z, u):
        return law[z]*(1+z*Q(1, 2))*(1+u*z)/2
    def marginal(law, u):
        return sum(joint(law, z, u) for z in law)
    for u in (-1, 1):
        assert marginal(old, u) == marginal(new, u) != marginal(bad, u)
    coupling = {(a, b): sum(joint(old, a, u)*joint(new, b, u)/marginal(old, u)
                           for u in (-1, 1)) for a, b in product(old, new)}
    for a in old:
        assert sum(coupling[a, b] for b in new) == old[a]*(1+a*Q(1, 2))
    for b in new:
        assert sum(coupling[a, b] for a in old) == new[b]*(1+b*Q(1, 2))
    assert set(old).isdisjoint(new)


if __name__ == "__main__":
    checks()
    print("LC139 rational controls passed")
