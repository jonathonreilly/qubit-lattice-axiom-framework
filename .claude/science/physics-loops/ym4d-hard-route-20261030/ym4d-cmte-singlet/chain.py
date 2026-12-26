"""Row 2209: isolated cell chain, exact rational interval arithmetic.

Spins are stored as n = 2j. All weights normalized by c_0(s)^{#faces}.
Z(k; ea, eb) = sum_{n_1..n_k} ea(n_1) prod_i a_{n_i}^4 prod_{i<k} K(n_i,n_{i+1}) eb(n_k)
K(n,n') = sum_m N(n,m,n') d_m a_m,  N = 1 iff |n-n'| <= m <= n+n' and n+m+n' even.
ea(n) = d_n a_n (plain face) or d_n ahat_n (face with insertion chi_{1/2}/2):
d_n ahat_n = (d_{n-1} a_{n-1} + d_{n+1} a_{n+1})/2 (first term absent at n = 0).
Outward rounding to multiples of 2^-P keeps every interval rigorous.
Run: python3 -I chain.py
"""
from fractions import Fraction as F
from math import floor, ceil, factorial
import sys

P = 300
SC = 2 ** P


def rd(x):
    return F(floor(x * SC), SC)


def ru(x):
    return F(ceil(x * SC), SC)


class I:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        if hi is None:
            hi = lo
        self.lo, self.hi = rd(F(lo)), ru(F(hi))
        assert self.lo <= self.hi

    def __add__(s, o):
        o = o if isinstance(o, I) else I(o)
        return I(s.lo + o.lo, s.hi + o.hi)

    __radd__ = __add__

    def __sub__(s, o):
        o = o if isinstance(o, I) else I(o)
        return I(s.lo - o.hi, s.hi - o.lo)

    def __mul__(s, o):
        o = o if isinstance(o, I) else I(o)
        c = [s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi]
        return I(min(c), max(c))

    __rmul__ = __mul__

    def __truediv__(s, o):
        o = o if isinstance(o, I) else I(o)
        assert o.lo > 0 or o.hi < 0
        return s * I(1 / o.hi, 1 / o.lo) if o.lo > 0 else s * I(1 / o.hi, 1 / o.lo)

    def __repr__(s):
        return "[%.12e, %.12e]" % (float(s.lo), float(s.hi))


def besselI(n, s, K=40):
    """I_n(s), s > 0 rational: partial sum of K terms + geometric tail bound."""
    x = (s / 2) ** 2
    term = (s / 2) ** n / factorial(n)
    tot = F(0)
    for k in range(K):
        tot += term
        term = term * x / ((k + 1) * (k + 1 + n))
    rho = x / ((K + 1) * (K + 1 + n))
    assert rho < 1
    return I(tot, tot + term / (1 - rho))


def exp_up(x, M=60):
    """rigorous interval for e^x, 0 <= x < M+1"""
    t, tot = F(1), F(0)
    for k in range(M):
        tot += t
        t = t * x / (k + 1)
    return I(tot, tot + t / (1 - x / (M + 1)))


def setup(s, NMAX):
    I1 = besselI(1, s)
    a = [I(1)] + [besselI(n + 1, s) / I1 for n in range(1, 2 * NMAX + 2)]
    d = [n + 1 for n in range(2 * NMAX + 2)]
    return a, d, I1


def kernel(a, d, NMAX):
    K = [[I(0) for _ in range(NMAX + 1)] for _ in range(NMAX + 1)]
    for n in range(NMAX + 1):
        for n2 in range(NMAX + 1):
            acc = I(0)
            for m in range(abs(n - n2), n + n2 + 1):
                if (n + m + n2) % 2 == 0:
                    acc = acc + d[m] * a[m]
            K[n][n2] = acc
    return K


def tail_bound(s, NMAX, k, I1):
    """Upper bound on the omitted configurations (some n_i > NMAX) and on the
    omitted wall labels m > NMAX+1, for a chain of k cells, any insertions."""
    # a_n <= (s/2)^{n} e^{s^2/4} / (n+1)! / (I_1/(s/2)) ; we use I_1 >= s/2.
    E = exp_up(s * s / 4).hi
    def a_up(n):
        return (s / 2) ** n * E / factorial(n + 1) if n > 0 else F(1)
    def v(n):  # site bound: max(1, d_n a_{n-1})^2 a_n^4
        if n == 0:
            return F(1)
        return max(F(1), (n + 1) * a_up(n - 1)) ** 2 * a_up(n) ** 4
    V = sum(v(n) for n in range(0, NMAX + 1))
    tail = F(0)
    n = NMAX + 1
    while True:
        tv = v(n)
        tail += tv
        n += 1
        if tv < F(1, 10 ** 120):
            assert v(n) <= tv / 2 and v(n + 1) <= v(n) / 2
            break
    # remaining terms decrease faster than geometric ratio 1/2 here; double it
    tail = 2 * tail
    kappa = s * exp_up(s).hi / (2 * I1.lo)  # K(n,n') <= sum_m d_m^2 a_m = s e^s / (2 I_1)
    Vfull = V + tail
    return k * kappa ** max(k - 1, 0) * Vfull ** (k - 1) * tail


def chainZ(k, ea, eb, a, d, K, NMAX):
    a4 = [a[n] * a[n] * a[n] * a[n] for n in range(NMAX + 1)]
    vec = [ea[n] * a4[n] for n in range(NMAX + 1)]
    for _ in range(k - 1):
        new = []
        for n2 in range(NMAX + 1):
            acc = I(0)
            for n in range(NMAX + 1):
                acc = acc + vec[n] * K[n][n2]
            new.append(acc * a4[n2])
        vec = new
    tot = I(0)
    for n in range(NMAX + 1):
        tot = tot + vec[n] * eb[n]
    return tot


def run(s, NMAX=16, kmax=3, out=sys.stdout):
    a, d, I1 = setup(s, NMAX)
    K = kernel(a, d, NMAX)
    plain = [d[n] * a[n] for n in range(NMAX + 1)]
    ins = []
    for n in range(NMAX + 1):
        v = d[n + 1] * a[n + 1]
        if n > 0:
            v = v + d[n - 1] * a[n - 1]
        ins.append(v * F(1, 2))
    res = {}
    for k in range(1, kmax + 1):
        tb = tail_bound(s, NMAX, k, I1)
        widen = lambda x: I(x.lo, x.hi + tb)
        Z = widen(chainZ(k, plain, plain, a, d, K, NMAX))
        Za = widen(chainZ(k, ins, plain, a, d, K, NMAX))
        Zb = widen(chainZ(k, plain, ins, a, d, K, NMAX))
        Zab = widen(chainZ(k, ins, ins, a, d, K, NMAX))
        c = Zab / Z - (Za * Zb) / (Z * Z)
        res[k] = c
        print("s=%s k=%d tail<=%.2e  <P_a>=%r  c_k=%r" % (s, k, float(tb), Za / Z, c), file=out)
    t = a[1]
    print("s=%s t=a_1/2=%r a_1=%r  1+3a_1=%r  singlet=1/(1+3a_1)=%r" % (s, t, a[2], 1 + 3 * a[2], I(1) / (1 + 3 * a[2])), file=out)
    th1 = res[2] / res[1]
    th2 = res[3] / res[2] if kmax >= 3 else None
    print("s=%s theta1=c2/c1=%r theta2=c3/c2=%r  t^4=%r" % (s, th1, th2, t * t * t * t), file=out)
    return a, res


if __name__ == "__main__":
    for s in [F(1, 5), F(2, 5), F(3, 5), F(4, 5), F(6, 5), F(2), F(12, 5)]:
        run(s)
        sys.stdout.flush()
