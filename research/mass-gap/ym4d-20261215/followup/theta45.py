"""Finite mechanisms of TH45. No field sampling or Wilson-limit inference."""
from fractions import Fraction as F
from itertools import product
from math import factorial, prod
import sympy as S


def paired(poly, variables, u, v):
    """Via Taylor coefficients at the two endpoints, including the empty term."""
    def coefficients(a, b):
        shifted = poly.subs(dict(zip(variables, (x + y for x, y in zip(variables, a)))))
        # A frozen degree-two exponential at the opposite endpoint.
        d = (shifted - poly.subs(dict(zip(variables, b)))) / 4
        return d
    p = coefficients(v, u)
    q = -coefficients(u, v)
    return 1 + p + p**2 / 2, 1 + q + q**2 / 2


def pair_sum(polys, variables, beta):
    a, b = [S.Poly(prod(f), *variables).as_dict() for f in zip(*polys)]
    return sum(a[k] * b[k] * prod(factorial(i) for i in k) / beta**sum(k)
               for k in a.keys() & b.keys())


def disjoint():
    z = S.symbols('z:4')
    beta = S.Integer(13)
    u, v = (1, 0, -1, 0), (0, 1, 0, 1)
    words = [paired(z[i] * z[i+1] + z[i], z, u, v) for i in (0, 2)]
    full = pair_sum(words, z, beta)
    factor = prod(pair_sum([w], z, beta) for w in words)
    assert full == factor
    shared = pair_sum([words[0]]*2, z, beta)
    assert shared != pair_sum([words[0]], z, beta)**2
    print('disjoint pairing', full, 'overlap defect', shared - pair_sum([words[0]], z, beta)**2)


def intersections():
    # Three blocks, each route uses one common edge and one of four disjoint runs.
    def route(a):
        return {(j, -1, 0) for j in range(len(a))} | {
            (j, c, i) for j, c in enumerate(a) for i in range(3 + j)}
    paths = [route(c) for c in product(range(4), repeat=3)]
    counts = [len(p & q) for p, q in product(paths, repeat=2)]
    mean = F(sum(counts), len(counts))
    # Independently combine the exact block distributions.
    polynomial = S.Symbol('t')
    law = S.Poly(prod((3*polynomial + polynomial**(4+j))/4 for j in range(3)), polynomial)
    for k in range(1, 11):
        moment = F(sum(c**k for c in counts), len(counts))
        assert moment == sum(coeff * n**k for (n,), coeff in law.terms())
        assert moment <= 8 * factorial(k) * mean * (mean + 6)**(k-1)
    reuse = F(sum(map(len, paths)), len(paths))
    assert reuse > mean
    print('intersection mean', mean, 'reused path', reuse)


def trace_controls():
    a, y = S.symbols('a y')
    def sign(z):
        return S.Matrix([[1+z, 1-z], [1-z, 1+z]]) / 2
    flip = S.Matrix([[0, 1], [1, 0]])
    g = S.kronecker_product(flip, S.eye(2))
    P = (S.eye(4) + g) / 2
    for t in (2, 6):
        power = S.kronecker_product(sign(a)**t, sign(y)**t)
        assert S.cancel((power*g).trace()/power.trace() - (1-a**t)/(1+a**t)) == 0
        assert S.expand((power*P).trace() - (1+y**t)) == 0
    # Extra low neutral state. Three-state flip fixes the state with F=0.
    t = 8
    e = S.Rational(1, 10**6)
    R = (1-e)*S.eye(3) + e*S.ones(3)/3
    Sx = S.diag(1, flip)
    Pi = (S.eye(3) + Sx)/2
    small = S.diag(1, 0, 0)
    A = R**(t//2)
    heat = (A*A).trace()
    no_jump = (small*A*A*Sx).trace()
    jump = A - S.diag(*A.diagonal())
    twist = (A*A*Sx).trace()
    assert no_jump <= 2*(small*A*A*Pi).trace()
    assert twist <= no_jump + 2*(jump*A*Sx).trace()
    assert twist > 2*(jump*A*Sx).trace() + heat/4
    assert (Pi*A*A).trace()-1 > S.Rational(9, 10)
    print('hidden neutral factor', S.factor((power*P).trace()), 'fixed-point twist limit',
          S.limit((S.diag(1, flip)*((1-a)*S.eye(3) + a*S.ones(3)/3)**2).trace() /
                  (((1-a)*S.eye(3) + a*S.ones(3)/3)**2).trace(), a, 0))


def powers():
    q, tail = S.symbols('q tail', nonnegative=True)
    def transverse(v, k):
        return (16*v)**k
    def incident(v, k):
        return 80*k*(v + tail)
    recurrence = S.expand(incident(incident(transverse(transverse(q, 2), 2), 4), 4))
    C = 2*320**2*16**6
    assert all(c >= 0 for c in S.Poly(C*(q**4+tail)-recurrence, q, tail).coeffs())
    assert recurrence.coeff(q, 4) > 320**2 * 16**4  # dropping the first copy's cost
    r, n, j, rho = S.symbols('r n j rho', positive=True)
    multiplicity = (n/(2**j*r))**2
    assert S.simplify(multiplicity * rho*4**j - rho*(n/r)**2) == 0
    print('two transverse and two incident steps', recurrence)


if __name__ == '__main__':
    disjoint()
    intersections()
    trace_controls()
    powers()
