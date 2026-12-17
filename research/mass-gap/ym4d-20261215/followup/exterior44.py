"""EH44. Algebraic, free-field and history controls only, no Wilson sampling."""
from fractions import Fraction as Q
from math import exp, expm1, log, pi
from itertools import product

a, b = Q(10, 9), Q(9, 10)
costs = (3*(1-b)+b/2, 1-b+Q(9, 10)*b, 5*(1-b))
assert a > b*Q(121, 100) and 5 < 10*b
assert costs == (Q(3, 4), Q(91, 100), Q(1, 2))
assert max(costs) < a and 4 < 5
print("middle scale exponents", *(str(x-a) for x in costs))
d, e = Q(5, 10**5), Q(1, 10**18)
def below(d):
    return (Q(1, 8192)-d*d)**3 > 56**3*(1+d)**2*(d**4+e)
assert below(d) and not below(Q(6, 10**5))
print("LC43 threshold at 5e-5 passes, 6e-5 fails")

# Unit-time discretization of the spatial angular average in (5).
# Radial density p^3 and short exponential source give 6/(2+T)^4
# exactly in the continuum. Use the convergent series of sinh(x)/x-1.
def cov(t):
    c = 6/(2+t)**4
    term = c*c/6
    s = term
    for k in range(2, 12):
        term *= c*c/((2*k)*(2*k+1))
        s += term
    return s
assert abs(10**48*cov(10**6)-6) < .0001
ratios = [cov(t+1)/cov(t) for t in (1, 16, 256, 4096, 10**6)]
assert ratios == sorted(ratios) and ratios[-1] > .99999
assert exp(-1) < ratios[-1]
print("radial power control and increasing unit-lag ratios", *(f"{v:.6f}" for v in ratios))

# A hidden state of arbitrarily small weight takes over at a late wait.
mass = 1.e-10
def ratio(k):
    left, right = exp(-k), mass*exp(-.0001*k)
    return (left*exp(-1)+right*exp(-.0001))/(left+right)
assert ratio(0) < .37 and ratio(128) > .9998
# The nonzero-mode Bose lower bound on a cube and the mass penalty.
for L in (1024, 2**20, 2**40):
    T = 2*log(L)
    h = int(L/(12*T))
    assert h > 0 and 2*pi*3**.5*h*T/L < 1
    assert -log(-expm1(-1))*((2*h+1)**3-1) > .00001*(L/T)**3
print("small overlap, gapless cube and mass penalty controls pass")

def history(n, copied):
    law = {}
    signs = list(product((-1, 1), repeat=n))
    for x, y in product(signs, repeat=2):
        if copied and (len(set(x)) > 1 or len(set(y)) > 1):
            continue
        q = Q(1)
        for xi, yi in zip(x, y):
            q *= Q(2+xi*yi, 8)
            if copied:
                break
        law[x, y] = q
    assert sum(law.values()) == 1
    m = {x: sum(q for (z, _), q in law.items() if z == x) for x in signs}
    information = sum(float(q)*log(float(q/(m[x]*m[y]))) for (x,y),q in law.items())
    h = 0 if n == 1 or not copied else 1
    residual = sum(q*(x[-1]-h*x[0])*y[-1] for (x, y), q in law.items())
    assert residual == (0 if h else Q(1, 2))
    return information

single = history(1, False)
assert single >= 1/8
for n in (2, 3, 4):
    assert abs(history(n, False)-n*single) < 1.e-12
    assert abs(history(n, True)-single) < 1.e-12
print("pair information, independent four, copied four", *(f"{v:.6f}" for v in
      (single, history(4, False), history(4, True))))

