"""Torus data of a massless Weyl fermion, antiperiodic in all four directions (floating point).

Two independent evaluations of F*(T; L1, L2, L3) = log Z with the bulk removed:
 A  position space (theta functions):  F* = (V/pi^2) int_0^inf s^-3 [1 - prod_i theta4(exp(-L_i^2/s))] ds
 B  trace form: F* = -T E0 + 2 sum_k log(1 + exp(-T w_k)),  w_k = 2 pi |((k_i+1/2)/L_i)|,
    with E0 the regularised vacuum energy, taken from A in the limit of large T is NOT used;
    instead E0 is computed from its own image sum
        E0 = -(4 V3/ (2 pi^2)) sum_{n != 0} (-1)^{|n|} * (-1) / |nL|^4   (see text), conditionally summed
    through the same theta representation in three dimensions.
The check is that A and B agree, and that the symmetric torus gives (2/3) log 2.
"""
import math


def theta4(x):
    """theta4(exp(-x)) = sum_w (-1)^w exp(-x w^2), stable for every x > 0."""
    if x > 1.0:
        s, w = 1.0, 1
        while True:
            t = 2 * math.exp(-x * w * w)
            if t < 1e-18:
                return s
            s += -t if w % 2 else t
            w += 1
    # Poisson: sqrt(pi/x) sum_k exp(-pi^2 (k+1/2)^2 / x)
    s, k = 0.0, 0
    pref = math.sqrt(math.pi / x)
    while True:
        t = 2 * math.exp(-math.pi ** 2 * (k + 0.5) ** 2 / x)
        s += t
        if t < 1e-18 * max(s, 1e-300) or t == 0.0:
            return pref * s
        k += 1


def integrate(f, a, b, n):
    """Composite Gauss-Legendre with 8 nodes on n panels."""
    xs = [0.1834346424956498, 0.5255324099163290, 0.7966664774136267, 0.9602898564975363]
    ws = [0.3626837833783620, 0.3137066458778873, 0.2223810344533745, 0.1012285362903763]
    h, tot = (b - a) / n, 0.0
    for i in range(n):
        m = a + (i + 0.5) * h
        for x, w in zip(xs, ws):
            tot += w * (f(m - x * h / 2) + f(m + x * h / 2))
    return tot * h / 2


def F_position(L):
    """Substitute s = exp(u): s^-3 ds = exp(-2u) du."""
    V = math.prod(L)
    def g(u):
        s = math.exp(u)
        p = math.prod(theta4(l * l / s) for l in L)
        return math.exp(-2 * u) * (1.0 - p)
    m = math.log(max(L)) * 2
    return V / math.pi ** 2 * integrate(g, 2 * math.log(min(L)) - 5.0, m + 22.0, 900)


def E0_density_times_V(B):
    """Vacuum energy of the 3-box: lim_{T->inf} -F*/T = -(V3/pi^2) int s^-3 sqrt(pi s)/... :
    for T -> inf, theta4(exp(-T^2/s)) T -> T for s << T^2, so
        -E0 = (V3/pi^2) int_0^inf s^-3 [1 - prod_3 theta4(exp(-L_i^2/s))] ds   (converges at large s: 1/s^3)."""
    V = math.prod(B)
    def g(u):
        s = math.exp(u)
        p = math.prod(theta4(l * l / s) for l in B)
        return math.exp(-2 * u) * (1.0 - p)
    return -V / math.pi ** 2 * integrate(g, 2 * math.log(min(B)) - 5.0, 2 * math.log(max(B)) + 22.0, 900)


def log1pS(T, B, kmax=None):
    kmax = kmax or int(max(B) / T * 8) + 6
    tot = 0.0
    r = range(-kmax, kmax)
    for i in r:
        for j in r:
            for k in r:
                w = 2 * math.pi * math.sqrt(((i + .5) / B[0]) ** 2 + ((j + .5) / B[1]) ** 2 + ((k + .5) / B[2]) ** 2)
                tot += 2 * math.log1p(math.exp(-T * w))
    return tot


def F_trace(T, B):
    return -T * E0_density_times_V(B) + log1pS(T, B)


log2 = math.log(2)
F1 = F_position((1, 1, 1, 1))
print("symmetric torus: A = %.10f   B = %.10f   (2/3) log 2 = %.10f" % (F1, F_trace(1, (1, 1, 1)), 2 * log2 / 3))
for T, B in [((2), (3, 3, 3)), (1, (2, 2, 2)), (1.3, (1, 2, 1.5))]:
    print("T=%s B=%s: A = %.8f  B = %.8f" % (T, B, F_position((T,) + tuple(B)), F_trace(T, B)))
print("symmetry (sides permuted): %.8f %.8f" % (F_position((1, 2, 1.5, 1.3)), F_position((1.3, 1, 1.5, 2))))

S = lambda T, B: math.expm1(log1pS(T, B))
F12 = F_position((1, 2, 2, 2))
F23 = F_position((2, 3, 3, 3))
rows = [
    ("E0  16F(D^4)-F((2D)^4)        <= 1/100", 15 * F1, 15 * log2),
    ("E1  2F(D,(2D)^3)-F((2D)^4)    <= 1/100", 2 * F12 - F1, log2),
    ("E2  S(M;(2M)^3)               <= 1/50 ", S(1, (2, 2, 2)), 1.0),
    ("E3  2F(T,(2T)^3)-F((2T)^4)    <= 1/18 ", 2 * F12 - F1, log2),
    ("E4  1.5F(2u,(3u)^3)-F((3u)^4) <= 1/120", 1.5 * F23 - F1, 0.5 * log2),
    ("    S(b;b^3)                           ", S(1, (1, 1, 1)), 1.0),
]
print("%-40s %12s %12s" % ("criterion", "Weyl datum", "two phases"))
for name, a, b in rows:
    print("%-40s %12.5f %12.5f" % (name, a, b))
for r in (1.0, 1.2, 1.4, 1.5, 1.6, 2.0):
    print("S(a;(ra)^3), r=%.1f: Weyl %.4f" % (r, S(1, (r, r, r))))
