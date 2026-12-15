"""Finite controls for aligned7. Python standard library."""
from math import ceil, cos, factorial, gcd, log, pi, sqrt
from fractions import Fraction as Q
from itertools import product


def returns(n, phases, R):
    seen = {}
    for h in range(R**len(phases)+1):
        cell = tuple(((h*p) % n)*R//n for p in phases)
        if cell in seen:
            d = h-seen[cell]
            assert all(1-cos(2*pi*((d*p) % n)/n) <= (2*pi/R)**2/2+1e-14
                       for p in phases)
            return d
        seen[cell] = h
    raise AssertionError


assert Q(2, 3)*(Q(296, 100)-Q(800, 8000)) > Q(19, 10)
assert Q(156, 10)-8*Q(19, 10) == Q(2, 5)
assert log(1.9)-15/64 > log(4/3)
assert Q(97, 100) > Q(26, 27)
# Average of trivial and parity characters, a nonnegative translated trace.
def phi(t):
    return (1+(-1)**t)/2


assert phi(2) == 1 and phi(24//8) == 0 and phi(48//8) == 1
print("misaligned return loss", 1-phi(2), "target loss", 1-phi(24//8))
R = 4
q = 3
n = q**3*factorial(R**2)
freq = [n//2, n//3+5, n//5, n//8+1, 1, n-1]
for ps in product(freq, repeat=2):
    d = returns(n, ps, R)
    assert n//q**3 % d == 0
    assert (n//q**3) % gcd(d, n) == 0
print("36 two-frequency returns passed")
# The sign of this finite margin depends on the starting majorant.
# The unknown heat-test constant and physical inputs are not tested.
L = 10**30
starts = (34, 40)
H = {h: float(h) for h in starts}
for i in range(1, 27):
    ell = log(L)
    u = 4*ceil(ell**2/4)
    a, b = ell.as_integer_ratio()
    target = b*L//(64*u*a)
    q = 1 << ((target.bit_length()+2)//3)
    while True:
        x = (2*q+target//(q*q))//3
        if x >= q:
            break
        q = x
    assert q**3 <= target < (q+1)**3
    assert q >= 2 and 64*q**3*u*a <= b*L
    L *= q
    for start in starts:
        H[start] = (1+15/(64*ell))*H[start]+log(q)/2-log(1.9)
        margin = (log(L)-log(u))/2-H[start]
        if i in (1, 12, 26):
            print("H0", start, "step", i, "half log aspect less majorant %.6f" % margin)
half_log_aspect = (log(L)-log(u))/2
assert H[34] < half_log_aspect < H[40]
