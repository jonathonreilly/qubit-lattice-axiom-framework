"""Finite endpoint-selection checks for §2. No asymptotic Wilson data."""
import cmath
from math import cosh, exp, sqrt, tanh, log1p

# Laplace transform cosh(M(x-beta)). The endpoint has an extremely sharp
# transition. A shared shifted endpoint works for two different volumes.
for n in (10000, 100000, 1000000):
    beta, delta = 2., .08
    M = 2*n
    a = sqrt(delta/M)
    def inc(y):
        return sum(k*(tanh(k*(y+2*a-beta))-tanh(k*(y-2*a-beta)))
                   for k in (n, M))
    grid = [beta - delta*i/128 for i in range(129)]
    y = min(grid, key=inc)
    assert inc(y)*a < 1 and inc(beta)*a > 30
    assert a*M > 20
    for k in (n, M):
        x = y-a/32
        # Work with the exact normalized two-atom weights.
        logit = 2*k*(x-beta)
        logp = logit-log1p(exp(logit))
        prob = exp(logp)
        mean = k*(2*prob-1)
        for sign in (-1, 1):
            mgf = (exp(logp+sign*a*(k-mean)) +
                   (1-prob)*exp(sign*a*(-k-mean)))
            assert 1-1e-10 <= mgf <= exp(a*inc(y))+1e-10
        # At the prescribed endpoint even the centered mgf can be huge.
        assert cosh(a*k) > 1000
        for w in (2, -2, 2j, -2j):
            u = w*(y-x)
            den = (cmath.exp(logp+u*(k-mean)) +
                   (1-prob)*cmath.exp(u*(-k-mean)))
            assert abs(den-1) < .5
print("Common endpoint, centered exponential bound and sharp transition passed")
