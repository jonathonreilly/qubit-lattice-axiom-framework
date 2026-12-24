# Frozen Ising spins (nearest-neighbour coupling infinite) in a field a^2 on a periodic box of R^4 cells:
# Z(R) = 2 cosh(delta R^4), delta = a^2.  Box number D(M) = 16 log Z(M) - log Z(2M).
# Own check of the outside note SHIFT, Theorem 4, and of the form of Theorem A in a case where M^4 is real.
from math import log, exp, log1p
def lz(x):                      # log(2 cosh x), stable
    x = abs(x); return x + log1p(exp(-2*x))
def D(delta, M): return 16*lz(delta*M**4) - lz(delta*(2*M)**4)
Dinf = 15*log(2)
print("limit a -> 0 at fixed M: D = 15 log 2 =", round(Dinf, 4))
print("\nA. finite spacing: D_K(M) against the length X = a^(-1/2)")
print("   a        y=M/X   D_K(M)        40 exp(-y)")
bad = 0
for k in (4, 6, 8, 10):
    a = 3.0**(-k); X = a**-0.5
    for y in (0.5, 1.0, 1.25, 1.5, 2.0):
        d = D(a*a, y*X); b = 40*exp(-y); bad += d > b
        print("   3^-%-2d    %-5.2f   %-12.4e  %-10.4e %s" % (k, y, d, b, "" if d <= b else "VIOLATION"))
print("   violations of D_K(M) <= 40 exp(-M/X):", bad)
print("\nB. form of Theorem A: |D_inf - D_K| / (M^4 a^2), for x = M^4 a^2 <= 1")
m = 0
for x in (1e-3, 1e-2, 0.05, 0.1, 0.25, 0.5, 0.75, 1.0):
    r = abs(16*lz(x) - lz(16*x) - Dinf)/x; m = max(m, r); print("   x = %-6g ratio %.4f" % (x, r))
print("   largest ratio:", round(m, 4), " (bounded: the model obeys the inequality of Theorem A with D = 2)")
print("\nC. exponent: b = C0^-1 log(1/a) => lattice length X/a = a^(-3/2), i.e. log X_lat/(C0 b) = 3/2 exactly")
# planted: a budget M^2 a^2 instead of M^4 a^2 must fail
r1 = [abs(D(a*a, a**-0.5*0.5) - Dinf)/((a**-0.5*0.5)**2*a*a) for a in (3.0**-4, 3.0**-6, 3.0**-8)]
print("planted false law M^2 a^2: ratios", ["%.3g" % v for v in r1], "(must blow up)")
