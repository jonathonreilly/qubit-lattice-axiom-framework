"""Exact rational arithmetic for row 2166 (check of row 2165). Fractions only for every
comparison reported as proof."""
from fractions import Fraction as Fr
from math import factorial
import sympy as sy

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)

# --- normalisations (sympy exact) ---
th, b = sy.symbols('theta beta', positive=True)
dens = 2 * sy.sin(th) ** 2 / sy.pi
mom = lambda n: sy.simplify(sy.integrate(dens * sy.cos(th) ** n, (th, 0, sy.pi)))
say("M_2 =", mom(2), " M_10 =", mom(10))
# chi_1 = 2 cos theta; normalised one-face coefficient int e^{beta u} chi_1 / int e^{beta u}, series in beta
num = sum(b ** n / sy.factorial(n) * sy.integrate(dens * sy.cos(th) ** n * 2 * sy.cos(th), (th, 0, sy.pi)) for n in range(0, 6))
den = sum(b ** n / sy.factorial(n) * mom(n) for n in range(0, 6))
say("fundamental coefficient series:", sy.series(num / den, b, 0, 4))
# b_k = (k+1) I_{k+1}/I_1 ; check b_1 = 2 I_2/I_1 series
I = lambda n: sum((b / 2) ** (n + 2 * j) / (sy.factorial(j) * sy.factorial(n + j)) for j in range(6))
say("2 I_2/I_1 series:", sy.series(2 * I(2) / I(1), b, 0, 4))

# --- constants ---
t0 = Fr(25, 24); rho = Fr(25, 36)
g = lambda j: Fr(1) if j == 0 else t0 ** (j - 1) * Fr(2 ** j, factorial(j + 1))
mx = max(g(i + j) / (g(i) * g(j)) for i in range(1, 40) for j in range(1, 40))
say("max_{i,j<40} g(i+j)/(g(i)g(j)) =", mx, " == rho:", mx == rho, "; max g(j), j=1..60:", max(g(j) for j in range(1, 61)))
alpha = 1 - 3 * (1 - rho) / 625
kappa = Fr(7, 10) * (1 + rho) + 2
say("alpha =", alpha, " kappa =", kappa, " kappa == 1147/360:", kappa == Fr(1147, 360))

# --- spectral bound formula of the note (exact) ---
m = Fr(1, 1296); h = Fr(841, 25)
q = lambda v: v * v - 18 * v + 42
mo = [1, 6, 70, 1166, 23814]
qq = mo[4] - 36 * mo[3] + (324 + 84) * mo[2] - 2 * 18 * 42 * mo[1] + 42 * 42 * mo[0]
say("<q^2> =", qq)
v5 = h * qq + m * (36 - h) * q(Fr(36)) ** 2 - (1764 * mo[1] - 1512 * mo[2] + 408 * mo[3] - 36 * mo[4])
p5 = [-6250, 15625, -6250, 875, -50, 1]
C10 = 4 + sum(c * mo[j] for j, c in enumerate(p5[:5])) + v5
say("<v^5> bound =", float(v5), " C_10 bound =", float(C10), "<= 61201:", C10 <= 61201)
coef = (qq - m * q(Fr(36)) ** 2) / q(h) ** 2
say("coefficient (3090 - m q(36)^2)/q(h)^2 =", float(coef), " < 211/25000:", 0 < coef < Fr(211, 25000))
B = Fr(361, 16)
Cbar = {2: 4, 3: 168, 4: 1428, 5: 61201, 6: 1340000, 7: 30000000, 8: 690000000, 9: 15800000000,
        10: 365000000000, 11: 8400000000000}
for k in range(6, 12):
    bd = 4 + m * (25 ** k + 1) + 2 * 5 ** k + coef * (B ** k + 5 ** k)
    say(" k=%d spectral bound %.6g  Cbar %d  ok:" % (k, float(bd), Cbar[k]), bd <= Cbar[k])
# exact side-6 counts (side6.log)
side6 = {2: 4, 3: 170, 4: 1428, 5: 30480, 6: 562126, 7: 11223632, 8: 233350004, 9: 5034445730,
         10: 111834495844, 11: 2545974087008}
say("Cbar >= exact side-6 counts for 2i = 10..22:", all(Cbar[k] >= side6[k] for k in range(5, 12)),
    "; 2i = 4..8 use the Z^4 values 4,168,1428 (side-6 values 4,170,1428 are folded)")
D12 = 6 * 5 ** 12 + 16 * sum((12 - i) * 5 ** (11 - i) * Cbar[i] for i in range(2, 12))
say("D_12 =", D12, " == 219315546593750:", D12 == 219315546593750, "; >= side-6 direct D_12 67346956378918:", D12 >= 67346956378918)
B0 = {2: 0, 3: 24, 4: 4, 5: 360, 6: 5114, 7: 110000}
D = 6 * 5 ** 8 + 16 * sum((8 - i) * 5 ** (7 - i) * B0[i] for i in range(2, 8))
D7 = 6 * 5 ** 7 + 16 * sum((7 - i) * 5 ** (6 - i) * B0[i] for i in range(2, 7))
say("D = D_8^0 =", D, "== 6585990:", D == 6585990, "; D*_7 =", D7)
say("24481 >= 4*61201/10:", 24481 >= Fr(4 * 61201, 10), "; 447000 >= 4*1340000/12:", 447000 >= Fr(4 * 1340000, 12))

def prices(x):
    w = 25 * x * x
    T = (1 + w + w * w) / (1 - alpha * w ** 3)
    S = 2 * sum(Cbar[i] * x ** (2 * i) for i in range(2, 12)) + 2 * D12 * x ** 24 * T
    Z = 2 * sum(B0[i] * x ** (2 * i) for i in range(3, 8)) + 2 * D * x ** 16 * T
    H = 4 * x ** 4 + 712 * x ** 8 + 24481 * x ** 10 + 447000 * x ** 12 + 4 * 804974 * x ** 14 + 4 * D * x ** 16 * T
    U = S - 48 * x ** 6
    P = Z + U * H / (1 - 2 * U)
    return dict(w=w, T=T, S=S, Z=Z, H=H, U=U, P=P, aw3=alpha * w ** 3)

x = Fr(1561, 8000); P0 = Fr(71939, 10 ** 7)
pr = prices(x)
for k in ("T", "S", "Z", "H", "U", "P"):
    say("x=1561/8000: %s = %.12f" % (k, float(pr[k])))
say("alpha w^3 < 1:", pr["aw3"] < 1, "; 2U < 1:", 2 * pr["U"] < 1, "; P < P0 = 71939/10^7:", pr["P"] < P0,
    "; P0 - P = %.3e" % float(P0 - pr["P"]))
say("T < 2057679352/10^8:", pr["T"] < Fr(2057679352, 10 ** 8))
say("P - 14032 x^14 < a = P0 - x^14:", pr["P"] - 14032 * x ** 14 < P0 - x ** 14)
# note's table entries (upper numerators in 1e-9)
tabS = [11596894, 18544571, 6001524, 9793044, 8163752, 6958764, 6093766, 5312753, 4672843, 4094430, 83750441]
tabZ = [2649225, 16811, 57606, 31157, 25516, 1196839]
tabH = [5798447, 1496179, 1958657, 1361641, 373442, 2393677]
termsS = [2 * Cbar[i] * x ** (2 * i) for i in range(2, 12)] + [2 * D12 * x ** 24 * pr["T"]]
termsZ = [2 * B0[i] * x ** (2 * i) for i in range(3, 8)] + [2 * D * x ** 16 * pr["T"]]
termsH = [4 * x ** 4, 712 * x ** 8, 24481 * x ** 10, 447000 * x ** 12, 4 * 804974 * x ** 14, 4 * D * x ** 16 * pr["T"]]
for name, terms, tab in (("S", termsS, tabS), ("Z", termsZ, tabZ), ("H", termsH, tabH)):
    ok = [t * 10 ** 9 <= n for t, n in zip(terms, tab)]
    tight = [n - 1 < t * 10 ** 9 for t, n in zip(terms, tab)]
    say(" table %s: every entry an upper bound: %s; every entry tight to 1e-9: %s" % (name, all(ok), all(tight)))

# --- Bessel ratio r = (beta/4) A_2/A_1, rigorous enclosure ---
def Aenc(n, t, J=40):
    s = sum(Fr(factorial(n), factorial(j) * factorial(n + j)) * t ** j for j in range(J + 1))
    nxt = Fr(factorial(n), factorial(J + 1) * factorial(n + J + 1)) * t ** (J + 1)
    ratio = t / ((J + 2) * (n + J + 2))
    return s, s + nxt / (1 - ratio)
def renc(beta):
    t = beta * beta / 4
    a1l, a1u = Aenc(1, t); a2l, a2u = Aenc(2, t)
    return beta / 4 * a2l / a1u, beta / 4 * a2u / a1l
def explow(L, deg=7):  # alternating series, odd final degree -> lower bound for e^{-L}, 0<L<1
    return sum((-L) ** k / factorial(k) for k in range(deg + 1))
def expup(L, deg=8):
    return sum((-L) ** k / factorial(k) for k in range(deg + 1))
beta = Fr(782008, 10 ** 6)
rl, ru = renc(beta)
L0 = kappa * P0
lhs = x * explow(L0)
say("r(0.782008) in [%.12f, %.12f]" % (float(rl), float(ru)), "; x exp(-kappa P0) >= %.12f" % float(lhs))
say("CERTIFICATE r(0.782008) < x exp(-kappa P0):", ru < lhs, " margin %.3e" % float(lhs - ru))
say("note's cubic lower bound x(1-L+L^2/2-L^3/6) > 190703487/10^9:", x * (1 - L0 + L0 ** 2 / 2 - L0 ** 3 / 6) > Fr(190703487, 10 ** 9),
    "; r upper < 190703454/10^9:", ru < Fr(190703454, 10 ** 9))
t = beta ** 2 / 4
A2u = 1 + t / 3 + t ** 2 / 24 + t ** 3 / (360 * (1 - t / 24)); A1l = 1 + t / 2 + t ** 2 / 12 + t ** 3 / 144
say("note's A_2 upper < 1051945265/10^9:", A2u < Fr(1051945265, 10 ** 9), "; A_1 lower > 1078414675/10^9:", A1l > Fr(1078414675, 10 ** 9),
    "; A2 tail bound valid (ratio t/(4*6)... term ratio check):", all(Fr(factorial(2), factorial(j+1)*factorial(j+3))*t**(j+1) <= Fr(factorial(2), factorial(j)*factorial(j+2))*t**j * t/24 for j in range(3, 30)))
# y/r <= 1 + beta^2/24 at this beta (numeric check of the inequality, exact)
say("y/r <= 25/24 at 0.782008:", (beta / 4) / rl <= t0)
# --- optimality bracket (claim beta_* < 0.782009) ---
def EP(x):
    pr = prices(x); w, T, U, H, Z = pr["w"], pr["T"], pr["U"], pr["H"], pr["Z"]
    tt = alpha * w ** 3
    ET = (2 * w + 4 * w * w + 6 * tt * T) / (1 - tt)
    Eterm = lambda A, j: A * x ** j * (j * T + ET)
    ES = 2 * sum(2 * i * Cbar[i] * x ** (2 * i) for i in range(2, 12)) + Eterm(2 * D12, 24)
    EZ = 2 * sum(2 * i * B0[i] * x ** (2 * i) for i in range(3, 8)) + Eterm(2 * D, 16)
    EH = 16 * x ** 4 + 8 * 712 * x ** 8 + 10 * 24481 * x ** 10 + 12 * 447000 * x ** 12 + 14 * 4 * 804974 * x ** 14 + Eterm(4 * D, 16)
    EU = ES - 6 * 48 * x ** 6
    return EZ + EU * H / (1 - 2 * U) ** 2 + U * EH / (1 - 2 * U)
xm = Fr(19512553, 10 ** 8); xp = Fr(19512554, 10 ** 8)
km, kp_ = kappa * EP(xm), kappa * EP(xp)
say("kappa x P' at x_-: %.9f (<1: %s), at x_+: %.9f (>1: %s)" % (float(km), km < 1, float(kp_), kp_ > 1))
# P' > 0 and kappa x P' increasing => max of x exp(-kappa P) lies in [x_-, x_+]; bound it
mxv = xp * expup(kappa * prices(xm)["P"])
rl2, ru2 = renc(Fr(782009, 10 ** 6))
say("max_x x exp(-kappa P(x)) <= %.12f ; r(0.782009) >= %.12f ; scalar test fails at 0.782009: %s" % (float(mxv), float(rl2), rl2 > mxv))
open(__file__.replace(".py", ".log"), "w").write("\n".join(out) + "\n")
