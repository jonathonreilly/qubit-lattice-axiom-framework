"""Finite tensor controls for the two-wedge test. No Wilson or continuum input."""
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import eigvalsh


def tensor_power(a, n):
    p = np.array([[1.]])
    for _ in range(n):
        p = np.kron(p, a)
    return p


def check():
    # Same one-copy real covariance and cross matrix. The imaginary part differs.
    s, delta = Q(3,5), Q(2,5)
    a = Q(4,5)
    assert a*a == 1-s*s
    g = np.array([[1.,1j*float(s)],[-1j*float(s),1.]])
    d = float(delta)*np.eye(2)
    assert np.linalg.eigvalsh(np.block([[g,d],[d,g.conj()]])).min()>0
    for n in range(1,8):
        den = tensor_power(g, n).real
        num = tensor_power(d, n)
        rho = eigvalsh(num, den)[-1]
        exact = (delta/a)**n * (a if n%2 else 1)
        assert abs(rho-float(exact)) < 1.e-12
        false_product = eigvalsh(num, tensor_power(g.real,n))[-1]
        assert abs(false_product-float(delta**n)) < 1.e-12
        if n>1:
            assert false_product < rho
        assert np.linalg.matrix_rank(num) == 2**n
        print(f'n={n}: collective {rho:.9f}, real-only {false_product:.9f}')
    # A singular mistake would replace r-scaled geometric mean by simply
    # comparing d with the identity. Here the true bound rejects that test.
    proposed = Q(9,20)
    assert delta < proposed < delta/a

    # Relative Frobenius loss versus denominator and dyadic congruence.
    eps = Q(1,8)
    for n in (1,2,3,6):
        # A budget of 2**(n-1) cannot recover I when the Hilbert norm is 2**-n.
        assert 2**(n-1) * Q(1,2)**n < 1-eps
    for q in (1,2,4):
        assert min(abs(1-(2**q)*j) for j in range(-5,6)) == 1
    # No requirement q>=1 would let the divisible error reproduce the entire target.
    assert 1-(2**0)*1 == 0

if __name__ == '__main__':
    check()
