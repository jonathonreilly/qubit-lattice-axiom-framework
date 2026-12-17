"""NT43 finite algebra and geometry diagnostics. Python 3 standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, cos, exp, factorial, pi, sin, sqrt


def geometry():
    witnesses = refinements = 0
    for m in range(4, 257):
        for i in range(1, m-1):
            for s in range(2, min(i, m-1-i)+1):
                r = 1 << ((s//2).bit_length()-1)
                c = ((i+r//2)//r)*r
                assert c % r == 0 and 0 <= c-r and c+r <= m-1
                assert c-r >= i-s and c+r <= i+s
                assert 2*(r-abs(i-c)) >= r and 4*r >= s
                witnesses += 1
        sides = {m}
        while sides != {1}:
            new = set()
            for h in sides:
                cuts = [0, h//2, h] if h >= 2 else [0, 1]
                for v, w in zip(cuts, cuts[1:]):
                    d = w-v
                    assert max(sides) <= 4*d
                    new.add(d)
                    # Shared uniform interpolation threshold, in an unwrapped cell.
                    weights = {(0, 0): F(h-w, h), (0, 1): F(d, h), (1, 1): F(v, h)}
                    assert sum(weights.values()) == 1
                    assert sum(x*p for (x, y), p in weights.items()) == F(v, h)
                    assert sum(y*p for (x, y), p in weights.items()) == F(w, h)
                    assert weights[0, 1]*h == d
                    refinements += 1
            sides = new
    print("dyadic support witnesses", witnesses, "interpolation edge cases", refinements)


def paired_derivatives():
    # Scalar toy Y=(x0*x1+x1*x2+x0*x2)/3 at all ones.
    # Compare repeated product Leibniz counts with paired occurrence matches.
    for k in [2, 4, 6]:
        words = Counter(tuple(k-w.count(i) for i in range(3)) for w in product(range(3), repeat=k))
        direct = Counter()
        for a in product(range(k+1), repeat=3):
            f = sum(count*comb(b[0], a[0])*comb(b[1], a[1])*comb(b[2], a[2])
                    for b, count in words.items())
            direct[sum(a)] += f*f*factorial(a[0])*factorial(a[1])*factorial(a[2])
        paired = Counter()
        for b, p in words.items():
            for c, q in words.items():
                accum = {0: p*q}
                for i, j in zip(b, c):
                    nxt = Counter()
                    for d, t in accum.items():
                        for r in range(min(i, j)+1):
                            nxt[d+r] += t*comb(i, r)*comb(j, r)*factorial(r)
                    accum = nxt
                paired.update(accum)
        assert direct == paired
        assert F(paired[1], 3**(2*k)) == F(4*k*k, 3)
        assert F(paired[1], 3**(2*k)) != F(4*k, 3)  # dropping cross assignments
        print("power", k, "order two paired price", F(paired[2], 3**(2*k)))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def mul(a, b):
    w, x, y, z = a
    t, i, j, k = b
    return (w*t-x*i-y*j-z*k, w*i+x*t+y*k-z*j, w*j-x*k+y*t+z*i, w*k+x*j-y*i+z*t)


def conj(a):
    return (a[0], -a[1], -a[2], -a[3])


def rot(x):
    r = sqrt(dot(x, x))
    return (cos(r), *(u*(sin(r)/r if r else 1) for u in x))


def scales(a, s):
    return tuple(s*x for x in a)


def distance2(a, b):
    return sum((x-y)**2 for x, y in zip(a, b))


def plaquettes():
    # Compare the action of moving two links with the transported two-sided formula.
    # Also test that losing the last link's conjugation breaks the equality.
    tests = misses = 0
    for j in range(1, 35):
        x, y, z, t = [rot((sin(j+q), cos(2*j+q), sin(q*j))) for q in (1, 2, 3, 4)]
        p = mul(mul(x, y), mul(conj(z), conj(t)))
        for scale in (1e-3, 0.05, 0.3):
            a = scales((sin(j), 0.1, cos(j)), scale)
            v = scales((0.2, sin(2*j), cos(j)), scale)
            b = mul(mul(t, (0, *v)), conj(t))[1:]
            mean = 0.0
            for s in (1, -1):
                xx = mul(rot(scales(a, s)), x)
                zz = mul(rot(scales(v, s)), z)
                after = mul(mul(xx, y), mul(conj(zz), conj(t)))[0]
                theory = mul(mul(rot(scales(a, s)), p), rot(scales(b, -s)))[0]
                defect = mul(mul(rot(scales(a, s)), p), rot(scales(v, -s)))[0]
                assert abs(after-theory) < 2e-14
                misses += abs(after-defect) > 1e-7
                tests += 1
                mean += after/2
            # 1-cos(chord) term and cross term, then 2ab <= a^2+b^2.
            assert abs(mean-p[0]) <= distance2(a, b)+dot(a, a)*(1-p[0]) + 2e-14
    assert misses
    print("oriented plaquette identities", tests, "missing transports caught", misses)


def fourier():
    for k in [8, 27, 64]:
        n = 2*k+1
        rows = [[cos(2*r*pi*(j+0.5)/(2*n)) for r in range(k+1)] for j in range(n)]
        cols = list(zip(*rows))
        for i, v in enumerate(cols):
            for j, w in enumerate(cols):
                expected = 1.0 if i == j == 0 else 0.5 if i == j else 0.0
                assert abs(dot(v, w)/n-expected) < 2e-14
        floor = min(dot(row, row)/(k+1) for row in rows)
        print("cosine degree", k, "minimum squared norm on quadrature grid", f"{floor:.6f}")
    # Exponents in units of e. The entropy and spectral errors have to decrease.
    for s, q in [(F(1, 4), F(1, 16)), (F(1, 2), F(1, 5))]:
        p = F(1, 32)
        gradient = max(-F(1, 2), -1+s/2)
        losses = [2*q-s, 2*q+s+2*gradient, q-p+gradient, -2*p+p]
        assert max(losses) < 0 and q-p > 0
        print("rank exponent", q-p, "tent, bulk, rotation, projection", *(str(u) for u in losses))
    for beta in [16, 256, 4096]:
        # Partial heats at time n for the comparison circle, independent of n.
        values = [sum(exp(-k*k*s) for k in range(1025)) for s in [1, 1/beta]]
        print("circle partial heats", beta, *(f"{x:.6f}" for x in values))


if __name__ == "__main__":
    geometry()
    paired_derivatives()
    plaquettes()
    fourier()
