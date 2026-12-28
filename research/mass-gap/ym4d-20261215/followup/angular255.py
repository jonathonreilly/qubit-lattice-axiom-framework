"""AV255. Finite identities and controls. No numerical Wilson estimate."""
from cmath import exp as cexp
from math import exp, pi, sqrt

for D in (8, 16, 32, 64, 128):
    for x in (.01, .4, .75, .98, .999999, 1.0):
        series = [0.] + [x**(k-1)+x**(D-k-1) for k in range(1, D)]
        coeff = [sum(v * cexp(2j*pi*k*j/D) for k, v in enumerate(series))/D
                 for j in range(D)]
        assert sum(map(abs, coeff)) <= 4/x + 1e-9
        assert all(abs(z.imag) < 1e-10 for z in coeff)
        assert min(z.real + (1+x**D)/(x*D) for z in coeff) >= -1e-10
        if x == 1:
            assert abs(coeff[0] - 2*(1-1/D)) < 1e-10
            assert coeff[1].real < 0
for J in (2**14, 2**16):
    eta = 1/32
    L = 1
    while 2*L <= eta*J:
        L *= 2
    assert eta/(2*L) < 1/J
    assert eta*J/L >= 1
z = exp(-4*pi/sqrt(3))
assert ((1+z)/(1-z))**3 - 1 < .69
for s in (32, 64, 1024, 4096):
    p = 1/s
    r = exp(-1/s)
    thermal = (p + (1-p)*r**s)/(1+r**s)
    assert 1+r**(s//2) < 1.61
    assert thermal > .26 and p < .04
    assert abs(1-r**(s//8)) > .11
    assert (1-1**(s//8))**2 == 0
print("AV255 Fourier, dyadic remainder, rare thermal and speed controls passed")
