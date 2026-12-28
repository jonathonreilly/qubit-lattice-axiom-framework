"""Finite diagnostics for GI242. Standard library, no simulation."""
from fractions import Fraction as F
from itertools import product
from math import cos, sin, exp


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def scale(k, a):
    return tuple(k * x for x in a)


def add(*args):
    return tuple(sum(col) for col in zip(*args, strict=True))


def sub(a, b):
    return add(a, scale(-1, b))


def conj(a):
    return (a[0], *scale(-1, a[1:]))


def mul(a, b):
    s, x, y, z = a
    r, i, j, k = b
    return (s*r-x*i-y*j-z*k, s*i+x*r+y*k-z*j,
            s*j+y*r+z*i-x*k, s*k+z*r+x*j-y*i)


def adj(q, b):
    return mul(mul(q, b), conj(q))


def transport(h, b):
    return mul(conj(h), (-dot(h, b), *scale(h[0], b[1:])))


basis = tuple(tuple(F(i == j) for i in range(4)) for j in range(4))
one, i, j, k = basis
q = add(scale(F(3, 5), one), scale(F(4, 5), j))
a = add(scale(F(5, 13), one), scale(F(12, 13), i))
d = (0, F(2), F(-4), F(3))
b = (0, F(3), F(5), F(8))


def gauge():
    # Derivatives on an edge with W = a q and unit output q.
    for axis in (i, j, k):
        def varied(w):
            return scale(F(1, 2), add(mul(axis, w),
                                       mul(w, adj(conj(q), axis))))
        assert varied(q) == mul(axis, q)
        v = varied(mul(a, q))
        assert dot(v, v) == (1 if axis == i else a[0] ** 2)
    assert F(2, 7) + 2 * F(2, 5) == F(38, 35)
    assert (F(19, 70) - F(105, 1000)) / 2 > F(8, 100)
    assert F(19, 70) - F(1, 10) > F(1, 6)
    assert 2*sin(1/20)-2/100-5*(1-cos(1/10)) > 1/20

    # Actual six-link change of frames. Choose y_l=q*x_l except at
    # two links with conjugate defects, so sum y_l*x_l^* is positive times q.
    x = (one, i, j, k, a, q)
    y = tuple(mul(q, mul(t, w)) for t, w in
              zip((a, conj(a), one, one, one, one), x, strict=True))
    assert add(*(mul(v, conj(u)) for u, v in zip(x, y, strict=True))) == scale(
        4+2*a[0], q)
    vx = tuple(mul(d, w) for w in x)
    vy = tuple(mul(b, w) for w in y)

    def score(H, X, Y, V, U, Q):
        t = mul(H, conj(Q))
        return sum(dot(v, mul(t, y0)) + dot(x0, mul(t, u))
                   for x0, y0, v, u in zip(X, Y, V, U, strict=True))
    forward = tuple(score(h, x, y, vx, vy, q) for h in basis)
    reverse = tuple(score(h, y, x, vy, vx, conj(q)) for h in basis)
    assert reverse == adj(q, conj(forward))
    assert reverse != adj(q, forward)  # Planted missing reversal.
    # Independently recompute the normalized twist derivative on varying
    # one aligned outgoing link. Subtracting its longitudinal term leaves
    # precisely the skew part used in the plus-integral lower bound.
    cap = 4 + 2*a[0]
    direction = j
    dz = sub(mul(d, conj(direction)), mul(conj(direction), b))
    z = add(scale(2*a[0], sub(d, b)), scale(4, sub(d, b)))
    actual = add(dz, scale(1/cap, mul(z, direction)))
    actual = (0, *actual[1:])
    def cross(v, w):
        return (0, *mul(v, w)[1:])
    predicted = add(scale(-1, cross(add(d, b), direction)),
                    scale(1/cap, add(scale(z[0], direction), cross(z, direction))))
    assert actual == predicted
    assert actual != scale(-1, cross(add(d, b), direction))
    # The extra adjoint row field in (8) shifts all skew vectors equally.
    G = (0, F(-3), F(7), F(3))
    diff = scale(1/cap, sub(mul(direction, G), mul(G, direction)))
    assert diff == scale(-2/cap, cross(G, direction))
    assert diff != scale(2/cap, cross(G, direction))
    vectors = (d, b, G, add(d, b), add(d, G))
    vectors += (scale(-1, add(*vectors)),)
    shift = scale(1/cap, sub(scale(2, G), (0, *z[1:])))
    def sq(v):
        return dot(v, v)
    def combined(vecs):
        return sum(sq(add(z0, shift)) for z0 in vecs)
    def separated(vecs):
        return sum(map(sq, vecs)) + len(vecs)*sq(shift)
    assert combined(vectors) == separated(vectors)
    assert combined(vectors[:5]) != separated(vectors[:5])
    print("Gauge derivatives, weak-star margin and twisted reversal verified.")


def angles():
    # The six signed coordinate axes integrate angular polynomials to degree 2.
    for s, r in [(F(3, 5), F(4, 5)), (F(0), F(1)), (F(-5, 13), F(12, 13))]:
        hs = [add(scale(s, one), scale(e*r, u))
              for e, u in product([-1, 1], (i, j, k))]
        ell = s*s + r*r/3
        assert scale(F(1, 6), add(*(transport(h, d) for h in hs))) == scale(ell, d)
        lhs = sum(dot(transport(h, b), transport(h, d)) for h in hs)
        assert lhs == 6*ell*dot(b, d)
        for t in (0, 0.25, 1, 7):
            f = 1/t if t >= 1 else ((1-exp(-t*s))/t if t else s)
            deriv = 0 if t >= 1 else exp(-t*s)
            assert abs(deriv+t*f-1) < 1e-12
    print("Angular first and second transport moments and divergence verified.")


def reversal():
    # Enumerate paths under a reversible two-state chain including a negative
    # eigenvalue. A symmetric source gives antisymmetric transported means.
    ell = F(3, 5)
    aa = [1, 3, 4, 5, 0]
    for reversed_sign in [True, False]:
        energies = [F(0)] * (len(aa)+1)
        bare = [F(0)] * len(aa)
        for path in product([0, 1], repeat=len(aa)+1):
            prob = F(1, 2)
            h = v = F(0)
            for n, weight in enumerate(aa):
                x, y = path[n:n+2]
                prob *= F(1 if x == y else 4, 5)
                pulse = y-x if reversed_sign else int(y != x)
                # D' = J(D + weight*pulse), angular integration done above.
                v = ell*(v+2*weight*pulse*h+(weight*pulse)**2)
                h = ell*(h+weight*pulse)
                multiplicity = 2**(len(aa)-1-n)
                energies[n+1] += prob*v/multiplicity
                bare[n] += prob*ell*(weight*pulse)**2/multiplicity
        excess = [energies[n+1]-ell*energies[n]-bare[n] for n in range(len(aa))]
        if reversed_sign:
            assert max(excess) == 0 and min(excess) < 0
        else:
            assert max(excess) > 0
    # Decreasing coefficients invalidate the pointwise spectral sign.
    assert 1 - 3 * F(3, 4) < 0
    print("Reversible path cancellation verified. Wrong sign and order detected.")


def gaussian():
    # Represent every standardized row as a linear form of independent normals.
    p, s = F(3, 5), F(4, 5)
    for N in (4, 7, 12):
        e0 = [tuple(F(n == m) for m in range(N+1)) for n in range(N+1)]
        X = [e0[0]]
        for n in range(N):
            X.append(add(scale(p, X[-1]), scale(s, e0[n+1])))
        r = p*p
        pred = sum(r**n for n in range(1, N))/(1+r**N)
        c = [sum(dot(X[n], X[k0])**2 for k0 in range(1, N))
             - pred*(dot(X[n], X[0])**2+dot(X[n], X[-1])**2)
             for n in range(N+1)]
        closed = [(1+r)/(1-r)*(1-(r**n+r**(N-n))/(1+r**N))
                  for n in range(N+1)]
        assert c == closed and c[0] == c[-1] == 0
        assert c[1] > 0 and c[1] != c[0]
        assert sum(c[n]+c[n+1] for n in range(N)) == 2*sum(c)
        l = sub(X[-1], X[0])
        assert dot(l, l) == 2*(1-p**N)
        for n in range(N):
            u = sub(X[n+1], scale(p, X[n]))
            v = sub(X[n], scale(p, X[n+1]))
            # Wick contraction with centered product, testing sqrt(2)*e.
            k0 = p/((1+p*p)*s*s)
            assert k0**2*(dot(u,u)*dot(v,v)+dot(u,v)**2) == p*p/(1+p*p)
            pair = k0*2*dot(u,l)*dot(v,l)/dot(l,l)
            assert pair == -p**N*s*s/((1+p*p)*(1-p**N))
            assert pair < 0
            for x, y in ((F(4), F(1)), (F(-2), F(3))):
                direct = p*x*(y-p*x)/s**2 - r*((y*y-1)-r*(x*x-1))/(1-r*r)
                assert direct == k0*((y-p*x)*(x-p*y)+p*s*s)
    print("Exact row profile, Gaussian score, variance and endpoint test verified.")


if __name__ == "__main__":
    gauge()
    angles()
    reversal()
    gaussian()
