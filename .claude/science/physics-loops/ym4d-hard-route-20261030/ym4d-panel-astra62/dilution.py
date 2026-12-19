"""Finite falsifiers for the signed vertex-dilution bound at Wilson beta=1."""
import itertools
import math
import resource
import sys
from collections import Counter
from fractions import Fraction as F

SCALE = 10**45
ONE = (SCALE, SCALE)
ZERO = (0, 0)
DEGREE = 7


def guard_memory():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    if peak >= 2_000_000_000:
        raise MemoryError("2 GB limit")


def ceil(x):
    return -((-x.numerator) // x.denominator)


def enclose(lo, hi):
    return math.floor(lo * SCALE), ceil(hi * SCALE)


def pos_product(a, b):
    assert a[0] >= 0 and b[0] >= 0
    return a[0] * b[0] // SCALE, -(-a[1] * b[1] // SCALE)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def times(k, a):
    return (k*a[0], k*a[1]) if k >= 0 else (k*a[1], k*a[0])


def bessel(n):
    term = F(1, 2**n * math.factorial(n))
    total = term
    for k in range(1, 31):
        term /= 4*k*(n+k)
        total += term
    following = term / (4*31*(31+n))
    return total, total + 2*following


def ratios(nmax):
    den_lo, den_hi = bessel(1)
    r = [ONE]
    for n in range(1, nmax+1):
        lo, hi = bessel(n+1)
        r.append(enclose(lo/den_hi, hi/den_lo))
    return r


def log_near_one(z):
    lo, hi = (F(x-SCALE, SCALE) for x in z)
    assert 0 <= lo <= hi < F(1, 20)
    def partial(y, order):
        return sum((-1)**(j-1)*y**j/j for j in range(1, order+1))
    return enclose(partial(lo, 16), partial(hi, 17))


def cap_log_moments():
    r = ratios(4*DEGREE)
    cap = []
    for n in range(DEGREE+1):
        coeff = ONE
        for _ in range(5):
            coeff = pos_product(coeff, r[n])
        cap.append(times(n+1, coeff))
    # Sup tail of the character series. The consecutive-term ratio is < 1/2.
    first = DEGREE+1
    error = 2*(first+1)**2 * (F(1, 2**first*math.factorial(first+1)))**5
    power = [ONE]
    logs = [ZERO]
    moments = [ONE]
    for m in range(1, 5):
        result = [ZERO] * (len(power)+DEGREE)
        for j, u in enumerate(power):
            for n, v in enumerate(cap):
                product = pos_product(u, v)
                for h in range(abs(n-j), n+j+1, 2):
                    result[h] = add(result[h], product)
        power = result
        # Under the one-face normalized weight, E(chi_j) = (j+1) r_j.
        moment = ZERO
        for j, coeff in enumerate(power):
            moment = add(moment, times(j+1, pos_product(coeff, r[j])))
        # Coefficients of omitted characters and their integrated products
        # are nonnegative. Both full and truncated cap kernels have sup < 2.
        moment = add(moment, (0, ceil(SCALE * m * 2**(m-1) * error)))
        moments.append(moment)
        logs.append(log_near_one(moment))
    return moments, logs


def triangle_difference(moments, logs):
    r = ratios(6)
    lo, hi = (F(x, SCALE) for x in r[2])
    longitudinal = (1+3*lo)/4, (1+3*hi)/4
    transverse = (1-longitudinal[1])/3, (1-longitudinal[0])/3
    # A dot product for each edge of a triangle integrates to tr(M^3).
    trace_lo = longitudinal[0]**3 + 3*transverse[0]**3
    trace_hi = longitudinal[1]**3 + 3*transverse[1]**3
    c_lo, c_hi = (4*F(x, SCALE)**4 for x in r[1])
    # Bound the sup norm of the remainder in K_4 - 1 - c <u,v>.
    tail = sum((n+1)**2*F(r[n][1], SCALE)**4 for n in range(2, 7))
    tail += 2*8**2*F(1, 2**7*math.factorial(8))**4
    error = 3*tail*(c_hi+tail)**2
    triple = enclose(c_lo**3 * trace_lo - error, c_hi**3 * trace_hi + error)
    two_minus_one = add(moments[2], times(-1, moments[1]))
    triangle = add(add(ONE, times(3, two_minus_one)), triple)
    return add(log_near_one(triangle), times(3, add(logs[1], times(-1, logs[2]))))


def classify_tesseract():
    axes = [1, 2, 4, 8]
    faces = []
    for a, b in itertools.combinations(axes, 2):
        for v in range(16):
            if v & (a | b):
                continue
            vertices = (v, v+a, v+b, v+a+b)
            edges = (tuple(sorted(e)) for e in (
                (v, v+a), (v, v+b), (v+a, v+a+b), (v+b, v+a+b)))
            faces.append((sum(1 << x for x in vertices), tuple(edges)))
    facets = [sum(1 << x for x in range(16) if (x & a) == s)
              for a in axes for s in (0, a)]
    bent = {a | b for a, b in itertools.combinations(facets, 2) if a & b}
    counts = Counter()
    for mask in range(1 << 16):
        if not 8 <= mask.bit_count() <= 12:
            continue
        if mask % 512 == 0:
            guard_memory()
        core = [(vertices, edges) for vertices, edges in faces
                if vertices & mask == vertices]
        while core:
            degrees = Counter(e for _, edges in core for e in edges)
            surviving = [(v, edges) for v, edges in core
                         if all(degrees[e] >= 2 for e in edges)]
            if len(surviving) == len(core):
                break
            core = surviving
        used = 0
        for vertices, _ in core:
            used |= vertices
        if used == mask:
            kind = "cube" if mask in facets else "bent" if mask in bent else "other"
            counts[(mask.bit_count(), kind)] += 1
    return counts


def report(label, k, a, volume):
    budget = F(volume, 256) * F(4, 5)**(k-8)
    ratio = F(max(abs(a[0]), abs(a[1])), SCALE) / budget
    def integer_box(digits):
        unit = 10**digits
        return math.floor(F(a[0]*unit, SCALE)), ceil(F(a[1]*unit, SCALE))
    lo, hi = integer_box(18)
    print(f"{label:<13} k={k:2}  10^18 a in [{lo}, {hi}]"
          f"  |a|/budget <= {ceil(10**6*ratio)}/10^6")
    if ratio > 1:
        lower = min(abs(a[0]), abs(a[1])) if a[0]*a[1] > 0 else 0
        raise ValueError("rejected" if F(lower, SCALE) > budget else "inconclusive")


def main():
    shapes = classify_tesseract()
    print("tesseract masks with every site in the peeled core:", sorted(shapes.items()))
    assert shapes == {(8, "cube"): 8, (12, "bent"): 24}
    moments, logs = cap_log_moments()
    diffs = [ZERO]
    for j in range(1, 5):
        d = ZERO
        for i in range(j+1):
            d = add(d, times((-1)**(j-i)*math.comb(j, i), logs[i]))
        diffs.append(d)
    for m in range(1, 5):
        for j in range(1, m+1):
            report(f"{m}-cap", 4+4*j, times(math.comb(m, j), diffs[j]), 4+4*m)
    report("torus/site", 8, times(4, diffs[1]), 1)
    for k in (9, 10, 11):
        report("torus/site", k, ZERO, 1)
    report("torus/site", 12, times(36, diffs[2]), 1)
    report("3-seam loop", 14, triangle_difference(moments, logs), 14)
    guard_memory()


if __name__ == "__main__":
    main()
