"""Finite rational checks for PR118. No simulation and no continuum assertion."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm, comb, factorial


def side_checks():
    for d in (3, 4):
        side = 4
        count = Counter()
        marks = set()
        for x in product(range(side), repeat=d):
            if any(t % 2 for t in x[2:]):
                continue
            marks.add((0, 1, x))
            def shift(i):
                return tuple((t + (k == i)) % side for k, t in enumerate(x))
            count[0, 1, shift(2)] += 1
            for i in (0, 1):
                count[i, 2, x] += 1
                count[i, 2, shift(1-i)] += 1
        assert not marks.intersection(count)
        assert len(marks) == side**d // 2**(d - 2)
        assert sum(count.values()) == 5 * len(marks)
        assert max(count.values()) == 2
    for s in (64, 80, 96):
        for x, y in ((s, s), (s, 2*s), (s//2, s), (s//2, 2*s), (2*s, s)):
            g, ell = gcd(x, y), lcm(x, y)
            assert g % 8 == 0
            assert g//2 * (2*ell) == x*y
            # Tangential shift removed in the diagonal cut.
            a, b = next((a, b) for a in range(-5, 6)
                        for b in range(-5, 6) if x*a - y*b == g)
            shift = x*a - g//2
            assert shift == y*b + g//2 and (2*shift) % 4 == 0
            assert (g//2) % 4 == 0
            assert (ell // (g//2)) * (g//2) == ell


def trig_checks():
    test = [Q(0), Q(1, 5), Q(3, 5), Q(1)]
    for v, w, n, k in product(test, test, (8, 12, 20), (0, 1, 2, 3)):
        def cosine(r):
            return (1, 0, -1, 0)[(k*r) % 4]
        mix = (v**n + w**n)/2 + sum(v**(n-r) * w**r * cosine(r)
                                             for r in range(1, n))
        den = v**2 + w**2 - 2*v*w*cosine(1)
        assert 2*den*mix == (v**2-w**2)*(v**n-w**n)
        assert mix >= 0
        if k != 0:
            geom = [v**(n-r-1)*w**(r-1) for r in range(1, n)]
            for phase in (0, 1):
                assert abs(sum(cosine(r + phase) * p
                          for r, p in enumerate(geom, 1))) <= 2*(geom[0]+geom[-1])


def contact_checks():
    # Haar moments of ReTr(g)/2 in SU(2); polynomial weight k=1+x/2.
    def mu(n):
        if n % 2:
            return Q(0)
        return Q(comb(n, n//2), 2**n*(n//2+1))
    def integral(n):
        return mu(n) + mu(n+1)/2
    # Normalized characters for dimensions one and two are 1 and x.
    # The contact multiplier is for f=x, coincident and distinct terms separated.
    h = [integral(j+1)/integral(j) for j in range(2)]
    h2 = [integral(j+2)/integral(j) for j in range(2)]
    correction = [q-r*r for q, r in zip(h2, h)]
    assert correction[0] > 0 > correction[1]
    for i, j, z in product(range(2), range(2), (1, -1)):
        lhs = (h[i]+z*h[j])**2 + correction[i] + correction[j]
        rhs = (integral(i+2)*integral(j) + 2*z*integral(i+1)*integral(j+1)
               + integral(i)*integral(j+2))/(integral(i)*integral(j))
        assert lhs == rhs
    # Finite coefficient identities used in the Bessel quotient ODE.
    def coeff(n, k):
        if k < n or (k-n) % 2:
            return Q(0)
        return Q(1, 2**k * factorial((k-n)//2) * factorial((k+n)//2))
    for n, k in product(range(1, 20), range(35)):
        assert coeff(n-1, k)-coeff(n+1, k) == 2*n*coeff(n, k+1)
        assert (k+1-n)*coeff(n, k+1) == coeff(n+1, k)
    return correction


def signed_checks():
    # A spectator normalization drops out only with both terms on the same base.
    for a, b in product((Q(1), Q(2, 3)), (Q(3, 4), Q(1, 5))):
        base = (1+a)*(1+b)
        extend_x, extend_y = (1+a*a)*(1+b)**2, (1+a)**2*(1+b*b)
        assert (base**2/extend_y)/(base**2/extend_x) == extend_x/extend_y
    assert (Q(1)+Q(1, 2))**2/(1+Q(1, 2)**2) > 1


if __name__ == '__main__':
    side_checks()
    trig_checks()
    signed_checks()
    print('PR118 periods, projection, same-base ratio and Bessel checks pass')
    print('two contact corrections', *contact_checks())
