"""TS43 finite deterministic checks. No estimate of a Wilson path integral."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, log1p, sqrt, cos, pi, sin


def select(changes, slope, spacing):
    """One time of change per active row. Project on both diagonals."""
    chosen = []
    for j, k in enumerate(changes):
        if k < 0:
            continue
        if all(min(abs((k-t) + sign*slope*(j-i)) for sign in (-1, 1))
               >= spacing for i, t in chosen):
            chosen.append((j, k))
    return chosen


def count_blocks(changes, m, spacing):
    chosen = [select(changes, c, spacing) for c in (1, 2)]
    totals = [0, 0]
    for start in range(0, len(changes), m):
        rows = range(start, min(start+m, len(changes)))
        local = [[(i, t) for i, t in line
                  if rows[0]-m-spacing <= i <= rows[-1]+m+spacing]
                 for line in chosen]
        hits = {}
        for j in rows:
            k = changes[j]
            if k < 0:
                continue
            # Recover each target using witnesses, sign choices and offsets.
            code = []
            for c in (1, 2):
                i, t, sign, offset = next(
                    (i, t, sign, k-t+sign*c*(j-i))
                    for i, t in local[c-1] for sign in (-1, 1)
                    if abs(k-t+sign*c*(j-i)) < spacing)
                code.append((i, t, sign, offset))
            assert tuple(code) not in hits
            hits[tuple(code)] = (j, k)
        u, v = map(len, local)
        assert len(hits) <= min(m, 4*(2*spacing-1)**2*u*v)
        totals[0] += u
        totals[1] += v
    k1, k2 = map(len, chosen)
    assert totals[0] <= 5*k1 and totals[1] <= 5*k2
    active = sum(k >= 0 for k in changes)
    assert active**2 <= 100*(2*spacing-1)**2*m*k1*k2
    return k1, k2, active


def exercise_counting():
    tested = 0
    for changes in product(range(-1, 3), repeat=7):
        count_blocks(changes, 3, 2)
        tested += 1
    print("exhaustive m=3 M=7 D=2:", tested)
    for m in (17, 257, 1025):
        k1, k2, active = count_blocks(range(m-1, -1, -1), m, 2)
        assert k1 == 1 and k2 == (m+1)//2 and active == m
        print("one level m, K1, K2:", m, k1, k2)


def exercise_charge():
    # Q is fair independent. P gives three perfectly copied time rows.
    # Under Q each selected signed difference has independent centered data
    # and a factor 1+signed difference has mean one.
    m, rows, flip = 3, 3, Q(1, 9)
    mass = Q(0)
    entropy = divergence = 0.
    q = Q(1, 2**((m+1)*rows))
    means = [Q(0), Q(0)]
    for bits in product((-1, 1), repeat=m+1):
        positions = [k for k in range(m) if bits[k] != bits[k+1]]
        p = Q(1, 2)*flip**len(positions)*(1-flip)**(m-len(positions))
        mass += p
        first = positions[0] if positions else -1
        for c in (1, 2):
            number = len(select([first]*rows, c, 1))
            assert 2**number * q <= 1
            means[c-1] += p * number
        entropy -= float(p)*log(p)
        divergence += float(p)*log(p/q)
    assert mass == 1 and abs(entropy+divergence+log(q)) < 1e-12
    assert log(2)*float(max(means)) <= entropy+divergence
    assert log(2)*float(max(means)) > 0
    print(f"weighted toy entropy {entropy:.6f}, divergence {divergence:.6f},"
          f" E K {means[0]} {means[1]}")


def exercise_rates():
    # Moving-band powers. Times and lengths are physical.
    j, m = Q(4, 5), Q(1, 5)
    assert j/2 == 2*m                   # total binary description exponent
    assert m/2 == Q(1, 10)              # sloping line bound
    assert (1-j)/2 == m/2               # squared-difference high band
    assert 1/(1+1/(m/2)) == Q(1, 11)  # A=T^(1/10) boundary in L
    # Spectral checks of the dyadic descent and covariance lower bound.
    for i in range(257):
        z = complex(cos(2*pi*i/257), sin(2*pi*i/257))
        assert abs((1-z)-(1-z*z)/2-(1-z)**2/2) < 1e-14
    late, radius, jn = 128, 16, 16
    for x in (1e-5, 1e-3, .05, .4):
        avg = sum(exp(-abs(i-k)*x)-exp(-(late+i-k)*x)
                  for i in range(jn) for k in range(jn))/jn**2
        assert avg >= exp(-radius*x)-exp(-(late-radius)*x)
    print("entropy, selected, high band, L threshold:",
          j/2, m/2, (1-j)/2, Q(1, 11))
    for power in (8, 16, 32):
        length = 2**power
        p = 1/(length*log(length))
        active = 1-exp(length*log1p(-p))
        ratio = sqrt(length)*active
        print(f"copied telegraph m=2^{power}, sqrt(m) Pr(active)={ratio:.6f}")
    assert not select([-1]*10, 2, 1)
    # Independent thermal collision on the two-level control.
    for z in (Q(0), Q(1, 3), Q(99, 100), Q(1)):
        heat = 1+z
        collision = (1+z*z)/heat**2
        assert 1/heat**2 <= collision <= 1/heat
    print("static count 0, two-level collision bounds OK")


def exercise_runs():
    # First change indices alone suffice. Artificially partition the array
    # through long runs to exercise block endpoints and a short last block.
    m, length, spacing = 512, 8, 2
    changes = [((i // 47) * 31) % m if i % 293 else -1
               for i in range(3*m+91)]
    chosen = [select(changes, c, spacing) for c in (1, 2)]
    groups = 0
    largest = 0
    for start in range(0, len(changes), m):
        stop = min(start+m, len(changes))
        j = start
        uses = {}
        while j < stop:
            k = changes[j]
            end = j+1
            while end < stop and changes[end] == k:
                end += 1
            if k >= 0:
                for first in range(j, end-length+1, length):
                    hits = []
                    for c, witnesses in enumerate(chosen, 1):
                        by_row = {}
                        for r in range(first, first+length):
                            i, t, sign = next(
                                (i, t, sign) for i, t in witnesses
                                for sign in (-1, 1)
                                if abs(k-t+sign*c*(r-i)) < spacing)
                            assert start-m-spacing <= i < stop+m+spacing
                            by_row[i] = (t, sign)
                        assert len(by_row)*2*(2*spacing+1) >= length
                        hits.append(by_row)
                    groups += 1
                    for i, j2 in product(*hits):
                        t, a = hits[0][i]
                        u, b = hits[1][j2]
                        key = (i, j2, a, b)
                        uses.setdefault(key, []).append(first)
                        assert abs((a-2*b)*first-(t+a*i-u-2*b*j2)) < 2*(spacing+2*length)
            j = end
        for starts in uses.values():
            assert starts[-1]-starts[0] <= 4*(spacing+2*length)
            largest = max(largest, len(starts))
    assert groups > 0
    assert Q(1, 5)*Q(2, 3) == Q(2, 15)
    assert 2*(Q(13, 15)-Q(4, 5)) == Q(2, 15)
    assert 1/(1+1/Q(2, 15)) == Q(2, 17)
    print("trimmed run groups, max signed reuse:", groups, largest)
    print("refined moving band 2/15, L threshold 2/17")


if __name__ == "__main__":
    exercise_counting()
    exercise_charge()
    exercise_rates()
    exercise_runs()
