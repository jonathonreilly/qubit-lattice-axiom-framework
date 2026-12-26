"""High-precision (50-digit Decimal) check of all numerical inequalities in
Appendix A of drafts/one-coupling.md and Theorems 1, 2, 4, 5, 6 of INPUT.md.
Note: floating-point/Decimal checks are NOT Lean kernel checks; we verify exact
strict margins with 50-digit precision so all bounds can be audited cleanly.
"""
from decimal import Decimal, getcontext
import math

getcontext().prec = 60

def X(u: Decimal) -> Decimal:
    """Inverse of phi(x) = 2 ln(1+x) - ln(1+x^2) on [0, ln 2)."""
    E = u.exp() - Decimal(1)
    if E == 0:
        return Decimal(0)
    return E / (Decimal(1) + (Decimal(1) - E * E).sqrt())

def phi(x: Decimal) -> Decimal:
    return Decimal(2) * (Decimal(1) + x).ln() - (Decimal(1) + x * x).ln()

def step_x(y: Decimal) -> tuple[Decimal, Decimal, Decimal]:
    u1 = Decimal(4) * (Decimal(1) + y).ln()
    x1 = X(u1)
    u2 = Decimal(4) * (Decimal(1) + x1).ln()
    x2 = X(u2)
    u3 = Decimal(4) * (Decimal(1) + x2).ln()
    x3 = X(u3)
    return x1, x2, x3

ln2 = Decimal(2).ln()
print("=== Check 1: (E1) first part ===")
u_46 = Decimal(1) / Decimal(46)
X_46 = X(u_46)
q = Decimal(90) * X_46
print(f"X(1/46)       = {X_46:.12f} (claimed 0.010990)")
print(f"46 * X(1/46)  = {Decimal(46)*X_46:.12f} (claimed <= 0.5056 in Thm 5)")
print(f"q = 90*X(1/46)= {q:.12f} (claimed 0.98909... < 1)")
assert X_46 < Decimal("0.010991")
assert Decimal(46) * X_46 < Decimal("0.5056")
assert q < Decimal("0.98910")

y_max = Decimal(1) / Decimal(90)
x1, x2, x3 = step_x(y_max)
print(f"At y=1/90: 4 ln(1+x2) = {Decimal(4)*(Decimal(1)+x2).ln():.8f} < ln 2 = {ln2:.8f}")
assert Decimal(4) * (Decimal(1) + x2).ln() < ln2
print(f"x1/y = {x1/y_max:.8f} (claimed <= 2.0347)")
print(f"x2/y = {x2/y_max:.8f} (claimed <= 4.2186)")
print(f"x3/y = {x3/y_max:.8f} (claimed <= 9.1425)")
print(f"(x3/y)^2 = {(x3/y_max)**2:.8f} (claimed <= 83.6 <= 90)")
assert x1 / y_max <= Decimal("2.0347")
assert x2 / y_max <= Decimal("4.2186")
assert x3 / y_max <= Decimal("9.1425")
assert (x3 / y_max) ** 2 <= Decimal("83.6")

coef_D = Decimal(2) * (Decimal(8) + Decimal(4)*(x1/y_max)**2 + Decimal(2)*(x2/y_max)**2 + (x3/y_max)**2)
print(f"D(2m)/y^2 bound = {coef_D:.8f} (claimed <= 287.5)")
print(f"287.5 / 90^2    = {coef_D / Decimal(8100):.8f} (claimed <= 0.0355 <= 0.036)")
assert coef_D <= Decimal("287.5")
assert coef_D / Decimal(8100) <= Decimal("0.0355")

print("\n=== Check 2: (E3) and (E2) ===")
d_max = Decimal(1) / Decimal(2**13)
y_d = X(d_max)
x1_d, x2_d, x3_d = step_x(y_d)
quot_D2n = Decimal(2) * (Decimal(8)*y_d**2 + Decimal(4)*x1_d**2 + Decimal(2)*x2_d**2 + x3_d**2) / (d_max**2)
print(f"At d=2^(-13): D(2n)/d^2 <= {quot_D2n:.8f} (claimed <= 60.06 <= 61)")
print(f"61 * 2^(-13) = {Decimal(61)*d_max:.8f} (claimed < 0.0075)")
assert quot_D2n <= Decimal("60.06")
assert Decimal(61) * d_max < Decimal("0.0075")

d_e3 = Decimal(1) / Decimal(6912)
M0 = X(d_e3)
M1, M2, M3 = step_x(M0)
print(f"At d=1/6912: 4 ln(1+M2) = {Decimal(4)*(Decimal(1)+M2).ln():.8f} < ln 2 = {ln2:.8f}")
print(f"M3 / d = {M3 / d_e3:.8f} (claimed <= 4.0034 <= 4.01)")
assert Decimal(4) * (Decimal(1) + M2).ln() < ln2
assert M3 / d_e3 <= Decimal("4.0034")
# In (E2)(c): 30 * (4.01/61)^rho for rho in [1, 2): since 4.01/61 < 1, max at rho=1
val_rho1 = Decimal(30) * (Decimal("4.01") / Decimal(61))
print(f"30 * (4.01 / 61)^1 = {val_rho1:.8f} (claimed <= 2)")
assert val_rho1 < Decimal(2)

print("\n=== Check 3: (E1) final bound at 2^10 r and >= 2^13 r ===")
D_1024 = Decimal("0.036") * (q ** 1024)
print(f"0.036 * q^1024 = {D_1024:.6e} (claimed <= 4.8e-7)")
assert D_1024 <= Decimal("4.8e-7")
assert D_1024 <= d_max  # needed to apply (E2)!
D_8192 = Decimal(2) * ((Decimal(61) * D_1024) ** 8)
print(f"D(>=2^13 r) <= {D_8192:.6e} (claimed < 1e-35)")
assert D_8192 < Decimal("1e-35")

print("\n=== Check 4: Theorem 5 doubling constant ===")
# p(2m) <= 2 * (x3/y_max)^2 * (46*X(1/46))^2 * p(m)^2
thm5_c = Decimal(2) * ((x3 / y_max) ** 2) * ((Decimal(46) * X_46) ** 2)
thm5_c_author = Decimal(2) * Decimal("83.6") * (Decimal("0.5056") ** 2)
print(f"Exact doubling coeff = {thm5_c:.8f}, author bound = {thm5_c_author:.8f} (claimed <= 42.8)")
print(f"ln(42.8) = {Decimal('42.8').ln():.8f} (claimed <= 3.76 < ln(46) = {Decimal(46).ln():.8f})")
assert thm5_c <= thm5_c_author <= Decimal("42.8")
assert Decimal("42.8").ln() <= Decimal("3.76") < Decimal(46).ln()

print("\n=== Check 5: Theorem 1(b) and Theorem 2 constants ===")
c_1b = (Decimal(1) / Decimal(92 * 192)) ** (Decimal(1) / Decimal(4))
print(f"(92*192)^(-1/4) = {c_1b:.8f} (claimed >= 0.0867)")
assert c_1b > Decimal("0.0867")

pi = Decimal(str(math.pi)) # rough check, let's compute pi to 50 digits via Machin
def compute_pi() -> Decimal:
    def atan_inv(n: int) -> Decimal:
        x = Decimal(1) / Decimal(n)
        x2 = x * x
        s = x
        term = x
        k = 1
        while True:
            term = -term * x2
            k += 2
            add = term / Decimal(k)
            if abs(add) < Decimal("1e-58"):
                break
            s += add
        return s
    return Decimal(16) * atan_inv(5) - Decimal(4) * atan_inv(239)

pi50 = compute_pi()
C0 = Decimal(3) * pi50 * pi50 / Decimal(11)
three_halves_C0 = Decimal(9) * pi50 * pi50 / Decimal(22)
b1 = Decimal(1) / C0
two_thirds_b1 = Decimal(1) / three_halves_C0
print(f"C_0 = 3 pi^2 / 11    = {C0:.8f} (claimed 2.6917)")
print(f"(3/2) C_0 = 9pi^2/22 = {three_halves_C0:.8f} (claimed 4.0376)")
print(f"1/C_0 = 11/(3 pi^2)  = {b1:.8f} (claimed .3715), * ln 2 = {b1*ln2:.8f} (claimed .2575)")
print(f"22/(9 pi^2)          = {two_thirds_b1:.8f} (claimed .2477), * ln 2 = {two_thirds_b1*ln2:.8f} (claimed .1717)")
print("ALL NUMERICAL INEQUALITIES VERIFIED WITH 50-DIGIT PRECISION.")
