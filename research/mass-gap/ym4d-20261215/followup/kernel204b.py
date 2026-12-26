"""OK204b. Deterministic checks of the ordered kernels. Python 3.11+.
No sampling or gauge estimates. D=1 unless explicitly varied.
"""
from decimal import Decimal as Q, getcontext
from itertools import product
from math import factorial

getcontext().prec = 190
one = Q(1)
e = one.exp()


def value(coeff, x):
    v = Q(0)
    for a in reversed(coeff):
        v = v*x+a
    return v


def integrate_to(poly, x):
    coeff = [Q(0)] + [-v/(i+1) for i, v in enumerate(poly)]
    coeff[0] = -value(coeff, x)
    return coeff


def monomial(poly, lo, hi, k, degree, X):
    if degree < k:
        return Q(0)
    p = degree-k+1
    moment = sum(a*(hi**(p+i)-lo**(p+i))/(p+i)
                 for i, a in enumerate(poly))
    return moment * factorial(degree) / factorial(degree-k) / X**degree


tests = 0
for N, ux, D in product((12, 25, 49), map(Q, ('.29', '.81', '1.27')),
                        (Q(1), Q('2.3'))):
    X = ux / D
    b0 = N*(-ux).exp()
    assert b0 >= 3
    A = D/e
    a = [None] + [min(X, (Q(N)/j).ln()/D) for j in range(1, N+1)]
    coeff = [one]
    totals = {p: Q(0) for p in (0, N-1, N, N+3, 2*N, 5*N)}
    for k in range(1, N):
        lo, hi = a[k+1], a[k]
        if hi > lo:
            for p in totals:
                totals[p] += monomial(coeff, lo, hi, k, p, X)
            for r in (Q('.05'), Q('.5'), Q('.96')):
                x = lo+(hi-lo)*r
                u = D*(X-x)
                b = N*(-D*x).exp()
                theta = b-k
                assert 0 < theta < 1
                K = value(coeff, x)
                n = k-1
                W = K * factorial(k) * A**k / (D*k)
                tau = min(one, u)
                upper = (one-e*b0).exp() if u >= 1 else (-Q(k)).exp()*u**n
                assert W <= upper*(1+Q('1e-55'))
                assert upper <= (2*e-e*b0).exp()
                box = theta*(tau/(D*b))**n
                cyclic = box*(n-1)**(n-1)/factorial(n-1)/(n-1)
                assert K >= max(box, cyclic)*(1-Q('1e-55'))
                assert W >= Q('.01')*theta/k*(-Q(k)).exp()*tau**n
                tests += 1
        coeff = integrate_to(coeff, lo)
    assert totals[0] == 0  # The endpoint value of the constant would be 1.
    # x^(N-1) also has a valid formula because the top order drops at 0+.
    assert all(abs(totals[p]-1) < Q('1e-75') for p in totals if p)
    # Signed log series of the polynomial sign control, first five powers.
    v = Q('.17')
    weights = [Q(2)*(-1)**(j+1)/j -
               (Q((-1)**(j//2+1))/(j//2) if j % 2 == 0 else 0)
               for j in range(1, 6)]
    assert sum(abs(w)*v**j for j, w in enumerate(weights, 1)) <= 4*v/(1-v)

# Finite verification of the cyclic occupancy bound.
for n in range(1, 7):
    good = 0
    for bins in product(range(n), repeat=n):
        if all(x <= i for i, x in enumerate(sorted(bins))):
            good += 1
    assert good*n >= n**n
print(tests, "ordered kernel samples, contact and missing-constant checks,"
      " polynomial sign comparison and cyclic occupancy bounds passed")
