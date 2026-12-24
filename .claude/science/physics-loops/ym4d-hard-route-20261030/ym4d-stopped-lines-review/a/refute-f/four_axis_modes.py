# Free massless modes that move at different speeds in different directions.
# Lattice symmetry exchanges the time axis with every space axis, so a mode with
# Euclidean quadratic form Q = diag(q,1,1,1) must come with its three images.
# Pi of a mode with diagonal Q, thermal axis 0:
#   Pi = (pi^2/90) * Q_00^2 / sqrt(det Q)
# Direct check: Pi = -t^3 * int d^3p/(2 pi)^3 log(1-exp(-t E)), E^2 = sum_j Q_jj p_j^2 / Q_00.
import math

C = math.pi ** 2 / 90

def closed(Q):
    det = Q[0] * Q[1] * Q[2] * Q[3]
    return C * Q[0] ** 2 / math.sqrt(det)

def direct(Q, nr=4000, nu=60, nf=60):
    # t = 1.  Radial integral at fixed direction is exact up to quadrature:
    # -int r^2 log(1-exp(-r s)) dr = s^-3 * I, I = -int r^2 log(1-exp(-r)) dr
    I = 0.0
    R = 60.0
    h = R / nr
    for i in range(nr):
        r = (i + 0.5) * h
        I -= r * r * math.log(-math.expm1(-r)) * h
    ang = 0.0
    for i in range(nu):
        u = -1 + (i + 0.5) * 2 / nu
        for j in range(nf):
            f = (j + 0.5) * 2 * math.pi / nf
            n = (math.sqrt(1 - u * u) * math.cos(f), math.sqrt(1 - u * u) * math.sin(f), u)
            s2 = sum(Q[k + 1] * n[k] ** 2 for k in range(3)) / Q[0]
            ang += s2 ** -1.5 * (2 / nu) * (2 * math.pi / nf)
    return I * ang / (2 * math.pi) ** 3

print("q = Q_00 of the first mode; speed v = q^(-1/2) for that mode")
worst = 1e9
for q in (1e-4, 0.04, 0.25, 0.7, 1.0, 1.4, 4.0, 25.0):
    parts = []
    for axis in range(4):
        Q = [1.0] * 4
        Q[axis] = q
        parts.append(closed(Q))
    tot = sum(parts)
    worst = min(worst, tot / (4 * C))
    print("  q=%8.4f  lone mode Pi=%.3e  all four together Pi=%.4f = %.3f x (four isotropic scalars)"
          % (q, parts[0], tot, tot / (4 * C)))
print("smallest ratio over the list: %.4f  (AM-GM gives >= 1, equality only at q = 1)" % worst)

print("quadrature check of the closed formula:")
for Q in ([0.25, 1, 1, 1], [1, 0.25, 1, 1], [1, 4.0, 1, 1]):
    print("  Q=", Q, " closed %.5f  direct %.5f" % (closed(Q), direct(Q)))
