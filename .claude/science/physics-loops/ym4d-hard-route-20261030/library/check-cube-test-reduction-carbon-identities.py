# Exact algebraic sanity checks for check.md (no numerical proof steps).
from fractions import Fraction
import math

# 1. Check golden-ratio margin in (2559) and Theorem 1207:
# phi = (1 + sqrt(5))/2 => phi^2 = phi + 1 => phi^4 = (phi + 1)^2 = phi^2 + 2*phi + 1 = 3*phi + 2
# Check 3*phi + 2 < 8 <=> 3*phi < 6 <=> phi < 2 <=> 1 + sqrt(5) < 4 <=> sqrt(5) < 3 <=> 5 < 9.
assert 5 < 9
# Concrete rational choice for a in (2559): take a = 5/3 (> phi since (5/3)^2 - 5/3 - 1 = 25/9 - 24/9 = 1/9 > 0)
a = Fraction(5, 3)
assert a * a > a + 1  # (a + 1)/a^2 = (8/3)/(25/9) = 24/25 < 1
H = a * a  # 25/9 > 2
assert H > 2
assert H * H == Fraction(625, 81)  # 625/81 < 648/81 = 8!
eta = Fraction(1, 100)
assert (H * H) / ((1 - eta) ** 2) < 8
print(f"Rational witness for (2559): a={a}, H={H}, (a+1)/a^2={(a+1)/(a*a)}, H^2/(1-eta)^2={(H*H)/((1-eta)**2)} < 8")

# 2. Check identity (2541): m1^2/m2 - m1*m2/m3 == (m1/m2) * sum_i x_i * (1 - (m2/m3)*x_i)^2
xs = [Fraction(1, 1), Fraction(4, 5), Fraction(1, 3), Fraction(1, 10)]
m1 = sum(x for x in xs)
m2 = sum(x**2 for x in xs)
m3 = sum(x**3 for x in xs)
lhs = m1**2 / m2 - (m1 * m2) / m3
ratio_a = m2 / m3
rhs = (m1 / m2) * sum(x * (1 - ratio_a * x) ** 2 for x in xs)
assert lhs == rhs
print(f"Identity (2541) exact rational check: {lhs} == {rhs}")

# 3. Check Lemma 1202 triangle identity:
# Sum over (x,y) in [(t, a*t), (a*t, a^2*t), (a^2*t, t)] of [(h(y) + x*q(y)) - (h(x) + y*q(x))] / ((a^2 - a)*t)
# should equal q(t) - (1 + 1/a)*q(a*t) + (1/a)*q(a^2*t).
t = Fraction(7, 3)
h1, h2, h3 = Fraction(2, 5), Fraction(-1, 3), Fraction(11, 7)
q1, q2, q3 = Fraction(3, 11), Fraction(5, 13), Fraction(7, 17)
cycle = [
    ((h2 + t * q2) - (h1 + (a * t) * q1)),
    ((h3 + (a * t) * q3) - (h2 + (a * a * t) * q2)),
    ((h1 + (a * a * t) * q1) - (h3 + t * q3)),
]
tri_lhs = sum(cycle) / ((a * a - a) * t)
tri_rhs = q1 - (1 + 1 / a) * q2 + (1 / a) * q3
assert tri_lhs == tri_rhs
print(f"Lemma 1202 triangle identity exact rational check: {tri_lhs} == {tri_rhs}")

# 4. Check Theorem 1198 elimination (2552):
# Delta_j = 2*b_j - b_{j+1}/2 + err1_j
# Delta_j + Delta_{j+1} = 4*b_j - b_{j+2}/4 + err2_j
# Check: (2*Delta_j + (1/2)*Delta_{j+1}) - (Delta_j + Delta_{j+1}) == Delta_j - (1/2)*Delta_{j+1}
# and on main terms: 2*(2*b0 - b1/2) + (1/2)*(2*b1 - b2/2) - (4*b0 - b2/4) == 0
b0, b1, b2 = Fraction(19, 7), Fraction(-5, 3), Fraction(23, 11)
main_comb = 2 * (2 * b0 - b1 / 2) + Fraction(1, 2) * (2 * b1 - b2 / 2) - (4 * b0 - b2 / 4)
assert main_comb == 0
print("Theorem 1198 elimination (2552) exact rational check: 0 == 0")

# 5. Check 2-level crossover peak in Model B: Z(t; s^3) = 1 + exp(-sigma * t * s^3), x = exp(-sigma * s^4 / 8)
# At x = 1/2: D = (1 + x)*x*(1 - x)^2 / ((1 + x^2)*(1 + x^3)) = (3/2)*(1/2)*(1/4) / ((5/4)*(9/8)) = 2/15
x = Fraction(1, 2)
D_two = (1 + x) * x * (1 - x) ** 2 / ((1 + x**2) * (1 + x**3))
assert D_two == Fraction(2, 15)
print(f"Two-level crossover value at x=1/2: D = {D_two}")

# 6. Check lower bound for 3+1D free massless oscillator part from the 6 |n|=1 modes alone:
# x1 = exp(-pi/4) > 9/20 = 0.45 (since pi/4 < 0.7854 and exp(-0.79) > 0.4538 > 9/20: check (20/9)^4 vs e^pi)
# Let's check rigorously via Taylor series of exp(pi/4): pi < 3.16 => pi/4 < 79/100.
# e^(79/100) < sum_{k=0}^6 (79/100)^k / k! + (79/100)^7 / (7! * (1 - 79/800))
u = Fraction(79, 100)
s_exp = sum(u**k / math.factorial(k) for k in range(7)) + u**7 / (
    math.factorial(7) * (1 - u / 8)
)
assert s_exp < Fraction(20, 9)  # so exp(79/100) < 20/9 => exp(-pi/4) > exp(-79/100) > 9/20!
x_low = Fraction(9, 20)
# f(x) = 6*x*(1 - x)^2 / (1 + 6*x^3). Check monotonicity on [9/20, 1/2] or evaluate minimum:
# On [9/20, 1/2]: numerator 6*x*(1-x)^2 >= 6*(9/20)*(1 - 1/2)^2 = (27/10)*(1/4) = 27/40 = 0.675,
# where wait: x1 = exp(-pi/4) < 1/2 since pi/4 > 3.14/4 = 0.785 > log(2) = 0.69315!
# Let's prove pi/4 > log(2): log(2) = sum_{k>=1} 1/(k * 2^k) < sum_{k=1}^6 1/(k * 2^k) + 1/(7 * 2^6) < 3/4 < pi/4!
log2_up = sum(Fraction(1, k * (2**k)) for k in range(1, 7)) + Fraction(1, 7 * (2**6))
assert log2_up < Fraction(3, 4)  # log(2) < 3/4 < pi/4, so exp(-pi/4) < exp(-log 2) = 1/2!
D_osc_lower = (6 * x_low * (1 - Fraction(1, 2)) ** 2) / (1 + 6 * (Fraction(1, 2)) ** 3)
print(f"Rigorous rational lower bound on massless scalar D_osc: >= {D_osc_lower} = {float(D_osc_lower):.4f}")
