"""Row 2132 check: certified scalar inequalities (exact Fractions only).

1. r(1) = I2(1)/I1(1) enclosure from the positive series with a geometric tail.
2. lambda = 2 + 2 sqrt3, s = (lambda + sqrt(lambda^2 - 20))/2: enclosure; r s > 51/50;
   (r s)^11 - 8 r^11 > 1.
3. Reflection bound: (a/(1+a))^2 at a = 1/2 is 1/9; one-cycle bound 1/3.
4. Haar mass p(2pi/3) = 2/3 + sqrt3/(4 pi) > 2/3 (so 4/189 > 1/50 lower bound route).
5. 96/125 claim: r(96/125) < 3/16 and 2 (15/16)^11 < 1.
6. Degree-one minorant of 1_{J+}1_{J-} at a = 1/2 (reading C discussion): corners.
Run: python3 -I scalars.py
"""
from fractions import Fraction as F
from math import isqrt


def fact(n):
    r = 1
    for q in range(2, n + 1):
        r *= q
    return r


def bessel(n, b, T=30):
    """Lower and upper bound of I_n(b), 0 < b <= 2, positive series with tail."""
    s = F(0)
    for j in range(T):
        s += (b / 2) ** (2 * j + n) / (fact(j) * fact(j + n))
    nxt = (b / 2) ** (2 * T + n) / (fact(T) * fact(T + n))
    return s, s + 2 * nxt  # ratio of successive terms < 1/4 for b <= 2, T >= 1


def sqrt_bounds(x, S=10**30):
    lo = F(isqrt(int(x * S * S)), S)
    return lo, lo + F(1, S)


I1 = bessel(1, F(1))
I2 = bessel(2, F(1))
r_lo, r_hi = I2[0] / I1[1], I2[1] / I1[0]
assert F(6, 25) < r_lo < r_hi < F(1, 4)
s3 = sqrt_bounds(F(3))
lam = (2 + 2 * s3[0], 2 + 2 * s3[1])
disc = (sqrt_bounds(lam[0] ** 2 - 20)[0], sqrt_bounds(lam[1] ** 2 - 20)[1])
s = ((lam[0] + disc[0]) / 2, (lam[1] + disc[1]) / 2)
rs = (r_lo * s[0], r_hi * s[1])
assert rs[0] > F(51, 50)
assert rs[0] ** 11 - 8 * r_hi ** 11 > 1
for k in range(1, 12):
    assert rs[0] ** k > 1
print(f'r(1) in [{float(r_lo):.10f}, {float(r_hi):.10f}]')
print(f'lambda in [{float(lam[0]):.10f}, {float(lam[1]):.10f}], s in [{float(s[0]):.10f}, {float(s[1]):.10f}]')
print(f'r s in [{float(rs[0]):.10f}, {float(rs[1]):.10f}] > 51/50; (rs)^11 - 8 r^11 >= {float(rs[0]**11 - 8*r_hi**11):.6f} > 1')
# eigen-arc norms: adjacent sqrt(s^2+1-2 s cos t) > parallel s-1  (cos t = sqrt3/2 < 1): trivial
a = F(1, 2)
assert (a / (1 + a)) ** 2 == F(1, 9) and a / (1 + a) == F(1, 3)
print('(a/(1+a))^2 = 1/9 and a/(1+a) = 1/3 at a = 1/2 (delta = 2pi/3); increasing in a')
# p(2pi/3) = 2/3 + sqrt3/(4 pi) > 2/3 since sqrt3 > 0 and pi < 22/7: trivial; 4/189 > 1/50
assert F(4, 189) > F(1, 50)
# 96/125
b = F(96, 125)
rb = b / (4 + b * b / (6 + b * b / 8))
assert rb < F(3, 16) and 2 * F(15, 16) ** 11 < 1
print(f'r(96/125) <= {float(rb):.8f} < 3/16; 2(15/16)^11 = {float(2*F(15,16)**11):.6f} < 1')
# GL bound sanity vs series: r(b) <= b/(4 + b^2/(6 + b^2/8)) at b = 96/125
I1b, I2b = bessel(1, b), bessel(2, b)
assert I2b[1] / I1b[0] <= rb
# degree-one minorant g = k (1 + 3x + 3y + 5xy), k = 1/12, vs 1[x>=-1/2]1[y>=-1/2]
k = F(1, 12)
g = lambda x, y: k * (1 + 3 * x + 3 * y + 5 * x * y)
outside = [(-1, -1), (-1, 1), (F(-1, 2), -1), (F(-1, 2), 1), (-1, F(-1, 2)), (1, F(-1, 2)), (1, -1)]
assert all(g(F(x), F(y)) <= 0 for x, y in outside)
assert g(F(1), F(1)) == 1
print('degree-one RP minorant of the two-cycle indicator at a = 1/2: constant 1/12 (bilinear, corner check)')
# threshold flux t* with r(1) s(t*) = 1 (guide, float): lambda* = 1/r + 5 r
import math
rf = float(r_lo)
lstar = 1 / rf + 5 * rf
tstar = math.acos((lstar - 2) / 4)
print(f'GUIDE: constant-flux exteriors have r s >= 1 up to cycle angle 4t* = {4*tstar:.4f} rad '
      f'({math.degrees(4*tstar):.2f} deg); 2pi/3 = {2*math.pi/3:.4f}')
