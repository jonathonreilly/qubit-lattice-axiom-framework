"""NZ218. Exact finite controls, standard library only. Run python3 -I neutral218.py."""

from fractions import Fraction as Q
from itertools import product


def adj(a):
    return list(map(list, zip(*a)))


def mul(*arrays):
    a = arrays[0]
    for b in arrays[1:]:
        a = [[sum(x * y for x, y in zip(row, col)) for col in adj(b)]
             for row in a]
    return a


def sub(a, b):
    return [[x - y for x, y in zip(row, line)] for row, line in zip(a, b)]


def tr(a):
    return sum(row[i] for i, row in enumerate(a))


def thermal_commutator():
    # Householder reflection. Compare actual matrices in a non-eigenbasis
    # with eigenvalue ratios. The test B has no adjoint symmetry.
    h = [[Q(i == j) - Q(x * y, 7) for j, y in enumerate((1, 2, 3))]
         for i, x in enumerate((1, 2, 3))]
    eig = [Q(1), Q(1, 3), Q(2, 9)]

    def step(n):
        return [[sum(h[i][k] * eig[k] ** n * h[j][k] for k in range(3))
                 for j in range(3)] for i in range(3)]

    b = [[2, 1, -3], [0, 0, 4], [-2, 1, 1]]
    c = mul(adj(h), b, h)
    r = mul(step(-1), b, step(1))
    assert mul(b, step(1)) == mul(step(1), r)
    assert r != mul(step(1), b, step(-1))
    comm = sub(mul(adj(b), sub(r, b)), mul(sub(r, b), adj(b)))
    for s in [1, 4, 7, 19]:
        total = tr(mul(comm, step(s)))
        split = loss = Q(0)
        for i, j in product(range(3), repeat=2):
            u = eig[j] / eig[i]
            split += c[i][j] ** 2 * (u - 1) * (eig[j] ** s - eig[i] ** s)
            loss += c[i][j] ** 2 * (u - 1) ** 2 * eig[i] ** s
        assert total == split and total >= loss > 0
        for k in range(1, (s+1)//2 + 1):
            shifted_loss = sum(c[i][j] ** 2 * eig[i] ** s *
                               ((eig[j]/eig[i]) ** k - 1) ** 2
                               for i, j in product(range(3), repeat=2))
            assert shifted_loss <= k * total
            diff = tr(mul(b, b, step(s))) - tr(mul(b, step(k), b, step(s-k)))
            assert diff ** 2 <= shifted_loss * tr(mul(adj(b), b, step(s)))
    print("commutator, spectral ratio and shifted trace at lengths 1,4,7,19")


def thermal_cosine():
    # Integer angles are in sixth turns. Fourier values are exact.
    cosine = [Q(x, 2) for x in (2, 1, -1, -2, -1, 1)]
    ratios = [Q(0), Q(1, 10**8), Q(1, 2), Q(2, 3), Q(9999, 10000), Q(1)]
    rises = 0
    for s, w in [(18, 3), (30, 4)]:
        for t in ratios:
            cov = [t ** (n-w) + t ** (s-n-w) if w <= n <= s-w else 0
                   for n in range(s)]
            cov[0] = 4 * s
            cov[1] = cov[-1] = -s
            full = [sum(cov[n] * cosine[(n*j) % 6] for n in range(s))
                    for j in range(4)]
            assert min(full) >= 0
            # Treat short contacts directly, small ratios by the convergent
            # geometric series and long ratios by completing the positive tail.
            contact = 2 * sum(n**2 * abs(cov[n]) for n in range(1, w))
            if t <= Q(1, 2):
                extra = 2 * sum((w+k)**2 * Q(1, 2)**k for k in range(s))
            else:
                completed = [sum((t**n + t**(s-n)) * cosine[(n*j) % 6]
                                 for n in range(s)) for j in range(4)]
                if t == 1:
                    assert completed == [2*s, 0, 0, 0]
                else:
                    for j in range(4):
                        assert completed[j] == (1-t**s)*(1-t*t)/(1-2*t*cosine[j]+t*t)
                assert all(a >= b for a, b in zip(completed, completed[1:]))
                extra = 4 * 2**w * sum(n*n for n in range(1, w))
            for j in range(4):
                for i in range(j):
                    assert full[j]-full[i] <= (contact+extra)*(cosine[i]-cosine[j])
                    rises += int(full[j] > full[i])
    assert rises > 0  # dropping the contact cost fails
    print("thermal cosine including zero, tiny, unit ratios and adversarial contacts")


def clamping():
    # Track a unit point mass in the transverse plane. The maximum charge over
    # all such masses tests every nonnegative spectral array by linearity.
    worst = Q(0)
    for radius in [1, 2, 3, 7, 9, 16, 33, 63]:
        n = radius + 1
        side = list(range(n))
        total = [[[Q(0) for _ in side] for _ in side] for _ in range(3)]
        previous = [Q(int(x == 0)) for x in side]
        r = 1
        while True:
            counts = [0] * n
            for target in side:
                for u in range(r, 2*r):
                    counts[min(target, u)] += 1
            current = [Q(v, r*n) for v in counts]
            assert sum(current) == 1
            for axis in range(3):
                # Earlier transverse coordinates are at scale r, later ones
                # are still at r/2. The target coordinates are independent.
                p, q = [current if i < axis else previous
                        for i in range(3) if i != axis]
                for i, j in product(side, repeat=2):
                    cost = r*r * p[i] * q[j]
                    if r >= 2 and max(i, j) < r//2:
                        assert cost == Q(r*r, n*n)
                    if max(i, j) >= 2*r:
                        assert cost == 0
                    total[axis][i][j] += cost
            if r >= radius:
                assert current == [Q(1, n)] * n
                break
            previous = current
            r *= 2
        worst = max(worst, *(max(row) for matrix in total for row in matrix))
    # For r>=2 the two independent point probabilities each cost <=4/r.
    # For any nonzero point at most three dyadic annuli can charge 16.
    # The remaining sum is bounded by 1+sum (r/n)^2 <= 1+16/3.
    assert worst <= 1 + 3*16 + Q(16, 3)
    # Without an inner annular radius a point at the origin can be billed
    # at every dyadic scale: P(min(target,U)=0) >= 1/r, U uniform on [0,r).
    assert sum(Q(r*r, r*r) for r in (2**k for k in range(60))) > 1 + 3*16 + Q(16, 3)
    print("clamped paths, largest exact transverse charge", worst)


def disconnected_term():
    # Independent fair spins in space. On each vertical edge the two signs
    # agree with probability 2/3. Enumerate the full joint law of two rows.
    # Z is kept unnormalized, so pairings below need division by s.
    for s in [5, 6]:
        states = list(product([-1, 1], repeat=s))
        pairing = [0] * s
        means = [0] * s
        cross = [0] * s
        for left, right in product(states, repeat=2):
            weight = 2 ** sum(x == y for x, y in zip(left, right))
            for k in range(s):
                a = sum(left[i] * left[(i+k) % s] for i in range(s))
                b = sum(right[i] * right[(i+k) % s] for i in range(s))
                c = sum(left[i] * right[(i+k) % s] for i in range(s))
                pairing[k] += weight * a*b
                means[k] += weight * a
                cross[k] += weight * c*c
        assert sum(pairing) == sum(cross)
        den = 6**s
        disconnected = sum(Q(v, den)**2 for v in means) / (s*s)
        assert disconnected == 1 and not any(means[1:])
        # Only equal and reversed unordered pairs survive for nonzero k.
        for k in range(1, s):
            assert Q(pairing[k], s*den) == Q(1+int(2*k == s), 9)
        print("two-row sum identity, size", s, "undeleted vacuum penalty", disconnected)


if __name__ == "__main__":
    thermal_commutator()
    thermal_cosine()
    clamping()
    disconnected_term()

