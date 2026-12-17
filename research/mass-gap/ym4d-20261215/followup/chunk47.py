"""CH47. Exact finite controls on reassembly of tilted absolute changes."""

from fractions import Fraction as F
from itertools import product
from math import prod


def blocks(n, lag):
    step = 2*(n//8)
    return [(i, min(step, lag-i)) for i in range(0, lag, step)]


def geometry():
    trials = failures = 0
    for n, b in product(range(40, 130, 2), (1, 2, 3, 7)):
        for lag in range(0, b*n+1, 2):
            rec = blocks(n, lag)
            trials += 1
            assert len(rec) <= 5*b and sum(s for _, s in rec) == lag
            assert all(0 < s <= n//4 and s % 2 == 0 for _, s in rec)
            for k in range(5):
                times = [i for i, _ in rec[k::5]]
                assert len(times) <= b
                if times:
                    assert all(v-u >= n for u, v in zip(times, times[1:]))
                    assert 2*b*n+times[0]-times[-1]-n >= n
            failures += any(rec[i+4][0]-rec[i][0] < n for i in range(len(rec)-4))
    assert failures
    print("Lag and padding tests", trials, "overlaps after reducing five classes to four", failures)


def clips():
    count = 0
    for t, d, j in product((4, 12, 24, 48, 96), (1, 2, 3), range(1, 13)):
        L = t**3
        r = F(L, d**3)
        K = F(t, d**2)
        x = F(1, j**3)
        v = K/j**2
        if v < 1:
            continue
        u = v/r
        assert 0 < u <= 1
        assert r*u == x*x/(L*u*u) == v
        assert x/u >= v and x*r >= v
        assert K**3 == r*r/L and v**3 == K**3*x*x
        count += 1
    print("Rational moving thresholds", count, "two balanced costs and both residuals")


def mul(A, B):
    return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2))
                 for i, j in product(range(2), repeat=2))


def tr(A):
    return A[0]+A[3]


def circle(stay):
    # Two-state reversible chain. G=(2 X_0+X_0 X_1)/3 is padded to d=2.
    # Use q^(3 |G-G_s|) to keep the entire reflection calculation rational.
    n, d = 18, 2
    R = tuple(F(i, stay+1) for i in (stay, 1, 1, stay))
    powers = [(1, 0, 0, 1)]
    for _ in range(6*n):
        powers.append(mul(powers[-1], R))
    misses = raw_misses = pairs = 0
    for q in (F(3, 2), F(65, 64)):
        kernels, norms, moments = {}, {}, {}
        for s in (2, 4):
            w = s+d
            K = [0]*4
            # Integrate each word up to its last boundary.
            for a in product(range(2), repeat=w+1):
                wt = prod(R[2*i+j] for i, j in zip(a, a[1:]))
                tilt = q**abs((2+a[1])*a[0]-(2+a[s+1])*a[s])
                K[2*a[0]+a[-1]] += wt*tilt
            # Independently sum only the four observed spins on the 2n-circle.
            moment = 0
            for i, j, k, l in product(range(2), repeat=4):
                wt = R[2*i+j]*powers[s-1][2*j+k]*R[2*k+l]*powers[2*n-s-1][2*l+i]
                moment += wt*q**(2*abs((2+j)*i-(2+l)*k))
            V = mul(K, powers[n-w])
            norm2 = sum(v*v for v in V)
            assert norm2 <= moment
            raw_misses += norm2 > moment/tr(powers[2*n])
            kernels[s], norms[s], moments[s] = K, norm2, moment

        for b in (1, 2, 3):
            N = 2*b*n
            for lag in (b*n-2, b*n):
                for color in range(5):
                    row = blocks(n, lag)[color::5]
                    if not row:
                        continue

                    def word(width, wrong=False):
                        A = powers[0]
                        for i, (start, s) in enumerate(row):
                            next_start = row[i+1][0] if i+1 < len(row) else N+row[0][0]
                            stop = start+(width or s+d)
                            gap = next_start-stop
                            if wrong:
                                gap += int(i == 0)-int(i == len(row)-1)
                            assert gap >= 0
                            V = mul(kernels[s], powers[stop-start-s-d])
                            A = mul(mul(A, V), powers[gap])
                        return tr(A)

                    value = word(0)
                    assert value == word(n)
                    assert value**2 <= tr(powers[n])**2 * prod(norms[s] for _, s in row)
                    assert value**2 <= tr(powers[n])**2 * prod(moments[s] for _, s in row)
                    pairs += 1
                    if len(row) > 1:
                        misses += word(n, True) != value
    assert misses > 0
    if stay == 49:
        assert raw_misses > 0
    print("Stay weight", stay, "padded and direct traces", pairs,
          "gap perturbations detected", misses, "missing heat factor detected", raw_misses)


if __name__ == "__main__":
    geometry()
    clips()
    for stay in (3, 49):
        circle(stay)
