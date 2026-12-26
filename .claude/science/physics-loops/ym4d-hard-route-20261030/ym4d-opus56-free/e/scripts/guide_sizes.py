# GUIDE: box sizes (units 1/sqrt(sigma)) at which one-box criteria would hold for SU(2), in a dilute gas of strings and glueballs.
# Remembered input: glueballs 0++ 3.78, 2++ 5.45 (5 states), 0-+ 6.1, 0++* 6.0 ; string energy E = L sqrt(1 - 2pi/(3 L^2)) (two transverse directions, lowest level).
import math
def oneparticle(t, L):
    s = 0.0
    R = range(-6, 7)
    p2 = [(2 * math.pi / L) ** 2 * (a * a + b * b + c * c) for a in R for b in R for c in R]
    for m, g in ((3.78, 1), (5.45, 5), (6.1, 1), (6.0, 1)):
        s += g * sum(math.exp(-t * math.sqrt(m * m + q)) for q in p2)
    q2 = [(2 * math.pi / L) ** 2 * (a * a + b * b) for a in R for b in R]
    for mult, k in ((3, 1.0), (3, math.sqrt(2)), (1, math.sqrt(3))):
        l = k * L
        x = 1 - 2 * math.pi / (3 * l * l)
        if x <= 0:
            return 1e9
        E = l * math.sqrt(x)
        s += mult * sum(math.exp(-t * math.sqrt(E * E + q)) for q in q2)
    return s
def S(t, L):
    return math.expm1(min(50, oneparticle(t, L)))
def F(t, L):                       # excited part only
    return min(50, oneparticle(t, L))
crit = {
 '(E0) Phi(D), largest side 2D': (lambda D: 16 * F(D, D) - F(2 * D, 2 * D), 2.0, (0.01, 15 * (2 / 3) * math.log(2) / 16)),
 '(E3) fold (T;(2T)^3), side 2T': (lambda T: 2 * F(T, 2 * T) - F(2 * T, 2 * T), 2.0, (0.064, 0.166)),
 'S(d;(2d)^3), side 2d': (lambda d: S(d, 2 * d), 2.0, (0.0275, 0.0890)),
 'S(2d;(3d)^3), side 3d': (lambda d: S(2 * d, 3 * d), 3.0, (0.0086, 0.0300)),
 'S(d;(3d)^3), side 3d': (lambda d: S(d, 3 * d), 3.0, (0.092, 0.371)),
 'S(d;(4d)^3), side 4d': (lambda d: S(d, 4 * d), 4.0, (0.165, 1.0)),
}
for name, (f, k, th) in crit.items():
    out = []
    for c in th:
        lo, hi = 0.75, 8.0
        lo = 1.5 / k
        for _ in range(60):
            m = (lo + hi) / 2
            if f(m) > c:
                lo = m
            else:
                hi = m
        out.append(hi * k)
    print('%-34s now %.2f   best possible %.2f' % (name, out[0], out[1]))
