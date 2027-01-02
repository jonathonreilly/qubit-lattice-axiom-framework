"""Exact integer determinant and Gaussian size-step sign for a periodic cube."""

import argparse
from collections import Counter
from decimal import Decimal
from functools import lru_cache
from itertools import combinations_with_replacement
from math import factorial, prod


def monic_quotient(a, b):
    """Divide integral polynomials known to divide exactly, in ascending powers."""
    a = list(a)
    quotient = [0] * (len(a) - len(b) + 1)
    for j in reversed(range(len(quotient))):
        value = a[j + len(b) - 1]
        quotient[j] = value
        for i, coeff in enumerate(b):
            a[j + i] -= value * coeff
    assert not any(a)
    return quotient


@lru_cache(maxsize=None)
def cyclotomic(n):
    poly = [-1] + [0] * (n-1) + [1]
    for div in range(1, n):
        if n % div == 0:
            poly = monic_quotient(poly, cyclotomic(div))
    return poly


def reduce_mod(a, modulus):
    degree = len(modulus) - 1
    a = list(a) + [0] * max(0, degree-len(a))
    while len(a) > degree:
        c = a.pop()
        if c:
            shift = len(a)-degree
            for i in range(degree):
                a[i+shift] -= c * modulus[i]
    return a


@lru_cache(maxsize=None)
def determinant(dim, n):
    """Multiply the eigenvalues in Z[zeta_n], grouping signed permutations."""
    if n < 1 or dim < 1:
        raise ValueError("side and dimension must be positive")
    modulus = cyclotomic(n)
    one = reduce_mod([1], modulus)

    def multiply(a, b):
        c = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    c[i+j] += x*y
        return reduce_mod(c, modulus)

    result = one
    for r in combinations_with_replacement(range(n//2 + 1), dim):
        if not any(r):
            continue
        copies = factorial(dim) // prod(factorial(v) for v in Counter(r).values())
        copies *= 2**sum(k != 0 and 2*k != n for k in r)
        poly = [2*dim] + [0]*(n-1)
        for k in r:
            poly[k] -= 1
            poly[-k % n] -= 1
        factor = reduce_mod(poly, modulus)
        while copies:
            if copies % 2:
                result = multiply(result, factor)
            copies //= 2
            if copies:
                factor = multiply(factor, factor)
    assert result[0] > 0 and not any(result[1:])
    return result[0]


def gaussian_sign(dim, n, q, block):
    """Return the sign of the actual fixed-box weak limit from the memo."""
    if dim not in (4, 5) or min(n, q, block) < 2:
        raise ValueError("use dimension 4 or 5, with sides and factors >= 2")
    copies = q**dim
    top = determinant(dim, block*n)**copies * determinant(dim, q*n)
    bottom = determinant(dim, n)**copies * determinant(dim, q*block*n)
    if dim == 4:
        left, right = block**(2*(copies-1))*bottom, top
    else:
        left, right = block**(5*(copies-1))*bottom**2, top**2
    return (left > right) - (left < right)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dim", type=int, choices=(4, 5))
    parser.add_argument("n", type=int)
    parser.add_argument("--step", nargs=2, type=int, metavar=("QFACTOR", "LFACTOR"))
    args = parser.parse_args()
    if args.step:
        print(gaussian_sign(args.dim, args.n, *args.step))
    else:
        print(Decimal(determinant(args.dim, args.n)))
