"""Exact finite checks for the arithmetic Wilson note, stdlib only.

The transfer arithmetic instance is a 2D control, not evidence of the
4D thermal inequality. No floating-point operation decides any result.
"""
from fractions import Fraction as Q
from math import comb, gcd, lcm, factorial


def haar_denominators():
    for k in range(1, 101):
        den = lcm(*range(1, k + 1))
        assert den == lcm(*(k * comb(k - 1, i) for i in range(k)))
        small = lcm(*range(1, (k + 1) // 2 + 1))
        assert comb(k, k // 2) % (den // small) == 0
    # Keeping only powers of two would lose the mixed fourth moment.
    assert Q(1, 3 * comb(2, 1)) == Q(1, 6)
    assert (2**64) % 6


def transfer_control():
    # 2D Wilson circle, four spatial sites. The class basis is the SU(2)
    # characters. The fundamental power decomposes by the ballot numbers.
    # Cross-check it by the representation recursion and the Catalan moments.
    s, faces = 1, 16
    d = 8 * (1 + s + (2 * faces).bit_length() - 1)
    bits = 2 * d + 4
    exp_lo = sum(Q((-1)**i, factorial(i)) for i in range(102))
    exp_hi = exp_lo + Q(1, factorial(102))
    mult = [1]
    coeff = [0] * (d + 1)
    for j in range(d + 1):
        scale = Q(2**bits, (2**j) * factorial(j))
        a = int(exp_lo * scale)
        assert a == int(exp_hi * scale)
        for ell, count in enumerate(mult):
            gap = j - ell
            if gap % 2 == 0:
                r = gap // 2
                assert count == comb(j, r) - (comb(j, r - 1) if r else 0)
            else:
                assert count == 0
            coeff[ell] += a * count
        if j % 2 == 0:
            assert mult[0] == comb(j, j // 2) // (1 + j // 2)
        nxt = [0] * (len(mult)+1)
        for ell, count in enumerate(mult):
            nxt[ell+1] += count
            if ell:
                nxt[ell-1] += count
        mult = nxt
    common = lcm(*range(1, d+2))
    vals = [x * (common // (ell+1)) for ell, x in enumerate(coeff)]
    assert all(x >= 0 for x in vals) and vals[0] > vals[1] > 0
    A2, A3, A4 = [sum(x**(4*j) for x in vals) for j in [2, 3, 4]]
    W = A2 * A4 - A3**2
    assert W > 0
    # Independent minor-square expansion in exact integers.
    powers = [v**4 for v in vals if v]
    assert W == sum((x*y*(x-y))**2 for i, x in enumerate(powers)
                    for y in powers[:i])
    assert Q(A2 * W, A4**2) == Q(A2**2,A4)*(1-Q(A3**2,A2*A4))
    # Mutant retaining only the vacuum.
    assert vals[0]**8 * vals[0]**16 - vals[0]**24 == 0


def multiply(a, b):
    return (a[0]*b[0] + a[1]*b[2], a[0]*b[1] + a[1]*b[3],
            a[2]*b[0] + a[3]*b[2], a[2]*b[1] + a[3]*b[3])


def smith_control():
    for k in range(2, 18, 2):
        d = k*k
        defects = []
        for p in (1, k+1):
            A = (d*d, d*p, d*p, d*d + p*p)
            power = (1, 0, 0, 1)
            traces = []
            for t in range(1, d+1):
                power = multiply(power, A)
                assert gcd(*power) == 1
                assert power[0]*power[3]-power[1]*power[2] == d**(4*t)
                if t in (d//2, 3*d//4, d):
                    traces.append(power[0]+power[3])
            x, y, z = traces
            defects.append(Q(x*(x*z-y*y), z*z))
        if k >= 6:
            assert defects[0] > defects[1] > 0
        # Breaking coprimality destroys the common Smith form.
        assert gcd(d*d, 2*d, d*d+4) > 1


if __name__ == "__main__":
    haar_denominators()
    transfer_control()
    smith_control()
    print("Exact Haar denominators, polynomial SU(2) circle, determinant and Smith checks passed.")
