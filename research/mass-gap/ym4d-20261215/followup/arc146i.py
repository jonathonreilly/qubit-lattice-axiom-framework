"""Finite controls for AR146i. Integer transfer contractions, decimal logs."""
import resource
import sys
from decimal import Decimal as Q, getcontext
from fractions import Fraction

getcontext().prec = 64
EPS = Q("1e-48")


def memory_check():
    used = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert used * (1 if sys.platform == "darwin" else 1024) < 1_900_000_000


def mul(a, b):
    return tuple(a[i] * b[j] + a[i+1] * b[2+j]
                 for i in (0, 2) for j in (0, 1))


def power(a, n):
    assert n >= 0
    z = (1, 0, 0, 1)
    while n:
        if n % 2:
            z = mul(z, a)
        n //= 2
        if n:
            a = mul(a, a)
    return z


def tr(a):
    return a[0] + a[3]


def parameters(s, b, d, w):
    a = d-w
    t = 2*(s-a)
    ell = 5*d//4+w
    p = 2*(s//(2*ell))
    v = (2*(s//b)-1)*b
    e = Fraction(p*t-s, p-1)
    assert b <= 2*a < s < t < e <= v
    # Compare the two piecewise linear weights at every possible knot.
    for x in (b, 2*a, (v+b)//2, s, e, v):
        wt = max(0, min(x-2*a, Fraction(p-1, p)*(e-x)))
        assert wt <= max(0, min(x-b, v-x))
    return v, p, ell


def case(r, s, b=4, d=40, w=2, num=33, den=32):
    memory_check()
    v, p, ell = parameters(s, b, d, w)
    a = d-w
    c = s-a
    t = 2*c
    u = 5*d//4
    g = s-p*ell
    h = (Q(num)/den).ln()

    def z(n):
        return tr(power(r, n))

    def f(n):
        return Q(z(n)).ln()

    def joint(x, y):
        weights = [i*j for i, j in zip(power(r, x), power(r, y))]
        assert sum(weights) == z(x+y)
        return [Q(i)/sum(weights) for i in weights]

    def divergence(x, y):
        return sum(i*(i/j).ln() for i, j in zip(x, y))

    def corr(period, gap):
        mass = joint(gap, period-gap)
        return mass[0] + mass[3] - mass[1] - mass[2]

    def moment(period, gap, n, m):
        x = corr(period, gap)
        return (((1+x)*n/m + (1-x)*m/n)/2).ln()

    common = joint(a, c)
    info = divergence(common, joint(c, c))
    other = divergence(common, joint(a, a))
    assert min(info, other) >= -EPS
    assert abs(info + other - (f(2*a) + f(t) - 2*f(s))) < EPS
    near = corr(s, d)
    remote = moment(t, c-w, num, den)
    short = moment(t, u, num, den)
    assert h*near <= info + remote + EPS
    assert remote <= short + EPS
    # Negative h has the opposite direction for this spin pair.
    assert moment(t, c-w, den, num) > moment(t, u, den, num)
    # Direct path sum for F = +/-1 on the middle row. W scaled by num*den.
    middle = tuple(x*(num if i in (0, 3) else den)**2
                   for i, x in enumerate(power(r, u)))
    pad = power(r, w//2)
    marked = mul(mul(pad, middle), pad)
    scaled = Q(num*den).ln()
    assert abs(Q(tr(mul(marked, power(r, t-ell)))).ln()
               - scaled - f(t) - short) < EPS
    blocks = tr(mul(power(marked, p), power(r, g)))
    repeat = (Q(blocks).ln()-f(s))/p-scaled
    # Fractional e by the two roots rather than an interpolated upper.
    rt = Q((r[0]-r[3])**2 + 4*r[1]*r[2]).sqrt()
    e = Q(p*t-s)/(p-1)
    fe = sum(((tr(r)+sign*rt)/2)**e for sign in (-1, 1)).ln()
    assert short <= repeat + (f(s)+(p-1)*fe)/p - f(t) + EPS
    cost = f(2*a) + ((p-1)*fe - (2*p-1)*f(s))/p
    bound = f(b) + f(v) - 2*f((b+v)//2)
    assert h*near-repeat <= cost + EPS <= bound + 2*EPS

    def changed(n):
        return f(n) + Q(10**400).ln() + n*Q(7).ln()

    assert abs(changed(b)+changed(v)-2*changed((b+v)//2)-bound) < EPS
    memory_check()
    print(f"s={s}, residual={g}, witness={h*near-repeat:.8g}, log A={bound:.8g}")
    return h*near-repeat


if __name__ == "__main__":
    count = 0
    for diameter in (40, 80, 120, 400, 804):
        for width in (2, 2*(diameter//40)):
            for side in range(100*diameter, 103*diameter, 7):
                for length in (1, diameter//10-1, diameter//10):
                    parameters(side, length, diameter, width)
                    count += 1
    print(f"period and weight checks = {count}")
    assert case((200, 1, 1, 200), 4003) > 0
    assert case((199, 1, 1, 200), 4160) > 0
    case((7, 2, 2, 6), 4031)
    memory_check()
