"""CR98. Exact checks using cyclic sums over temporal gauge variables."""
from fractions import Fraction as F

E = (1, 0, 0, 0)
G = tuple(tuple(sign * int(i == j) for i in range(4))
          for j in range(4) for sign in (1, -1))


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def inv(x):
    return (x[0], -x[1], -x[2], -x[3])


def mm(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def power(a, n):
    assert n >= 1
    b = a
    for _ in range(n-1):
        b = mm(b, a)
    return b


def tr(a):
    return sum(row[i] for i, row in enumerate(a))


def face(x, y, weight):
    # Rows and columns are successive vertex gauges, integrated cyclically.
    return [[weight(mul(mul(mul(x, h), inv(y)), inv(g))[0])/8
             for h in G] for g in G]


def winding(s):
    # The squarefree integral uses each vertex gauge twice.
    # The eight axes have precisely the Haar second moments on the 3-sphere.
    assert all(sum(g[i]*g[j] for g in G) == 2*int(i == j)
               for i in range(4) for j in range(4))
    x = tuple(F(i, 5) for i in (1, 2, 2, 4))
    y = tuple(F(i, 5) for i in (-2, 4, 1, 2))
    prod = face(x, y, F)
    for k in range(1, s):
        u, v = G[2*(k % 4)], G[2*((k+1) % 4)]
        prod = mm(prod, face(u, v, F))
        x, y = mul(x, u), mul(y, v)
    w = x[0]*y[0]
    assert w and tr(prod) == F(4, 4**s)*w
    assert tr(prod) != F(1, 4**s)*w  # dropped conversion to full traces
    print("winding", s, "integral / half-trace product", tr(prod)/w)


def transfer(q, s):
    weight = lambda r: q**(1-r)
    rest = power(face(E, E, weight), s-1)
    reps = (G[0], G[1], G[2], G[4], G[6])
    # One representative per conjugacy class and the actual Haar masses.
    return [[tr(mm(face(x, y, weight), rest))*F(n, 8)
             for y, n in zip(reps, (1, 1, 2, 2, 2))] for x in reps]


def neutral(a):
    row = [(x+y)/2 for x, y in zip(a[0], a[1])]
    return [row, row] + a[2:]


def compare(s, b):
    t, beta = F(1, 2), F(1, 8)  # exponentials of negative couplings
    a = mm(transfer(t, s), power(transfer(beta, s), b-1))
    modes = []
    for q in (t, beta):
        den = 1 + 6*q + q*q
        modes.append((den/8, (1-q)**2/den, (1-q*q)/den))
    scale, w, z = [(x*y**(b-1))**s for x, y in zip(*modes)]
    for ell in (1, 2, 3):
        raw = power(a, ell)
        full = tr(raw)/scale**ell
        even = tr(neutral(raw))/scale**ell
        assert full == 1 + 3*w**ell + z**ell
        assert even == 1 + 3*w**ell
        assert full != even and even != 1 + w**ell
        assert tr(power(neutral(a), ell)) == tr(neutral(raw))
        if ell > 1:
            assert tr(neutral(raw))/tr(neutral(a))**ell == even/(1+3*w)**ell
    print("Q8 cycle", s, "period", b, "full and neutral powers 1,2,3 agree")


if __name__ == "__main__":
    for side in (8, 10):
        winding(side)
        compare(side, 6)
