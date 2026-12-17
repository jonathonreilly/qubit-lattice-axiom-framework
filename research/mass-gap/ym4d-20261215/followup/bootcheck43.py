"""Finite checks for BT43. Python standard library only, no Wilson sampling."""
from fractions import Fraction as F
from math import comb, factorial, isqrt

SCALE = 1 << 18


def roof(x):
    return 1 + isqrt(x*SCALE*SCALE-1) if x else 0


def piece(width, height):
    return roof(max(width, height)) if width and height else 0


def geometry():
    # Dynamic maximization over all allowed heights and jump columns.
    # Each state stores the greatest upward-rounded sum for one end.
    best = [0]
    levels = 0
    cases = 0
    too_small = False
    while len(best) <= 128:
        d = len(best)
        for b in range(2*d, 257):
            val = max(2*score + piece(b-2*d, h)
                      for h, score in enumerate(best))
            assert val*val <= 16**2*b*SCALE*SCALE
            # Ceiling error is below one unit per contributing piece.
            too_small |= max(0,val-4*levels-1)**2 > 2**2*b*SCALE*SCALE
            cases += 1
        if d == 128:
            break
        # Current dyadic interval [d,2d] splits into widths j,d-j.
        best = [max(score + piece(j, h) + piece(d-j, H)
                    for h, score in enumerate(best) for j in range(d))
                for H in range(2*d)]
        levels += 1
    assert too_small
    print('dyadic endpoint cases', cases, 'factor 2 fails', too_small)


def degree():
    # Scalar slice of one path repeated in the normalization polynomial.
    # At x=1 first derivatives cancel for p>=2, higher ones do not.
    coeff = {}
    omitted = 0
    for p in range(1, 25):
        k = p-1
        c = F(comb(2*k, k), 4**k)
        for j in range(k+1):
            i = 2*j+1
            coeff[i] = coeff.get(i, 0) + c*comb(k,j)*(-1)**j
        assert sum(map(abs, coeff.values())) < 2**p
        assert sum(coeff.values()) == 1
        for x in (F(1,10), F(3,5), F(9,10), F(1)):
            y = sum(a*x**i for i,a in coeff.items())
            assert 0 <= 1-y <= (1-x*x)**p
        beta = 512*p**3
        total = F(0)
        for j in range(1, 2*p):
            # Taylor coefficients of U(1+z) directly from the binomial.
            h = sum(a*comb(i, j) for i,a in coeff.items() if i >= j)
            total += h*h*factorial(j)/beta**j
            if j == 1 and p >= 2:
                assert total == 0
        assert 0 < total <= F(4**p*32*p*p, beta)
        omitted += p >= 2
    print('degrees checked through p=24, zero-gradient omissions', omitted)


def powers():
    cases = 0
    for k in range(51):
        g = F(1, 2*k+2)
        assert g/(1+2*g) == F(1, 2*k+4)
        for ell in range(1, 150):
            x = ell**(k+1)
            lo, hi = 1, ell+1
            while hi-lo > 1:
                z = (hi+lo)//2
                if z**(k+2) <= x:
                    lo = z
                else:
                    hi = z
            assert lo**(k+2) <= x < (2*lo)**(k+2)
            cases += 1
    # Lower Taylor sum for exp(3/4), giving strict upper bounds on logs.
    assert 1+F(3,4)+F(3,4)**2/2 > 2
    assert 5*F(3,4)/3 + F(3,2) < 3     # log(32)/3 + 3/2
    assert 3-F(8,2) < -F(3,4)          # block chord exponent
    assert 2*F(3,4) > 1                # factor n/w from telescoping
    assert 10-8 > 2*F(3,4)             # coefficient cost log(4)
    print('integer short-side choices', cases, 'strict margins verified')


if __name__ == '__main__':
    geometry()
    degree()
    powers()
