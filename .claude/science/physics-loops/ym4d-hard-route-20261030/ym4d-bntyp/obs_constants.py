"""Exact-fraction check of the constants in Theorem OBS (library/gap-bntyp-fable.md, Section 4).
No floating point in the checks. Units: beta = 1 (all quantities scale; t = b^2/beta is the parameter)."""
from fractions import Fraction as F
a = F(5, 2); beta = F(1)
D_sqrt = F(3, 2); assert D_sqrt**2 == a*a - 4*beta*beta
q = (a + D_sqrt)/2; r = beta/q
assert q == 2 and r == F(1, 2)
g = lambda d: r**d/D_sqrt                      # g_inf(d)
assert g(0) == F(2, 3) and 1 + beta*g(1) == F(4, 3)
# n = 2 inverse: row sums 1/(a - beta)
det = a*a - beta*beta
assert (a + beta)/det == F(2, 3)
# tails beyond the window of 6 sites
tail1 = g(6)/(1 - r); tail2 = g(5)/(1 - r)     # sum_{j>6} g(j-1), sum_{j>6} g(j-2)
assert tail1 == F(1, 48) and tail2 == F(1, 24)
gam1 = F(2, 3) - tail1; gam2 = F(2, 3) - tail2
assert gam1 == F(31, 48) and gam2 == F(5, 8)
assert a*gam1 == F(155, 96) and a*gam1 > F(4, 3)
# exponents per unit t: c = (4/5) b, c*b*gam2 - c^2 v/2 with v <= 2/3
c = F(4, 5)
kappa = c*gam2 - c*c*F(2, 3)/2
assert kappa == F(43, 150)
kink = 2*beta/(a*a)                             # 2 J' / t with J' = b^2 beta / a^2
assert kink == F(8, 25) and kink > kappa
barrier = 1/(2*a)                               # T^2/2 per unit t
assert barrier == F(1, 5) and kappa - barrier == F(13, 150)
# t = 200: e^(-52/3) < e^(-17) < 2^(-24) from e > 2718/1000
e_lo = F(2718, 1000)
assert e_lo**17 > 2**24
assert F(13, 150)*200 > 17
# e^(-43*200/150) = e^(-172/3) < e^(-57) < 2^(-80) from e > 2718/1000
assert e_lo**57 > 2**80 and F(43, 150)*200 > 57
# (2 pi)^(1/2) * 80^(1/2) < 23 : 2*pi*80 < 529 from pi < 22/7
assert 2*F(22, 7)*80 < 23**2
# 2 + pi/4 < 3
assert 2 + F(22, 7)/4 < 3
total = 7*320*(3*F(1, 2**80) + 23*F(1, 2**24))
assert total < F(4, 1000)
print("bound on C_T*(5 e^(-8t/25) + 2 e^(-43t/150)) at t=200:", float(total))
print("4 beta^2 Lambda_AV <=", float(F(16, 25)*(1 + F(4, 1000))))
# rate that a BN'-type theorem with Lambda_AV would give at eps = 13/20: e^(-omega) = (1 - sqrt(1 - eps))/sqrt(eps)
eps = F(13, 20)
# check e^(-omega) < 0.52 : (1 - sqrt(1-eps)) < 0.52 sqrt(eps)  <=>  sqrt(1-eps) > 1 - 0.52 sqrt(eps)
# use sqrt(eps) > 0.806 (0.806^2 = 0.649636 < 0.65) and sqrt(1-eps) > 0.591 (0.591^2 = 0.349281 < 0.35)
assert F(806, 1000)**2 < eps and F(591, 1000)**2 < 1 - eps
assert F(591, 1000) > 1 - F(52, 100)*F(806, 1000)
print("all checks pass")
