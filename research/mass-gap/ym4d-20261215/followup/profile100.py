"""Finite rational checks for the two-seam Gaussian profile. No continuum inference."""

from sympy import Matrix, Rational as R, diag, eye, zeros

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def cycle(n, q, sign=1):
    # q and 1/q are the two roots of the homogeneous difference equation.
    Q = (q + 1 / q) * eye(n)
    for i in range(n - 1):
        Q[i, i + 1] = Q[i + 1, i] = -1
    Q[0, -1] = Q[-1, 0] = -sign
    assert Q.det() == (1 - sign * q**n)**2 / q**n
    S = zeros(2, n)
    for i in range(2):
        j = i * (n // 2)
        S[i, j] = S[i, j + 1] = 1
    return Q, S


def check_mode(B, q):
    Q, S = cycle(2 * B, q)
    A, _ = cycle(2 * B, q, -1)
    P, T = cycle(B, q)
    X, Y = (S * M.inv() * S.T for M in (Q, A))
    G = eye(2) + T * P.inv() * T.T
    v, b = G[0, 0], G[0, 1]
    c, h = (1 + q) / (1 - q), (1 + q**B) / (1 - q**B)
    assert v == c * h and b == 2 * c * q**(B // 2) / (1 - q**B)
    assert Q.det() / P.det()**2 == h**2
    f = Matrix([1, 1])
    previous = 0
    for t in (R(0), R(1, 5), R(1, 2), R(1)):
        C, W = eye(2) + t * X, eye(2) + t * Y
        # Fourth power of the integral of the square root of the diagonal density.
        a = f.dot(C.inv() * f)
        value = 4 / (C.det() * a**2)
        plus, minus = 1 - t + t * c * h, 1 - t + t * c / h
        assert value == plus / minus and previous < value <= h**2
        previous = value
        # Twist comparison needs the unnormalized path integral.
        assert A.det() * W.det() - Q.det() * C.det() == 4 * (1 - t)**2
        assert f.dot(W.inv() * f) >= a
        # At one ordinary B circle, U = sqrt(t) G + sqrt(1-t) N.
        var_z_given_u = v - t * b**2 / (1 - t + t * v)
        var_z_given_g = v - b**2 / v
        assert value * var_z_given_u / var_z_given_g == h**2
        if t > 0:
            assert C[0, 1] > 0 and value != 1  # Omitting the opposite block fails.
            assert W.det() < C.det()  # Normalized twisted density is higher at zero.
            # Independent early noise gives nonzero partial covariance divided by sqrt(t).
            assert b - (v - 1) * b / v != 0
    assert previous == h**2


def check_penalty():
    # Two modes coupled by a pair of rows exchanged by the half-period shift.
    Q1, T = cycle(12, R(1, 2))
    Q2, _ = cycle(12, R(4, 5))
    Q = diag(Q1, Q2)
    S, P = zeros(6, 24), zeros(2, 24)
    for i in range(2):
        S[3 * i, :12] = T[i, :]
        S[3 * i + 1, 12:] = T[i, :]
        # Third observation in each block is pure noise.
        P[i, 6 * i] = P[i, 12 + 6 * i + 2] = 1
    H = Q + P.T * P
    K = H.inv()
    assert H.det() == Q.det() * (eye(2) + P * Q.inv() * P.T).det()
    C = eye(6) + S * K * S.T
    D, E = C[:3, :3], C[:3, 3:]
    assert D == C[3:, 3:] and E == E.T and D * E != E * D
    assert C.det() == (D + E).det() * (D - E).det()
    one = P[:1, :]
    bad = S * (Q + one.T * one).inv() * S.T
    assert bad[:3, :3] != bad[3:, 3:]  # A single penalty breaks the exchange.
    x, y = Matrix([2, -3, 41]), Matrix([-1, 4, -59])
    V = C.inv()

    def log_density(a, b):
        z = a.col_join(b)
        return -z.dot(V * z) / 2

    delta = x - y
    cost = log_density(x, y) - (log_density(x, x) + log_density(y, y)) / 2
    assert cost == delta.dot(((D + E).inv() - (D - E).inv()) * delta) / 4
    assert -delta[:2, :].dot(delta[:2, :]) / 4 <= cost < 0
    # Posterior via both direct completion of squares and the Schur complement.
    z = x.col_join(y)
    posterior = (H + S.T * S).inv()
    assert posterior == K - K * S.T * V * S * K
    mean = posterior * S.T * z
    assert mean == K * S.T * V * z
    for i in range(24):
        assert 0 < posterior[i, i] <= K[i, i]
        assert mean[i]**2 <= (K[i, i] - posterior[i, i]) * z.dot(V * z)


for period in (6, 8):
    for root in (R(1, 2), R(4, 5)):
        check_mode(period, root)
check_penalty()
print("Exact Gaussian profiles passed for 4 modes at 4 precisions, with both twists.")
print("Paired penalty, noncommuting blocks and 24 posterior coordinates passed.")
print("Rejected omitted cross block, normalized twist, fresh early noise and one penalty.")
