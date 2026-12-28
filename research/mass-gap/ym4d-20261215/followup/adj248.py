"""AD248 finite proof diagnostics. Standard library, exact arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import prod


def route(parent, child):
    x, t = parent
    for i in range(2):
        while (x, t)[i] != child[i]:
            a = (x, t)
            step = 1 if child[i] > a[i] else -1
            x, t = x+step*(i == 0), t+step*(i == 1)
            yield a, (x, t)


def interior(v):
    return all(0 < a < 4 for a in v)


def exterior_reads(zero_weights):
    """Mesh 4, strict core (0,4)^2. Last refinement uses x then t."""
    for x, t in product((-4, 0, 4), repeat=2):
        for a in product((x, x+4), (t, t+4)):
            for v in product(range(x, x+5), range(t, t+5)):
                if not zero_weights and any(abs(i-j) == 4 for i, j in zip(a, v)):
                    continue
                seen = False
                for w, z in route(a, v):
                    if interior(w) or interior(z):
                        seen = True
                    elif seen:
                        return True
                if seen and not interior(v):
                    return True
    return False


assert not exterior_reads(False)
assert exterior_reads(True)  # A parent with zero weight can cross the core.


def mul(A, B):
    w, x, y, z = A
    d, a, b, c = B
    return (w*d-x*a-y*b-z*c, w*a+x*d+y*c-z*b,
            w*b-x*c+y*d+z*a, w*c+x*b-y*a+z*d)


def inv(U):
    w, x, y, z = U
    return w, -x, -y, -z


def axis(U, J):
    return mul(mul(U, J), inv(U))


def rot(s, J):
    return (F(3, 5), *(F(4*s, 5)*x for x in J[1:]))


def transport(U):
    # Positive edges 0->1, 2->1, 2->3, 4->2, 1->3. Root 0 and 4 outside.
    v0 = (0, 1, 0, 0)
    v1 = axis(inv(U[0]), v0)
    v2 = axis(U[1], v1)
    v3 = axis(inv(U[2]), v2)
    return v0, v1, v2, v3


def turn(U, s, wrong=False):
    v0, v1, v2, v3 = transport(U)
    return (mul(rot(s, v0), U[0]),
            mul(rot(s, v1), U[1]) if wrong else mul(U[1], rot(s, v1)),
            mul(rot(s, v2), U[2]), mul(U[3], rot(s, v2)),
            mul(rot(s, v1), U[4]))


def seam(U):
    return tuple(tuple(-x for x in q) if i in (0, 1, 4) else q
                 for i, q in enumerate(U))


U = tuple(tuple(F(x, 5) for x in q) for q in
          ((3, 0, 4, 0), (0, 3, 0, 4), (4, 0, 0, 3), (3, 4, 0, 0), (0, 0, 3, 4)))
for s in (-1, 1):
    V = turn(U, s)
    assert transport(V) == transport(U)
    assert turn(V, -s) == U
    assert turn(seam(U), s) == seam(V)
    assert transport(turn(U, s, True)) != transport(U)


def test_bits(odds_roots):
    n = len(odds_roots)
    states = list(product((0, 1), repeat=n))
    w = {b: prod(a**v for a, v in zip(odds_roots, b)) for b in states}
    Z = sum(x*x for x in w.values())
    p = sum(F(w[b]**2, Z) for b in states if sum(b) % 2)
    q = [F(a*a, 1+a*a) for a in odds_roots]
    assert 1-2*p == prod(1-2*x for x in q)
    aff = []
    for i, a in enumerate(odds_roots):
        aff.append(sum(F(w[b]*w[b[:i]+(1-b[i],)+b[i+1:]], Z) for b in states))
        assert aff[-1] == F(2*a, 1+a*a)
    assert 4*p*(1-p) <= sum(aff)
    delta = min(min(v, 1-v) for v in q)
    assert 4*p*(1-p) >= 1-(1-2*delta)**(2*n)


for values in ((1,), (2, 3, 9), (21, 4, 5, 7)):
    test_bits(values)
print("AD248 exact route, noncommuting tree, seam and orbit identities passed")
