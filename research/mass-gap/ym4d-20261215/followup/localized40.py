"""LV40. Exact finite diagnostics, no Wilson sampling."""
from fractions import Fraction as Q
from math import comb, factorial


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


# The time transform is -i times the longitudinal spatial transform.
# Compare reflected pairings with the cross-product identity independently.
def cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2]
                 for i in range(3))


w = (Q(2, 3), Q(1, 3), Q(-2, 3))
a, b = (1, 3, 5), (7, -1, 4)
transverse = dot(cross(w, a), cross(w, b))
term = dot(w, a) * dot(w, b)
assert dot(w, w) == 1
assert transverse == dot(a, b) - term
assert transverse != dot(a, b) + term
assert dot(w, w) - dot(w, w)**2 == 0
print("transverse pairing", transverse, "reversed temporal sign", dot(a, b) + term)

# Symmetric wave (r-s)^2, with r^3 s^3 dr ds. Compare direct Laplace
# integration at unit time to the simplex coefficient via y=2u-1.
coefficient = sum(Q((-1)**i * comb(3, i), 64 * (2*i+5)) for i in range(4))
direct = sum((-1)**i * comb(4, i) * factorial(3+i) * factorial(7-i)
             for i in range(5))
assert direct == factorial(11) * coefficient > 0
assert direct != factorial(10) * coefficient
assert direct != sum(comb(4, i) * factorial(3+i) * factorial(7-i)
                     for i in range(5))
print("degree 2, Taylor order 2, simplex", coefficient, "Laplace at 1", direct)

# Exact positive transfer moments. A missing positivity hypothesis breaks
# monotonicity despite the displayed return sequence staying positive.
def ratios(second):
    def c(j):
        return 2 * Q(3, 4)**j + second**j
    return [c(j+1) / c(j) for j in range(6)]


good, bad = ratios(Q(1, 2)), ratios(Q(-1, 2))
assert all(x < y for x, y in zip(good, good[1:]))
assert min(bad) > 0 and any(x > y for x, y in zip(bad, bad[1:]))
print("positive transfer", *good)
print("negative eigenvalue", *bad)
