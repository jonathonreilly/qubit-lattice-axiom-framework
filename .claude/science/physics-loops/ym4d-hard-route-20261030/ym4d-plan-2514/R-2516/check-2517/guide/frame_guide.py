"""GUIDE only (floating point; never a proof step). Check 2517.

Tests the frame-matching estimate (13) of row 2516 on chosen SU(2) configurations:
two spatial connections on a box [0,b]^3 that agree on all links lying in the
boundary faces; E = sum of both spatial plaquette costs H_p = 1 - ReTr(U_p)/2;
the gauges of the INPUT's proof (lines 220-245) are built literally; reported is
    ratio = sum_e |U1^{g1}_e - U2^{g2}_e|^2 / (b^2 E).

Criteria fixed before the run:
  PASS (not refuted) if the largest ratio stays below 10 and does not grow with b
       at comparable b^2 E, and the two gauges agree on every boundary vertex
       to rounding;
  FAIL if the ratio grows with b (about linearly or faster) at fixed small b^2 E,
       or the gauges disagree on a boundary vertex.
Direction: chosen configurations give a LOWER bound on the supremum of the ratio.
A small value never proves (13); a growing value would refute its power of w.
"""
import numpy as np, sys

def qmul(p, q):
    a1, b1, c1, d1 = p[..., 0], p[..., 1], p[..., 2], p[..., 3]
    a2, b2, c2, d2 = q[..., 0], q[..., 1], q[..., 2], q[..., 3]
    return np.stack([a1*a2 - b1*b2 - c1*c2 - d1*d2,
                     a1*b2 + b1*a2 + c1*d2 - d1*c2,
                     a1*c2 - b1*d2 + c1*a2 + d1*b2,
                     a1*d2 + b1*c2 - c1*b2 + d1*a2], axis=-1)

def qconj(p):
    return p * np.array([1.0, -1.0, -1.0, -1.0])

def qexp(v):
    """exp of an imaginary quaternion v (shape (...,3))."""
    th = np.linalg.norm(v, axis=-1, keepdims=True)
    s = np.where(th > 1e-300, np.sin(th) / np.where(th > 1e-300, th, 1.0), 1.0)
    return np.concatenate([np.cos(th), s * v], axis=-1)

def qpow(q, theta):
    """q^theta = exp(theta log q), log in the ball of angle < pi."""
    v = q[..., 1:]
    nv = np.linalg.norm(v, axis=-1, keepdims=True)
    phi = np.arctan2(nv, q[..., :1])
    n = np.where(nv > 1e-300, v / np.where(nv > 1e-300, nv, 1.0), 0.0)
    th = np.asarray(theta)
    while th.ndim < phi.ndim:
        th = th[..., None]
    return np.concatenate([np.cos(th * phi), np.sin(th * phi) * n], axis=-1)

def haar(rng, shape):
    q = rng.normal(size=shape + (4,))
    return q / np.linalg.norm(q, axis=-1, keepdims=True)

ONE = np.array([1.0, 0.0, 0.0, 0.0])

def in_face(b, mu):
    """mask over sites: the link (s, mu) lies in a boundary face."""
    idx = np.indices((b + 1, b + 1, b + 1))
    m = np.zeros((b + 1, b + 1, b + 1), dtype=bool)
    for nu in range(3):
        if nu != mu:
            m |= (idx[nu] == 0) | (idx[nu] == b)
    return m

def bdry_vertex(b):
    idx = np.indices((b + 1, b + 1, b + 1))
    m = np.zeros((b + 1, b + 1, b + 1), dtype=bool)
    for nu in range(3):
        m |= (idx[nu] == 0) | (idx[nu] == b)
    return m

def shift(a, mu):
    """a at s + e_mu (wraps; wrapped entries are never used)."""
    return np.roll(a, -1, axis=mu)

def valid_link(b, mu):
    idx = np.indices((b + 1, b + 1, b + 1))
    return idx[mu] < b

def gauge(U, h, b):
    return [qmul(qmul(h, U[mu]), qconj(shift(h, mu))) for mu in range(3)]

def energy(U, b):
    idx = np.indices((b + 1, b + 1, b + 1))
    tot = 0.0
    for mu in range(3):
        for nu in range(mu + 1, 3):
            P = qmul(qmul(U[mu], shift(U[nu], mu)), qmul(qconj(shift(U[mu], nu)), qconj(U[nu])))
            ok = (idx[mu] < b) & (idx[nu] < b)
            tot += np.sum((1.0 - P[..., 0])[ok])
    return tot

def disc(U1, U2, b):
    tot = 0.0
    for mu in range(3):
        ok = valid_link(b, mu)
        tot += np.sum(np.sum((U1[mu] - U2[mu])**2, axis=-1)[ok])
    return tot

def match(U1, U2, b):
    """The gauges of the INPUT's proof: h^a_x = R^{-+x/(2b)} P^a_x along direction 0."""
    def transports(U):
        P = np.empty((b + 1, b + 1, b + 1, 4)); P[0] = ONE
        for x in range(b):
            P[x + 1] = qmul(P[x], U[0][x])
        return P
    P1, P2 = transports(U1), transports(U2)
    R = qmul(P1[b], qconj(P2[b]))                    # R_y, shape (b+1,b+1,4)
    x = np.arange(b + 1) / (2.0 * b)
    h1 = qmul(qpow(R[None], -x[:, None, None]), P1)
    h2 = qmul(qpow(R[None], +x[:, None, None]), P2)
    return h1, h2, R

def make_pair(rng, b, eta, kind):
    bv = bdry_vertex(b)
    U1, U2 = [], []
    if kind == "random":
        g = haar(rng, (b + 1, b + 1, b + 1)); g[bv] = ONE
        k = haar(rng, (b + 1, b + 1, b + 1)); k[bv] = ONE
        for mu in range(3):
            A = rng.normal(size=(b + 1, b + 1, b + 1, 3)) * eta
            A2 = rng.normal(size=(b + 1, b + 1, b + 1, 3)) * eta
            f = in_face(b, mu)
            A2[f] = A[f]
            U1.append(qmul(qmul(g, qexp(A)), qconj(shift(g, mu))))
            U2.append(qmul(qmul(k, qexp(A2)), qconj(shift(k, mu))))
    elif kind == "mode":
        # copy 1 trivial; copy 2 carries the lowest transverse mode on direction-0 links
        idx = np.indices((b + 1, b + 1, b + 1)).astype(float)
        k = haar(rng, (b + 1, b + 1, b + 1)); k[bv] = ONE
        for mu in range(3):
            A = np.zeros((b + 1, b + 1, b + 1, 3))
            if mu == 0:
                A[..., 2] = eta * np.sin(np.pi * idx[1] / b) * np.sin(np.pi * idx[2] / b)
            U1.append(np.broadcast_to(ONE, (b + 1, b + 1, b + 1, 4)).copy())
            U2.append(qmul(qmul(k, qexp(A)), qconj(shift(k, mu))))
    else:
        raise ValueError(kind)
    return U1, U2

def trial(rng, b, eta, kind):
    U1, U2 = make_pair(rng, b, eta, kind)
    bv = bdry_vertex(b)
    # the two copies agree on links in the faces
    agree = max(np.max(np.abs((U1[mu] - U2[mu])[in_face(b, mu) & valid_link(b, mu)])) for mu in range(3))
    E = energy(U1, b) + energy(U2, b)
    raw = disc(U1, U2, b)
    h1, h2, R = match(U1, U2, b)
    bd = np.max(np.abs((h1 - h2)[bv]))
    V1, V2 = gauge(U1, h1, b), gauge(U2, h2, b)
    d = disc(V1, V2, b)
    maxR = np.max(2.0 * (1.0 - R[..., 0]))          # max |I - R_y|^2
    return dict(b=b, eta=eta, kind=kind, E=E, w2E=b*b*E, raw=raw, aligned=d,
                ratio=d / (b*b*E), bdry_gauge_gap=bd, bdry_link_gap=agree,
                maxR_over_w2E=maxR / (b*b*E))

def main():
    rng = np.random.default_rng(2517)
    rows = []
    for kind in ("random", "mode"):
        for b in (4, 6, 8, 12, 16, 24):
            for e0 in (0.3, 0.1, 0.03):
                eta = e0 / b**2.5 if kind == "random" else e0 / b**1.5
                for rep in range(3 if kind == "random" else 1):
                    rows.append(trial(rng, b, eta, kind))
    print("kind    b   eta        E          b^2E      raw_disc   aligned    ratio    maxR/b^2E  gauge_gap  link_gap")
    for r in rows:
        print("%-6s %3d %9.2e %10.3e %9.3e %10.3e %10.3e %8.4f %9.4f %9.1e %9.1e" % (
            r["kind"], r["b"], r["eta"], r["E"], r["w2E"], r["raw"], r["aligned"], r["ratio"],
            r["maxR_over_w2E"], r["bdry_gauge_gap"], r["bdry_link_gap"]))
    for kind in ("random", "mode"):
        print("max ratio by b, %s:" % kind,
              {b: round(max(r["ratio"] for r in rows if r["kind"] == kind and r["b"] == b), 4)
               for b in (4, 6, 8, 12, 16, 24)})
    print("largest ratio overall: %.4f" % max(r["ratio"] for r in rows))
    print("largest boundary gauge gap: %.2e" % max(r["bdry_gauge_gap"] for r in rows))

if __name__ == "__main__":
    main()
