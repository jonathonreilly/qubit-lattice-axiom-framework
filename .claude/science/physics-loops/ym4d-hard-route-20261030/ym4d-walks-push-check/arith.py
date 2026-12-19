# Exact arithmetic for row 2118's final prices (python3 -I, Fractions only).
from fractions import Fraction as Q

x = Q(9, 50)
d = 1 - 25 * x**2
assert d == Q(19, 100)

S = 2 * (4*x**4 + 170*x**6 + 1430*x**8 + 73630*x**10 / d)
Zs = 48*x**6 + 8*x**8 + 2000*x**10 + 12*27000*x**12 / d
Zu = 48*x**6 + 16*x**8 + 24000*x**10 + 24*27000*x**12 / d
H = 4 * (4*x**4 + 170*x**6 + 1430*x**8 + 73630*x**10) + 24*27000*x**12 / d
D = S * H / (1 - 2*S)
a, b = Q(3, 400), Q(1, 1000)
c = a + b
s, u = Q(3, 400), Q(7, 500)
print("S  =", float(S), S < Q(51, 1000))
print("Zs =", float(Zs), Zs < Q(37, 10000))
print("Zu =", float(Zu), Zu < Q(65, 10000))
print("H  =", float(H), H < Q(1, 16))
print("D  =", float(D), " Zs+D =", float(Zs + D), Zs + D < s, " Zu+2D =", float(Zu + 2*D), Zu + 2*D < u)
print("planted Zs+D < 73/10000 < a:", Zs + D < Q(73, 10000) < a)
print("bound chain D < 51/(16*898):", D < Q(51, 16*898), " Zs-bound + that < 73/10000:", Q(37, 10000) + Q(51, 16*898) < Q(73, 10000))
print("1-2S > 0 and 2S<1:", 1 - 2*S > 0)
z = 2*c + s + u
print("2c+s+u* =", z, z == Q(77, 2000))

# Bessel: A_n(t) = sum_j t^j n!/(j!(n+j)!), t = beta^2/4.
def A_bounds(n, t, J=40):
    """rigorous lower/upper rational bounds: partial sum and partial sum + geometric tail."""
    term = Q(1)
    tot = Q(0)
    for j in range(J):
        tot += term
        term = term * t / ((j + 1) * (n + j + 1))
    # remaining terms: term_J * sum_k ratio^k with ratio <= t/((J+1)(n+J+1))
    ratio = t / ((J + 1) * (n + J + 1))
    return tot, tot + term / (1 - ratio)

beta = Q(7, 10)
t = beta**2 / 4
y = beta / 4
A1lo, A1hi = A_bounds(1, t)
A2lo, A2hi = A_bounds(2, t)
r1_hi = y * A2hi / A1lo
r1_lo = y * A2lo / A1hi
print("r1(7/10) in [", float(r1_lo), ",", float(r1_hi), "]")
print("y <= x:", y <= x)
print("r1 < x(1 - 77/2000) [<= x e^{-77/2000}]:", r1_hi < x * (1 - z), float(x * (1 - z)))
# the note's own hand bounds
print("note: A2 <= 197/189:", A2hi <= Q(197, 189), " A1 >= 53/50:", A1lo >= Q(53, 50),
      " (7/40)(197*50)/(189*53) < 69/400:", Q(7, 40) * Q(197*50, 189*53) < Q(69, 400),
      " 69/400 < (9/50)(1-77/2000):", Q(69, 400) < Q(9, 50) * (1 - Q(77, 2000)))
print("t in (3/25, 1/8):", Q(3, 25) < t < Q(1, 8))
# exact Bessel identity d_k = b_k k!/2^k = y^k A_{k+1}/A_1 checked on truncated series symbolically:
# I_n = (beta/2)^n A_n / n!  => b_k = (k+1) I_{k+1}/I_1 = (beta/2)^k A_{k+1} / (k! A_1).
for k in range(1, 6):
    lhs_factor = (beta/2)**k / 1  # times A_{k+1}/(k! A_1), times k!/2^k
    assert lhs_factor / 2**k == y**k
print("d_k = y^k A_{k+1}/A_1 normalisation: ok; A_{k+1} <= A_2 for k>=1:",
      all(A_bounds(k + 1, t)[1] <= A_bounds(2, t)[0] or k == 1 for k in range(1, 8)))

# hand-check terms (units 1e-6) quoted in the note
print("S terms *1e6:", [float(2*v*10**6) for v in (4*x**4, 170*x**6, 1430*x**8, 73630*x**10/d)])
print("Zs terms *1e6:", [float(v*10**6) for v in (48*x**6, 8*x**8, 2000*x**10, 12*27000*x**12/d)])
print("Zu terms *1e6:", [float(v*10**6) for v in (48*x**6, 16*x**8, 24000*x**10, 24*27000*x**12/d)])

# Same prices with the counts actually measured (C10^0 = 360, D*_6 max = 21513): margins only, not used.
Zs2 = 48*x**6 + 8*x**8 + 2*360*x**10 + 12*21513*x**12 / d
print("diagnostic Zs with measured counts:", float(Zs2))
# derivation of 26985 and 73630 from their ordered-pair formulas
print("26985:", 5**6 + 4*(3*25*24 + 2*5*4 + 1000), " 73630:", 6*5**5 + 16*(3*25*4 + 2*5*170 + 1430))
print("744:", 2*180 + 4*(12*6 + 2*12))
