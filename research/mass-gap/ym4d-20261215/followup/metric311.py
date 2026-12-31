"""MP311. Exact finite controls. No Wilson data, sampling or large-volume run."""

from itertools import product
from sympy import Matrix, Rational as Q, eye, ones, zeros, trace


def covariance_test(f, B, pins, p, dyadic):
    """Two evaluations of the even moment, direct and cyclic word expansion."""
    z = trace(f**B)
    q = [(f**(B//2))[:, j] for j in pins]
    terms = [z / len(pins) * v * v.T / v.dot(v) for v in q] + [-(f**B)]
    E = sum(terms, zeros(f.rows))
    moment = trace(E**(2*p))
    if p <= 2:
        # Collapse summed projections, then expand the two noncommuting terms.
        terms = [sum(terms[:-1], zeros(f.rows)), terms[-1]]
        words = 0
        for word in product(terms, repeat=2*p):
            m = eye(f.rows)
            for term in word:
                m = m * term
            words += trace(m)
        assert moment == words
    return moment * 2**(2*p*dyadic) <= trace(f**(2*p*B))


def metric_test(f, a, pins, tau):
    """Return the two traces forming the purity on the physical and pin sides."""
    U = Matrix.hstack(*[(f**a)[:, j] for j in pins])
    K = U.T * U
    D = U.T * f * U
    assert K == (f**(2*a)).extract(pins, pins)
    assert D == (f**(2*a+1)).extract(pins, pins)
    lam = tau * trace(K)
    S = K + lam * eye(K.rows)
    assert S.is_positive_definite
    J = U * S.inv() * U.T
    y = Matrix(range(1, f.rows+1))
    d = S.inv() * U.T * y
    residual = y - U*d
    cost = residual.dot(residual) + lam*d.dot(d)
    assert cost == y.dot((eye(f.rows) - J)*y)
    for e in eye(K.rows).columnspace():
        pert = y - U*(d+e)
        assert pert.dot(pert) + lam*(d+e).dot(d+e) - cost == e.dot(S*e)
    aint = S.adjugate() * D
    for power in (1, 2, 4):
        assert trace(aint**power) == S.det()**power * trace((f*J)**power)
    return K, D, aint, J


def purity(a, t):
    return trace(a**(2*t))/trace(a**t)**2


def check():
    pi = ones(2)/2
    r = Q(4095,4096)
    f = pi + r*(eye(2)-pi)
    pins = [0, 1, 0, 1]
    # Exact diagonal sampling on the two-point space. All copies are retained.
    assert covariance_test(f, 2, pins, 32, 1)
    assert not covariance_test(f, 2, [0]*4, 32, 1)
    assert not covariance_test(f, 2, [0,0,0,1], 2, 2)
    tau = Q(1, 2**32)
    K, D, aint, J = metric_test(f, 3, pins, tau)
    assert K.det() == 0 and K.rank() == 2
    lam = tau * trace(K)
    ratio = r**7 * (2+lam)/(2*r**6+lam)
    assert r - 16*tau*(1-r) < ratio < r
    for k in (1, 3, 19, 41):
        assert purity(aint, k) == (1+ratio**(2*k))/(1+ratio**k)**2
        assert 1 < (1-ratio**(2*k))/(1-r**(2*k)) < 1 + 16*tau
    assert purity(D, 19) != purity(aint, 19)  # omitted metric
    _, _, frozen, _ = metric_test(f, 3, [0]*4, tau)
    assert purity(frozen, 19) == 1 and purity(f, 19) < Q(3,5)
    _, _, large, _ = metric_test(f, 3, pins, 1)
    assert purity(large, 19) > purity(aint, 19)
    # A noncommuting example with a redundant column and an unequal diagonal.
    g = Matrix([[8,1,2],[1,7,1],[2,1,6]]) / 13
    assert g.is_positive_definite
    subset = [2,0,2]
    _, _, _, J = metric_test(g, 2, subset, Q(1,128))
    assert J*g != g*J
    assert not covariance_test(g, 2, subset, 2, 3)
    # Fixed-duration versus collapsing signs at one rational design.
    m = 64
    for root, lower in [(1-Q(1,m), True), (1-Q(1,m*m), False)]:
        model = pi + root*(eye(2)-pi)
        assert bool(purity(model, 4*m) > Q(41,50)) == lower
    print("MP311 exact moment, singular metric, variational and sign controls passed")


if __name__ == "__main__":
    check()
