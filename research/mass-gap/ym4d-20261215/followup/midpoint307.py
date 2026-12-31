"""MR307. Exact SU(2) tangent tests. Run python3 midpoint307.py beside critic307.py."""
from fractions import Fraction as F
from critic307 import ONE, ZERO, mul, add, scale, conj, ad, cross, unit


def sub(a, b):
    return add(a, scale(-1, b))


def tangent(q, u):
    return (-sum(x*y for x, y in zip(q[1:], u))/q[0], *u)


def root_derivative(w, dq):
    # w^2=q, real part of w positive. Differentiate w0^2=(1+q0)/2.
    dh = dq[0]/(4*w[0])
    dw = (dh, *scale(F(1, 2)/w[0], sub(dq[1:], scale(2*dh, w[1:]))))
    assert add(mul(dw, w), mul(w, dw)) == dq
    return dw


def fixture(j, axis, n=6):
    i = (0, *(int(axis == k) for k in range(3)))
    # Noncommuting rational square roots and their triangular transport.
    roots = [unit(b+1) for b in range(n)]
    q = [mul(w, w) for w in roots]
    h = [ONE]
    for w in roots:
        h.append(mul(h[-1], w))
    assert all(z[0] > F(1, 2) for z in q)
    s = [ad(h[b], q[b]) for b in range(n)]
    t = [F(-1, 4*(1+abs(j-b))**4) for b in range(n)]
    r = [F(1 if b <= j else -1, 9+abs(2*j+1-2*b)**3) for b in range(n+1)]
    c = [r[b]-r[b+1]-2*t[b] for b in range(n)]
    cov = [x+F((-1)**b, 1000+b**4) for b, x in enumerate(c)]
    v = ad(conj(h[j]), i)
    twice_gamma = ZERO
    dh = ZERO
    detects = [False, False, False]
    for b in range(n):
        a, g = sum(t[:b])+r[b]-t[b], sum(t[:b+1])+r[b+1]
        raw = sub(scale(a, mul(v, q[b])), scale(g, mul(q[b], v)))[1:]
        assert raw == add(scale(c[b]*q[b][0], v[1:]),
                          scale(r[0]+r[b+1]-sum(c[:b]), cross(v[1:], q[b][1:])))
        rot = sub(scale(r[0], i), twice_gamma)
        wanted = add(scale(cov[b], ad(conj(h[b]), i)[1:]),
                     cross(rot[1:], q[b][1:]))
        err = sub(wanted, raw)
        u = q[b][1:]
        dot = sum(x*y for x, y in zip(err, u))
        change = add(scale(q[b][0], err), cross(u, err), scale(dot/q[b][0], u))
        dz = add(raw, mul((0, *change), q[b])[1:])
        assert dz == wanted
        # Recompute the forward derivative by direct products on the Q side.
        dq = tangent(q[b], dz)
        ds = add(mul(dh, mul(q[b], conj(h[b]))),
                 ad(h[b], dq), mul(h[b], mul(q[b], conj(dh))))
        expected = add(scale(cov[b], i[1:]), scale(r[0], cross(i[1:], s[b][1:])))
        assert ds == tangent(s[b], expected)
        detects[0] |= expected != scale(cov[b], i[1:])
        detects[1] |= dz != raw
        detects[2] |= cross(twice_gamma[1:], u) != (0, 0, 0)
        dh = add(mul(dh, roots[b]), mul(h[b], root_derivative(roots[b], dq)))
        # Build the body derivative independently on the S side.
        w = ad(h[b], roots[b])
        dw = root_derivative(w, tangent(s[b], i[1:]))
        term = ad(conj(h[b+1]), mul(dw, conj(w)))
        twice_gamma = add(twice_gamma, scale(2*cov[b], term))
    assert all(detects)


if __name__ == "__main__":
    for j in range(6):
        for axis in range(3):
            fixture(j, axis)
    print("18 exact noncommuting fixtures. Root, private and prefix terms detected.")
