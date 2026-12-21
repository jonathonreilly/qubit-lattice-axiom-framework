"""CW124. Finite algebra and adverse controls. No simulated Wilson premise."""
from fractions import Fraction as F
from math import exp, log, log1p, pi, sqrt


def paired(k):
    # Hidden common observation discloses whether exactly one half is bad.
    p = F(1, 100)
    mid = k // 2
    z = p**mid
    first, second = (1 << mid) - 1, ((1 << mid) - 1) << mid
    laws = [(1 - 2*z, {0: F(1)}), (2*z, {first: F(1, 2), second: F(1, 2)})]
    for subset in range(1 << k):
        mass = sum(w*q for w, law in laws for x, q in law.items()
                   if x & subset == subset)
        assert mass <= p**subset.bit_count()
    union = sum(w*q*r for w, law in laws for x, q in law.items()
                for y, r in law.items() if x | y == (1 << k) - 1)
    assert union == z and union > (2*p)**k
    return union


def plus(*args):
    return tuple(map(sum, zip(*args)))


def neg(q):
    return tuple(-x for x in q)


def inv(q):
    return (q[0],) + neg(q[1:])


def mul(q, r, *more):
    a, b, c, d = q
    e, f, g, h = r
    y = (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
         a*g+c*e+d*f-b*h, a*h+d*e+b*g-c*f)
    return mul(y, *more) if more else y


def norm2(q):
    return sum(x*x for x in q)


def ad(q, v):
    return mul(q, v, inv(q))


def unit(i, den=41):
    # Rational stereographic parametrization.
    x = i, 2-i, 3+i
    d = den**2 + norm2(x)
    return (F(den**2 - norm2(x), d),) + tuple(F(2*den*a, d) for a in x)


def power(q, k):
    out = (1, 0, 0, 0)
    for _ in range(k):
        out = mul(out, q)
    return out


def gauge(b):
    # One transverse edge with noncommuting transports at its ends.
    A, C = unit(2, 100003), unit(3, 100019)
    B, D = unit(-2), unit(5)
    W, Z = mul(power(A, b), B), mul(power(C, b), D)
    H = [unit(x+1) for x in range(b+1)]
    J = [mul(power(inv(A), x), H[x], power(C, x)) for x in range(b)]
    J.append(mul(B, H[b], inv(D)))
    v, w = (0, 1, -2, 3), (0, 4, 3, -2)
    h = [(0, x*(b-x), x*x*(b-x), x*(b-x)**2) for x in range(b+1)]
    d = plus(v, neg(ad(H[0], w)))
    telescoped, differences, wrong = 0, 0, 0
    for x in range(b):
        old = (mul(H[x+1], inv(H[x])) if x+1 < b else
               mul(W, H[b], inv(Z), inv(H[x])))
        P = mul(A, J[x+1], inv(C), inv(J[x]))
        assert P == ad(power(inv(A), x), old)
        # Differentiate the four factors, independently of the adjoint formula.
        y, t = J[x+1], J[x]
        deriv = plus(mul(v, A, y, inv(C), inv(t)),
                     mul(A, h[x+1], y, inv(C), inv(t)),
                     neg(mul(A, y, inv(C), w, inv(t))),
                     neg(mul(P, h[x])))
        exact = plus(v, ad(A, h[x+1]), neg(ad(mul(P, t), w)), neg(ad(P, h[x])))
        assert mul(deriv, inv(P)) == exact
        diff = plus(h[x+1], neg(h[x]))
        differences += norm2(diff)
        telescoped += norm2(plus(d, diff))
        wrong += norm2(plus(d if x == b-1 else (0,)*4, diff))
    assert telescoped == b*norm2(d) + differences
    assert wrong != telescoped


def controls():
    # Physical period tau = 4 log S. Count only a cube for the massless lower.
    # For the massive upper, E >= (1 + |momentum|_1/sqrt(3))/sqrt(2).
    for S in (1024, 4096, 16384):
        tau = 4*log(S)
        j = int(S/(12*tau))
        lower = -((2*j+1)**3-1)*log1p(-exp(-1))
        # Stronger interpolation: E >= 0.9 + sqrt(0.19/3) |momentum|_1.
        y = exp(-tau*0.9)
        q = exp(-tau*2*pi*sqrt(0.19/3)/S)
        upper = (1+q)**3/(1-q)**3*y/(1-y)
        reset = log1p(exp(-tau/S**2))
        assert lower > 1 and upper < 0.01 and reset > 0.69
        print(f"S={S} massless lower={lower:.5g} massive upper={upper:.5g} "
              f"hidden-bit log heat={reset:.7g}")


if __name__ == "__main__":
    for k in (2, 4, 8, 12):
        paired(k)
    for b in (4, 6, 8):
        gauge(b)
    print("Conditional half exponent and distributed gauge identities hold exactly.")
    controls()
