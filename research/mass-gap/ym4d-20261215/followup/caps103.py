"""Small exact checks of CP103. No Wilson limit or rate is tested."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import log


def marginal(law, positions):
    out = defaultdict(F)
    for word, weight in law.items():
        out[tuple(word[i] for i in positions)] += weight
    return dict(out)


def addlog(poly, coeff, arg):
    """Represent rational linear combinations of logs by prime coefficients."""
    assert arg > 0
    for n, sign in ((arg.numerator, 1), (arg.denominator, -1)):
        d = 2
        while d*d <= n:
            while n % d == 0:
                poly[d] += sign*coeff
                n //= d
            d += 1
        if n > 1:
            poly[n] += sign*coeff


def combination(*terms):
    out = defaultdict(F)
    for scale, poly in terms:
        for d, coeff in poly.items():
            out[d] += scale*coeff
    return {d: coeff for d, coeff in out.items() if coeff}


def divergence(p, q):
    out = defaultdict(F)
    for x, weight in p.items():
        addlog(out, weight, weight/q[x])
    return combination((1, out))


def cmi(p, left, right, cut):
    abc = marginal(p, left+right+cut)
    ac, bc, c = (marginal(p, positions) for positions in (left+cut, right+cut, cut))
    a, b = len(left), len(right)
    prod = {x: ac[x[:a]+x[a+b:]]*bc[x[a:]]/c[x[a+b:]] for x in abc}
    assert sum(prod.values()) == 1
    return divergence(abc, prod)


def markovized(p, groups):
    # Each adjacent pair shares exactly the last / first coordinate.
    n = len(next(iter(p)))
    assert groups[0][0] == 0 and groups[-1][-1] == n-1
    out = {x: F(1) for x in p}
    for j, group in enumerate(groups):
        block = marginal(p, group)
        prev = marginal(p, group[:1]) if j else None
        for x in out:
            out[x] *= block[tuple(x[i] for i in group)]
            if j:
                out[x] /= prev[(x[group[0]],)]
    assert sum(out.values()) == 1
    for group in groups:
        assert marginal(p, group) == marginal(out, group)
    return out


def value(poly):
    return sum(float(c)*log(d) for d,c in sorted(poly.items()))


def markov_check():
    # Coordinates are X0, Z0, X1, Z1, X2. The test law is shift
    # invariant on this five-cycle. The reference has only adjacent terms.
    words = list(product(range(2), repeat=5))
    p0 = {x: 1+sum(x)+3*(sum(x)%2)+2*sum(x[i]*x[i-2] for i in range(5))
          for x in words}
    p = {x: F(w, sum(p0.values())) for x,w in p0.items()}
    ref = {x: F(1, 2)*F(3**sum(x[i] == x[i+1] for i in range(4)), 4**4)
           for x in words}
    assert sum(ref.values()) == 1
    raw = markovized(p, [(0,1,2), (2,3,4)])
    fine = markovized(p, [(0,1), (1,2), (2,3), (3,4)])
    gain0 = cmi(p, (0,1), (3,4), (2,))
    gain1 = cmi(p, (0,), (2,), (1,))
    assert gain1 == cmi(p, (2,), (4,), (3,))
    assert gain0 and gain1
    assert not combination((1, divergence(p, ref)), (-1, divergence(raw, ref)),
                           (-1, gain0))
    rem = combination((1, divergence(p, ref)), (-1, divergence(fine, ref)),
                      (-1, gain0))
    assert rem == combination((2, gain1))
    assert not cmi(fine, (0,1), (3,4), (2,))
    assert not cmi(fine, (0,), (2,), (1,))
    assert cmi(raw, (0,), (2,), (1,))
    return 'gain decomposition, raw %.9f, two finer cuts %.9f' % (value(gain0),value(rem))


def likelihood_check():
    # Symmetric sub-Markov kernel and two true endpoints, uniform single row.
    p = {(x,y): F(4 if x == y else 1, 10) for x,y in product(range(2), repeat=2)}
    kernel = {(x,y): F(5 if x == y else 2, 8) for x,y in p}
    q = {xy: v/2 for xy,v in kernel.items()}
    trace = sum(v*v for v in kernel.values())
    square = {xy: v*v/trace for xy,v in kernel.items()}
    info, de = cmi(p, (0,), (1,), ()), divergence(p, square)
    lr = defaultdict(F)
    addlog(lr, F(1), trace)
    assert de and divergence(p,q)
    assert not combination((1,info), (1,de), (-1,lr), (-2,divergence(p,q)))
    assert combination((1,info), (1,de), (-1,lr), (-1,divergence(p,q)))
    return 'endpoint identity, positive circle correction %.9f' % value(de)


def mask_check():
    # A noisy parity channel has no separate information in either share.
    p = {x: F(7 if sum(x)%2 == 0 else 1, 32)
         for x in product(range(2), repeat=3)}
    assert not cmi(p, (0,), (2,), ()) and not cmi(p, (0,), (1,), ())
    shared = cmi(p, (0,), (1,), (2,))
    assert shared and shared == cmi(p, (0,), (2,), (1,))
    for t in (F(1, 7), F(2, 5), F(4, 5)):
        # Reveal coordinate 1 independently. Read symbols use 2 for omission.
        joint = defaultdict(F)
        for x,p0 in p.items():
            for y,w in ((x[1], t), (2, 1-t)):
                joint[x[0],y,x[2]] += w*p0
        assert cmi(joint, (0,), (1,), (2,)) == combination((t,shared))
        assert not cmi(joint, (0,), (1,), ())
    return 'conditional parity information %.9f, separate information zero' % value(shared)


if __name__ == '__main__':
    for check in (markov_check, likelihood_check, mask_check):
        print(check())
