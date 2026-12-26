"""Numerical sanity checks for the referee report H6 (curl-floor.md).
Run: python3 -I work/attack2/h6/sanity.py
Pure standard library. Nothing here is a proof; it only tests formulas used in the hand check.
"""
import math, random, cmath

random.seed(20261223)

# ---------------------------------------------------------------- Step 0
NULL = [(1, 1, 0, 0), (1, -1, 0, 0), (1, 0, 1, 0), (1, 0, -1, 0), (1, 0, 0, 1), (1, 0, 0, -1)]


def step0(c=1e-3, trials=4000):
    worst_box = 0.0
    dmin, dmax = 9.9, -9.9
    err_i = 0.0
    err_sum = 0.0
    cmax = 0.0
    for _ in range(trials):
        b = 1.0
        y = b * 10 ** random.uniform(0, 4)
        tau = random.uniform(-6 * y, 6 * y)
        # |X| <= 6y
        while True:
            X = [random.uniform(-6 * y, 6 * y) for _ in range(3)]
            if math.sqrt(sum(q * q for q in X)) <= 6 * y:
                break
        Y = y / 6
        A = []
        for i in range(3):
            A += [tau / 6 + X[i] / 2, tau / 6 - X[i] / 2]
        # identity sum (A_n + iY) n = (tau + i y, X)
        S = [sum((A[k] + 1j * Y) * NULL[k][m] for k in range(6)) for m in range(4)]
        err_sum = max(err_sum, abs(S[0] - (tau + 1j * y)) / y, *(abs(S[i + 1] - X[i]) / y for i in range(3)))
        s = [random.uniform(-c * b, c * b) for _ in range(6)]
        cn = [(A[k] - s[k]) / Y for k in range(6)]
        cmax = max(cmax, max(abs(q) for q in cn))
        f = lambda k, z: s[k] + Y * (1 + cn[k] ** 2) * z / (1 + cn[k] * z)
        err_i = max(err_i, max(abs(f(k, 1j) - (A[k] + 1j * Y)) / Y for k in range(6)))
        z = random.choice([-1, 1]) * random.random() * c * b / y
        pt = [sum(f(k, z) * NULL[k][m] for k in range(6)) for m in range(4)]
        worst_box = max(worst_box, abs(pt[0]), math.sqrt(sum(q * q for q in pt[1:])))
        # derivative with respect to s_n at fixed z (A_n fixed)
        for k in range(6):
            h = 1e-6 * c
            def g(sv):
                cc = (A[k] - sv) / Y
                return sv + Y * (1 + cc * cc) * z / (1 + cc * z)
            d = 1 - z * (2 * cn[k] * (1 + cn[k] * z) - z * (1 + cn[k] ** 2)) / (1 + cn[k] * z) ** 2
            dmin, dmax = min(dmin, d), max(dmax, d)
    det = 0
    # four of the null vectors, n = (1,e1),(1,-e1),(1,e2),(1,e3)
    M = [NULL[0], NULL[1], NULL[2], NULL[4]]
    def deter(m):
        if len(m) == 1:
            return m[0][0]
        return sum((-1) ** j * m[0][j] * deter([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))
    det = deter([list(r) for r in M])
    print("Step 0: c=%g  max|c_n|=%.2f  identity errors %.1e %.1e  worst box coordinate (units of b) %.3f" % (c, cmax, err_sum, err_i, worst_box))
    print("        d f_n/d s_n between %.4f and %.4f ; determinant of four null vectors %s" % (dmin, dmax, det))


# ---------------------------------------------------------------- Step 5 identities
def step5():
    worst = 0
    for _ in range(200):
        N = 80
        # random increasing w on dyadic points, polynomial growth
        inc = [random.uniform(0, 12) for _ in range(N + 1)]
        lw = [0.0]
        for q in inc:
            lw.append(lw[-1] + q)
        z = [5 * j * math.log(2) - lw[j] for j in range(N + 2)]
        Z = lambda i: sum(2.0 ** (-j - 1) * z[i + j] for j in range(N + 1 - i))
        B = 1 + sum(2.0 ** (-j) * (lw[j + 1] - lw[0]) for j in range(N))
        e1 = abs(Z(0) - (z[0] + Z(1)) / 2)
        e2 = abs(B - (1 + 20 * math.log(2) + 2 * (z[0] - Z(1))))
        worst = max(worst, e1, e2)
    print("Step 5: identities Z=(z+Z2)/2 and B=1+20log2+2(z-Z2): largest error %.1e" % worst)


# ---------------------------------------------------------------- Step 6 sums
def step6():
    m = 0
    for k in range(0, 4000):
        lt = 10 ** (k / 100.0) - 1  # log t
        L = 1 + math.log(1 + lt)
        J = math.ceil(2 * math.log2(1 + lt))
        m = max(m, (J + 1) / L)
    print("Step 6: sup (J+1)/L = %.4f (text needs <= 5)" % m)


# ---------------------------------------------------------------- spectral form of w and y, exponent -2
def quad(f, a, b, n=400):
    # Gauss-Legendre free composite Simpson
    if b <= a:
        return 0.0
    n += n % 2
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(a + i * h)
    return s * h / 3


def w2(v, atoms):
    # w(v)^2 = (1/3) sum rho_i s_i int_{E_k<=v} |k|^4 d^3k/(2E_k)
    tot = 0
    for s, r in atoms:
        if s < v * v:
            K = math.sqrt(v * v - s)
            tot += r * s * quad(lambda k: 2 * math.pi * k ** 6 / math.sqrt(s + k * k) if k > 0 else 0.0, 0, K)
    return tot / 3


def y2(t, atoms):
    tot = 0
    for s, r in atoms:
        m = math.sqrt(s)
        tot += r * s * quad(lambda k: 2 * math.pi * k ** 6 / math.sqrt(s + k * k) * math.exp(-2 * t * math.sqrt(s + k * k)) if k > 0 else 0.0, 0, 30 / t, 1500)
    return t ** 10 * tot / 3


def exponent():
    lo_w, lo_y, comb = 0.0, 9e9, 0.0
    for _ in range(60):
        n = random.randint(1, 5)
        atoms = [(10 ** random.uniform(-4, 2), 10 ** random.uniform(-3, 3)) for _ in range(n)]
        v = 10 ** random.uniform(-2, 1.2)
        N = sum(r * s for s, r in atoms if s <= v * v)
        if N == 0:
            continue
        a = w2(v, atoms)
        lo_w = max(lo_w, a / (math.pi / 9 * v ** 6 * N))
        x = 10 ** random.uniform(-3, 0)  # x = v t <= 1
        t = x / v
        yy = y2(t, atoms)
        lo_y = min(lo_y, yy / (t ** 4 * N))
        comb = max(comb, (a / v ** 10) / (yy * x ** -4))
    print("Exponent: w^2/((pi/9) v^6 N) <= %.3f ; min y^2/(t^4 N) = %.3f ; max (w^2/v^10)/(y^2 (vt)^-4) = %.3f" % (lo_w, lo_y, comb))


# ---------------------------------------------------------------- free massive scalar near threshold
def massive():
    # model two-particle spin-two density rho(ds) = (s-4)^{5/2} s^{-1/2} ds  (mass 1), leading threshold power
    def W2(v):
        # substitution s = 4 + u^2
        U = math.sqrt(max(v * v - 4, 0))
        def inner(u):
            s = 4 + u * u
            K = math.sqrt(max(v * v - s, 0))
            return 2 * u * u ** 5 / math.sqrt(s) * s * quad(lambda k: 2 * math.pi * k ** 6 / math.sqrt(s + k * k) if k > 0 else 0.0, 0, K, 60) / 3
        return quad(inner, 0, U, 160)
    print("Massive pair (m=1, threshold 2): delta, z=log(v^5/w)-const, B")
    ref = 0.5 * math.log(W2(64.0)) - 5 * math.log(64.0)
    for d in (1.0, 0.1, 0.01, 0.001):
        v = 2 + d
        lw = 0.5 * math.log(W2(v))
        z = 5 * math.log(v) - lw + ref
        B = 1
        for j in range(0, 14):
            B += 2.0 ** (-j) * (0.5 * math.log(W2(2 ** (j + 1) * v)) - lw)
        print("   %.3f  z=%.2f  B=%.2f   z/(B/2)=%.2f" % (d, z, B, z / (B / 2)))


if __name__ == "__main__":
    step0()
    step5()
    step6()
    exponent()
    massive()
