# Lemma A.2 exactly on cycles of m sites (O(4) model = SU(2) characters), random couplings up to 60.
# Z = sum_j (2j+1)^2 prod_e c_j(b_e),  c_j(b) = (2/b) I_{2j+1}(b)   (scaled by e^{-b})
from math import exp, pi, cos, log
import random
def bessel_scaled(b, nmax):
    # e^{-b} I_n(b), n = 0..nmax by downward recurrence
    N = nmax + 30 + int(3 * b ** 0.5 * 4) + int(b)
    a = [0.0] * (N + 2); a[N] = 1e-300; a[N + 1] = 0.0
    for n in range(N, 0, -1):
        a[n - 1] = a[n + 1] + 2 * n / b * a[n]
        if a[n - 1] > 1e250:
            for i in range(n - 1, N + 2): a[i] *= 1e-250
    s = a[0] + 2 * sum(a[1:])          # e^b = I_0 + 2 sum I_n
    return [x / s for x in a[:nmax + 1]]
J2 = 120   # 2j up to J2
def coeffs(b):
    I = bessel_scaled(b, J2 + 4)
    c = [2 / b * I[k + 1] for k in range(J2 + 1)]
    # d/db of (2/b) I_{k+1}(b) e^{-b} * e^{b} : derivative of c_j(b)=int e^{b x} chi/(2j+1): use I' = (I_{n-1}+I_{n+1})/2
    dc = [2 / b * (I[k] + I[k + 2]) / 2 - 2 / b ** 2 * I[k + 1] for k in range(J2 + 1)]
    return c, dc
def prod(ls, k):
    p = 1.0
    for l in ls: p *= l[k]
    return p
random.seed(5)
nviol = 0; cases = 0; worst12 = 0; worst4 = 0; mincov = 1e9; ctrl = 0
for trial in range(400):
    m = random.choice([3, 4, 5, 6, 8])
    bs = [random.choice([0.1, 1, 3, 10, 60]) * (0.05 + random.random()) for _ in range(m)]
    cs = [coeffs(b) for b in bs]
    Z = sum((k + 1) ** 2 * prod([c for c, _ in cs], k) for k in range(J2 + 1))
    def G(x, u):
        if x == u: return 0.25
        x, u = min(x, u), max(x, u)
        A = [cs[i][0] for i in range(x, u)]; B = [cs[i][0] for i in range(u, m)] + [cs[i][0] for i in range(0, x)]
        s = 0.0
        for k in range(J2):
            a, a1, b0, b1 = prod(A, k), prod(A, k + 1), prod(B, k), prod(B, k + 1)
            s += (k + 1) * (k + 2) * (a * b1 + a1 * b0)
        return 0.25 * 0.5 * s / Z
    def E1(i): return sum((k + 1) ** 2 * cs[i][1][k] * prod([cs[l][0] for l in range(m) if l != i], k) for k in range(J2 + 1)) / Z
    e0 = E1(0)
    # consistency: <q0.q1> = 4 G(0,1)
    assert abs(e0 - 4 * G(0, 1)) < 1e-9, (e0, 4 * G(0, 1))
    for i in range(1, m):
        E2 = sum((k + 1) ** 2 * cs[0][1][k] * cs[i][1][k] * prod([cs[l][0] for l in range(m) if l not in (0, i)], k) for k in range(J2 + 1)) / Z
        cov = E2 - e0 * E1(i)
        u, v = i, (i + 1) % m
        for (x, y) in ((0, 1), (1, 0)):
            bd = G(x, u) + G(x, v)
            cases += 1
            mincov = min(mincov, cov)
            if not (-12 * bd - 1e-12 <= cov <= 4 * bd + 1e-12): nviol += 1
            worst4 = max(worst4, cov / (4 * bd)); worst12 = max(worst12, abs(cov) / (12 * bd))
            if cov > 0.15 * bd: ctrl += 1
print('cases', cases, 'violations', nviol, 'max cov/(4(G+G)) %.4f' % worst4, 'max |cov|/(12(G+G)) %.4f' % worst12, 'min cov %.2e' % mincov, 'control (constant 0.15 instead of 12) violations', ctrl)
