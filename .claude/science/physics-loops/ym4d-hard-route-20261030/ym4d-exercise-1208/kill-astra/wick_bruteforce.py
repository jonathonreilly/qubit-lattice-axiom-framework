"""Row 2356 independent recomputation (checker, not author).

Method: no cycle formula, no quaternions, no Lambda^2 R.
1. Curvature covariance built from the Hessian of G(x) ~ 1/|x|^2:
   H_{mu rho}(z) = (4 z_mu z_rho - delta |z|^2)/|z|^6,
   K_{mu nu, rho sigma} = (1/2)(-d_{nu sigma} H_{mu rho} + d_{nu rho} H_{mu sigma}
                                + d_{mu sigma} H_{nu rho} - d_{mu rho} H_{nu sigma})
   (SA outline 1470-1476, 1499-1503; the factor 1/2 sets the common amplitude to 1).
2. Moments of products of Wick-ordered quadratics q = 1/2 sum_c :phi_c^2: are
   computed by enumerating every perfect matching of the 2n field slots with no
   pairing inside one vertex (Wick's theorem), contracting each matching along
   its graph.  Cumulants come from moments by the set-partition Moebius formula.
3. Comparator: 18 independent scalars, covariance |z|^-4, signs +1 (x9), -1 (x9).
Exact rational arithmetic throughout (fractions.Fraction).  GUIDE only.
"""
from fractions import Fraction as Fr
from itertools import combinations
import sys

PLANES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def d(a, b):
    return 1 if a == b else 0


def sub(x, y):
    return tuple(Fr(a) - Fr(b) for a, b in zip(x, y))


def sq(z):
    return sum(c * c for c in z)


def curv_kernel(z):
    r2 = sq(z)
    H = [[(4 * z[m] * z[r] - d(m, r) * r2) / r2 ** 3 for r in range(4)] for m in range(4)]
    K = [[None] * 6 for _ in range(6)]
    for i, (m, n) in enumerate(PLANES):
        for j, (r, s) in enumerate(PLANES):
            K[i][j] = Fr(1, 2) * (-d(n, s) * H[m][r] + d(n, r) * H[m][s]
                                  + d(m, s) * H[n][r] - d(m, r) * H[n][s])
    return K


def matmul(A, B):
    n, k, m = len(A), len(B), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]


def matchings(slots):
    """All perfect matchings of a list of slots (vertex, side) with no
    pair inside one vertex."""
    if not slots:
        yield []
        return
    a = slots[0]
    for i in range(1, len(slots)):
        b = slots[i]
        if a[0] == b[0]:
            continue
        rest = slots[1:i] + slots[i + 1:]
        for m in matchings(rest):
            yield [(a, b)] + m


def moment(points, model):
    """E[q(x_1) ... q(x_n)] for distinct points, by brute-force Wick matchings."""
    n = len(points)
    if n == 0:
        return Fr(1)
    slots = [(v, s) for v in range(n) for s in (0, 1)]
    cache = {}

    def cov(v, w):
        key = (v, w)
        if key not in cache:
            z = sub(points[v], points[w])
            if model == 'F':
                cache[key] = curv_kernel(z)
            else:
                cache[key] = Fr(1) / sq(z) ** 2
        return cache[key]

    total = Fr(0)
    for m in matchings(slots):
        partner = {}
        for a, b in m:
            partner[a] = b
            partner[b] = a
        seen = set()
        val = Fr(1)
        for start in slots:
            if start in seen:
                continue
            # walk the cycle: slot -> partner slot (propagator) -> other slot of that vertex (vertex identity)
            cur = start
            if model == 'F':
                M = None
            else:
                length = 0
                prod = Fr(1)
            while True:
                seen.add(cur)
                nxt = partner[cur]
                seen.add(nxt)
                C = cov(cur[0], nxt[0])
                if model == 'F':
                    M = C if M is None else matmul(M, C)
                else:
                    prod *= C
                    length += 1
                cur = (nxt[0], 1 - nxt[1])
                if cur == start:
                    break
            if model == 'F':
                # colour: covariance delta_ab, vertex delta_ab -> trace over 3 colours of the 6x6 block
                val *= 3 * sum(M[i][i] for i in range(6))
            else:
                # 18 scalars, vertex weight sigma_j: trace of diag(sigma)^length
                val *= (9 * 1 + 9 * (-1) ** length) * prod
        total += val
    return total / Fr(2) ** n


def set_partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def factorial(k):
    out = 1
    for i in range(2, k + 1):
        out *= i
    return out


def cumulant(points, model):
    idx = list(range(len(points)))
    mom = {}
    tot = Fr(0)
    for p in set_partitions(idx):
        k = len(p)
        coef = (-1) ** (k - 1) * factorial(k - 1)
        term = Fr(coef)
        for B in p:
            key = tuple(sorted(B))
            if key not in mom:
                mom[key] = moment([points[i] for i in key], model)
            term *= mom[key]
        tot += term
    return tot


def J(points, model):
    k4 = cumulant(points, model)
    k12 = cumulant([points[0], points[1]], model)
    k34 = cumulant([points[2], points[3]], model)
    return k4 / (k12 * k34), k4, k12, k34


def cayley_rotation(a, b, c, e):
    """Rational 4x4 orthogonal matrix from a unit-free quaternion pair (left/right
    multiplication by rational quaternions, normalized by norms)."""
    # left multiplication by q1=(a,b,c,e) and right multiplication by q2=(1,1,0,2)
    def lmat(q):
        w, x, y, z = q
        return [[w, -x, -y, -z], [x, w, -z, y], [y, z, w, -x], [z, -y, x, w]]

    def rmat(q):
        w, x, y, z = q
        return [[w, -x, -y, -z], [x, w, z, -y], [y, -z, w, x], [z, y, -x, w]]
    q1 = (a, b, c, e)
    q2 = (1, 1, 0, 2)
    n1 = a * a + b * b + c * c + e * e
    n2 = 1 + 1 + 0 + 4
    A = [[Fr(v) for v in row] for row in lmat(q1)]
    B = [[Fr(v) for v in row] for row in rmat(q2)]
    R = matmul(A, B)
    return [[v / (n1 * n2) for v in row] for row in R]


def apply(R, x):
    return tuple(sum(R[i][j] * Fr(x[j]) for j in range(4)) for i in range(4))


def main():
    out = []
    # sanity: K K^T = I/r^8 (SA proposition, recomputed from the Hessian formula)
    z = (Fr(1), Fr(2), Fr(-1), Fr(3))
    K = curv_kernel(z)
    KK = matmul(K, [list(r) for r in zip(*K)])
    r8 = sq(z) ** 4
    ok = all(KK[i][j] * r8 == d(i, j) for i in range(6) for j in range(6))
    out.append(f"K K^T = I/r^8 at z=(1,2,-1,3): {ok}")

    tet = [(1, 1, 1, 0), (1, -1, -1, 0), (-1, 1, -1, 0), (-1, -1, 1, 0)]
    for name, pts in [
        ('tetrahedron in x1x2x3', tet),
        ('tetrahedron in x1x2x4 (time axis)', [(p[0], p[1], 0, p[2]) for p in tet]),
        ('tetrahedron, rational rotation, scaled 3/7, shifted', None),
    ]:
        if pts is None:
            R = cayley_rotation(1, 2, 3, 1)
            pts = [tuple(Fr(3, 7) * c + Fr(s) for c, s in zip(apply(R, p), (5, -2, 1, 4))) for p in tet]
        for model in ('F', 's'):
            j, k4, k12, k34 = J(pts, model)
            out.append(f"{name:52s} model {model}: kappa4={k4}  kappa2(12)={k12}  kappa2(34)={k34}  J={j}")

    # non-concyclic generic quadruple: the models should differ
    gen = [(0, 0, 0, 0), (1, 0, 0, 0), (0, 2, 0, 0), (1, 1, 3, 1)]
    jF, *_ = J(gen, 'F')
    js, *_ = J(gen, 's')
    out.append(f"generic quadruple: J_F={jF} J_s={js} equal={jF == js}")

    # collinear and concyclic moments, n = 2..6
    line = [(Fr(t), Fr(2 * t), Fr(-t), Fr(3 * t)) for t in (0, 1, 3, Fr(7, 2), 6, Fr(-5, 3))]
    def circ(t):
        t = Fr(t)
        return (Fr(2) + 3 * (1 - t * t) / (1 + t * t), Fr(1) + 3 * 2 * t / (1 + t * t), Fr(0), Fr(0))
    circle = [circ(t) for t in (0, 1, Fr(1, 3), -2, Fr(5, 2), Fr(-1, 4))]
    # tilted circle: rotate the circle into a generic 2-plane
    R = cayley_rotation(2, -1, 1, 3)
    tilted = [apply(R, p) for p in circle]
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    for name, pts in (('line', line), ('circle', circle), ('tilted circle', tilted)):
        for n in range(2, nmax + 1):
            mF = moment(pts[:n], 'F')
            ms = moment(pts[:n], 's')
            out.append(f"{name:14s} n={n}: moment_F == moment_s: {mF == ms}   (moment_F = {float(mF):.6e})")
    print("\n".join(out))


if __name__ == '__main__':
    main()
