"""SP223 finite exact controls. Run with Python 3."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod


def sphere(moment):
    if any(k % 2 for k in moment):
        return Q(0)
    degree = sum(moment) // 2
    numerator = prod(prod(range(1, k, 2)) for k in moment)
    return Q(numerator, 2**degree * factorial(degree+1))


for ell in range(1, 13):
    # Symmetric tensor Re((e_1+i e_2)^tensor ell).
    coeff = {j: (-1)**(j//2)*comb(ell, j) for j in range(0, ell+1, 2)}
    norm2 = sum(comb(ell, j) for j in coeff)
    moment = sum(coeff[j]*coeff[k]*sphere((2*ell-j-k, j+k, 0, 0))
                 for j, k in product(coeff, repeat=2))
    assert moment == Q(norm2, 2**ell * (ell+1))
    assert sphere((2*ell, 0, 0, 0)) >= Q(1, 2**ell * (ell+1))

for beta, s, a, b in product([2, 3, 11], [Q(1), Q(1, 100)], range(7), range(7)):
    S, T = Q(max(a,b), beta), Q(min(a,b), beta)
    gain = S/(1+s*S)-T/(1+s*T)
    assert gain == (S-T)/((1+s*S)*(1+s*T))
    assert (S-T)/(1+6*s/beta)**2 <= gain <= S-T

for x, y in product(range(-2, 3), repeat=2):
    p = Q(1, 2)+Q(x-y, 16)
    assert Q(1, 4) <= p <= Q(3, 4)
    assert 4*(p-Q(1, 2))**2 == Q((x-y)**2, 64)

for q in [Q(1,5), Q(1,50), Q(1,1000)]:
    for n in range(1, 41):
        assert q/(1-(1-2*q)**n) <= q+Q(1,2*n)

print("SP223 sphere, scalar update and binary normalization passed")
