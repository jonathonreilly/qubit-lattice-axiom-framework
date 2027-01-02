# refI test A: the endpoint kernels (1278)-(1280), the tip vanishing, and the constant c_h of (1295).
# Standard library only. Run: python3 -I refI_A_kernels.py
import math, cmath

# ---------- Gauss-Legendre nodes ----------
def leggauss(n):
    xs, ws = [], []
    for i in range(n):
        x = math.cos(math.pi * (i + 0.75) / (n + 0.5))
        for _ in range(100):
            p0, p1 = 1.0, x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp
            x -= dx
            if abs(dx) < 1e-15:
                break
        xs.append(x); ws.append(2 / ((1 - x * x) * dp * dp))
    return xs, ws
GX, GW = leggauss(24)
def quad(f, a, b, m):
    h = (b - a) / m; s = 0
    for i in range(m):
        c = a + (i + 0.5) * h
        for x, w in zip(GX, GW):
            s += w * f(c + 0.5 * h * x)
    return s * 0.5 * h

# ---------- A1: direct integral vs arc formula ----------
def direct(n, k, s, v):
    # int_k^infty dz z^{-n-1} sin(z v - k^2 s / z); tail by two integrations by parts
    Z = max(400.0 * k, 60.0 / max(abs(v), 1e-3))
    f = lambda z: z ** (-n - 1) * math.sin(z * v - k * k * s / z)
    # geometric mesh, resolution refined by the phase
    tot = 0.0; a = k
    while a < Z:
        b = min(a * 1.25, Z)
        ph = abs(v) * (b - a) + abs(s) * k * k * (1 / a - 1 / b)
        tot += quad(f, a, b, 1 + int(ph / 6))
        a = b
    ph = Z * v - k * k * s / Z
    dph = v + k * k * s / Z ** 2
    if v != 0:
        tot += Z ** (-n - 1) * math.cos(ph) / dph
    return tot
def arc(n, k, s, v):
    t, x = s + v, s - v
    f = lambda th: cmath.exp(-1j * n * th - k * t * math.sin(th) - 1j * k * x * math.cos(th))
    return quad(f, 0.0, math.pi, 40) / (2 * k ** n)

print("A1: int_k^inf z^{-n-1} sin(zv - k^2 s/z) dz   versus   arc formula (1280)")
print("   forward quadrant s,v>=0, even n: must agree")
worst = 0
for n in (2, 4, 6):
    for (k, s, v) in ((1.0, 0.3, 0.7), (1.0, 2.0, 0.05), (1.0, 0.0, 1.3), (1.3, 5.0, 4.0), (0.8, 0.01, 0.02), (1.0, 7.0, 0.4)):
        d, a = direct(n, k, s, v), arc(n, k, s, v)
        worst = max(worst, abs(d - a))
        print("   n=%d k=%.1f s=%5.2f v=%5.2f direct=% .10f arc=% .10f%+.1ei" % (n, k, s, v, d, a.real, a.imag))
print("   worst difference: %.2e" % worst)
print("   odd n (the proof says evenness is needed): differences")
for n in (3, 5):
    d, a = direct(n, 1.0, 0.3, 0.7), arc(n, 1.0, 0.3, 0.7)
    print("   n=%d direct=% .8f arc=% .8f%+.6fi" % (n, d, a.real, a.imag))
print("   backward/spacelike side (s<0 or v<0), n=2: the formula must NOT be used there")
for (s, v) in ((-0.3, 0.7), (0.3, -0.7)):
    d, a = direct(2, 1.0, s, v), arc(2, 1.0, s, v)
    print("   s=%.1f v=%.1f direct=% .8f arc=% .8f" % (s, v, d, a.real))

# ---------- A2: smooth profile h, constant c_h ----------
def h(q):
    if q <= 1 or q >= 2: return 0.0
    y = 2 * q - 3
    return math.exp(-1.0 / (1 - y * y))
I_h = quad(lambda q: h(q) ** 2 / q, 1.0, 2.0, 60)
c_h = math.pi / 8 * I_h
print("A2: int h^2 dq/q = %.12f   c_h = (pi/8) * that = %.12f" % (I_h, c_h))

def J2(x):
    # Bessel J_2 by its integral representation (1/pi) int_0^pi cos(2 th - x sin th) dth, trapezoid
    N = 24 + int(1.3 * abs(x))
    s = 0.5 * (1.0 + math.cos(2 * math.pi))
    for i in range(1, N):
        th = math.pi * i / N
        s += math.cos(2 * th - x * math.sin(th))
    return s / N
# W_0(z) = -pi e^{-2 i alpha} w(|z|),  w(R) = int H_0(k^2) J_2(k R) dk/k = 1/2 int h(q)^2 J_2(sqrt q R) dq/q
QN = []
m = 24; hh = 1.0 / m
for i in range(m):
    c = 1 + (i + 0.5) * hh
    for x, w_ in zip(GX, GW):
        q = c + 0.5 * hh * x
        QN.append((q, w_ * 0.5 * hh * h(q) ** 2 / q))
def w(R):
    return 0.5 * sum(wt * J2(math.sqrt(q) * R) for q, wt in QN if wt > 1e-18)
# check W_0 against a direct two-dimensional Fourier integral (1293) at one point
def W0_direct(tau, x):
    tot = 0
    nk, nth = 200, 240
    for i in range(nk):
        k = 1 + (math.sqrt(2) - 1) * (i + 0.5) / nk
        H = h(k * k) ** 2
        if H == 0: continue
        s = 0
        for j in range(nth):
            th = 2 * math.pi * j / nth
            s += cmath.exp(-2j * th - 1j * k * (tau * math.sin(th) + x * math.cos(th)))
        tot += H * s * (2 * math.pi / nth) / k ** 2 * k
    return 0.5 * tot * (math.sqrt(2) - 1) / nk
tau, x = 1.1, 1.7
R = math.hypot(tau, x); al = math.atan2(tau, x)
print("A2: W_0(1.1,1.7): Fourier integral (1293) = %s ; Bessel form = %s" % (
    "%.8f%+.8fi" % (W0_direct(tau, x).real, W0_direct(tau, x).imag),
    "%.8f%+.8fi" % ((-math.pi * cmath.exp(-2j * al) * w(R)).real, (-math.pi * cmath.exp(-2j * al) * w(R)).imag)))
# full four-dimensional pairing: coefficient -z^2/(2 pi^2 rho^6) against W_0, cut at relative radius rho <= Lam
# = (1/(2 pi)) * int d^2z |z|^2 w(|z|) int d^2Y (|z|^2+Y^2)^{-3} [rho<=Lam]
def pairing(Lam, m=400):
    def f(R):
        if R == 0: return 0.0
        inner = math.pi / 2 * (R ** -4 - Lam ** -4)
        return 2 * math.pi * R * R * R * w(R) * inner / (2 * math.pi)
    return quad(f, 0.0, Lam, max(4, int(Lam / 2)))
print("A2: four-dimensional pairing with (1297), radial cut rho <= Lam  (limit must be c_h)")
for Lam in (5.0, 10.0, 20.0, 40.0, 80.0):
    p = pairing(Lam)
    print("   Lam=%6.1f  value=%.10f   value/c_h=%.8f" % (Lam, p, p / c_h))
print("A2: vanishing at the tip: w(R)/R^2 for small R (order n=2 zero):", ["%.6f" % (w(R) / R ** 2) for R in (0.4, 0.2, 0.1)])
