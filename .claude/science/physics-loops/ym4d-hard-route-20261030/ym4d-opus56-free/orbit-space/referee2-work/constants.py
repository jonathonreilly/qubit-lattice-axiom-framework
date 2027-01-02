# Referee check of all constants in Theorem 8, Remark 8.2, Corollary 2T'. Plain Python 3.
import math

pi = math.pi

# --- chi(0) and <phi^2> of the single site (particle in a box of width pi, kinetic (s/2)(-d^2), s = 1)
# matrix elements by direct quadrature (independent of the closed formula in the text)
def simpson(f, a, b, n):
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += f(a + i * h) * (4 if i % 2 else 2)
    return s * h / 3

def me(n):
    return simpson(lambda th: (2 / pi) * math.sin(n * th) * (th - pi / 2) * math.sin(th), 0.0, pi, 4000)

print("matrix elements <n|phi|1>: quadrature, closed formula -8n/(pi (n^2-1)^2) for even n")
for n in range(2, 8):
    cf = -8 * n / (pi * (n * n - 1) ** 2) if n % 2 == 0 else 0.0
    print("  n=%d  %.12f  %.12f" % (n, me(n), cf))

chi0_quad = sum(2 * me(n) ** 2 / (0.5 * (n * n - 1)) for n in range(2, 20))
chi0_cf = 256 / pi ** 2 * sum(n * n / (n * n - 1) ** 5 for n in range(2, 400, 2))
print("chi(0)*s: quadrature %.8f, closed form %.8f (text 0.42753)" % (chi0_quad, chi0_cf))
print("1/(2 chi0) = %.6f (text 1.169)   /3 = %.6f (text 0.389)" % (1 / (2 * chi0_cf), 1 / (6 * chi0_cf)))

phi2 = simpson(lambda th: (2 / pi) * (th - pi / 2) ** 2 * math.sin(th) ** 2, 0.0, pi, 4000)
print("<phi^2> at j=0: quadrature %.8f, pi^2/12-1/2 = %.8f, twice = %.8f (text 0.6449)" % (phi2, pi ** 2 / 12 - 0.5, 2 * phi2))

# --- I_D = int d^Dk/(2pi)^D eps^(-1/2), eps = 2 sum (1-cos k_i),  and G(0) = int 1/eps
# use 1/eps^a = 1/Gamma(a) int_0^oo t^(a-1) e^(-t eps) dt and  int dk/2pi e^(-2t(1-cos k)) = e^(-2t) I_0(2t)
def i0e(x):  # e^{-x} I_0(x)
    if x < 30:
        term = 1.0
        s = 1.0
        k = 1
        while True:
            term *= (x / 2) ** 2 / (k * k)
            s += term
            if term < 1e-17 * s:
                break
            k += 1
        return s * math.exp(-x)
    # asymptotic
    s = 1.0
    term = 1.0
    for k in range(1, 25):
        t2 = term * (2 * k - 1) ** 2 / (8 * k * x)
        if t2 > term:
            break
        term = t2
        s += term
        if term < 1e-17:
            break
    return s / math.sqrt(2 * pi * x)

def moment(D, a):
    # t = e^u ; int du e^{a u} (i0e(2 e^u))^D ; for large t tail analytically: (4 pi t)^(-D/2)
    f = lambda u: math.exp(a * u) * i0e(2 * math.exp(u)) ** D
    lo, hi = -80.0, 30.0
    val = simpson(f, lo, hi, 22000)
    # tail t > e^hi : int t^(a-1) (4 pi t)^(-D/2) dt = (4pi)^(-D/2) T^(a-D/2)/(D/2-a)
    T = math.exp(hi)
    val += (4 * pi) ** (-D / 2) * T ** (a - D / 2) / (D / 2 - a)
    # low part u < lo : f ~ e^{a u}
    val += math.exp(a * lo) / a
    return val / math.gamma(a)

for D in (2, 3, 4, 5):
    I = moment(D, 0.5)
    up = (I / 0.6449) ** 2
    lowb = 1.169 / D
    print("D=%d: I_D = %.6f  upper bound kappa_D <= %.6f (with 2<phi^2>: %.6f)  lower bound %.6f   lower<upper: %s"
          % (D, I, up, (I / (2 * phi2)) ** 2, lowb, lowb < up))

G3 = moment(3, 1.0)
print("G(0) for D=3: %.6f, 4 G(0) = %.6f (text 1.02), 2/3 = %.6f (text 0.66)" % (G3, 4 * G3, 2 / 3))
print("E u^2 at J=0 (semicircle law): %.8f" % simpson(lambda th: (2 / pi) * math.sin(th) ** 2 * math.cos(th) ** 2, 0, pi, 2000))

# direct lattice sums, as a cross check of I_3 and of the convergence of the Riemann sum used in step 4
for D, Ms in ((2, (32, 128, 512)), (3, (16, 32, 64))):
    for M in Ms:
        c = [2 * (1 - math.cos(2 * pi * i / M)) for i in range(M)]
        s = 0.0
        if D == 2:
            for a in c:
                for b in c:
                    e = a + b
                    if e > 0:
                        s += e ** -0.5
        else:
            for a in c:
                for b in c:
                    ab = a + b
                    for d in c:
                        e = ab + d
                        if e > 0:
                            s += e ** -0.5
        print("  Riemann sum D=%d M=%d: %.6f" % (D, M, s / M ** D))

print("64 log 16 = %.4f (text: 178 > 64 log 16)" % (64 * math.log(16)))
print("C_0 = 3 pi^2/11 = %.6f" % (3 * pi ** 2 / 11))
# two-level estimate of kappa_D from the known critical field of the transverse-field Ising model (h_c/J), rough guide
gap = 1.5
m2 = me(2) ** 2
for D, hc in ((2, 3.04438), (3, 5.15813)):
    print("guide: two-level truncation, D=%d: kappa ~ %.4f" % (D, (gap / 2) / hc / m2))
