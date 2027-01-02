"""Rational enclosures on the two-square ladder and the one-step spatial cube."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial, isqrt, prod

Z = Q(101, 100)
BETA = Q(4, 5)
CUTOFF = 7


@lru_cache(None)
def bessel(order, beta):
    x = beta / 2
    term = x**order / factorial(order)
    total = term
    for j in range(1, 17):
        term *= x*x / (j*(j + order))
        total += term
    next_term = term*x*x / (17*(17 + order))
    return total, total + next_term / (1 - x*x/(18*(18 + order)))


@lru_cache(None)
def multiplier(k, beta=BETA):
    if k == 0:
        return Q(1), Q(1)
    a, b = bessel(k + 1, beta)
    c, d = bessel(1, beta)
    return a/d, b/c


def decimal(q, digits, upper=False):
    scale = 10**digits
    numerator = q.numerator * scale
    scaled = -(-numerator // q.denominator) if upper else numerator // q.denominator
    return f"{scaled//scale}.{scaled%scale:0{digits}d}"


def square_root(q, upper=False):
    scale = 10**18
    a = isqrt(q.numerator * scale**2 // q.denominator)
    if upper and a*a*q.denominator != q.numerator*scale**2:
        a += 1
    return Q(a, scale)


def ladder():
    ends = []
    for side in (0, 1):
        total = Q(0)
        for p, q in product(range(1, CUTOFF + 1), repeat=2):
            inner = sum((c + 1)*multiplier(c)[side]
                        for c in range(abs(p-q), p+q+1, 2) if c)
            total += ((p+1)*(q+1)*multiplier(p)[side]**5
                      * multiplier(q)[side]**5 * inner)
        ends.append(Z**7 * total)
    u = Q(1, 5**5)
    series = u*(2-u)/(1-u)**2
    tail = u**(CUTOFF+1)*((CUTOFF+2)-(CUTOFF+1)*u)/(1-u)**2
    ends[1] += Z**7 * 2*series*tail*Q(9, 16)
    return ends


def cube_geometry():
    sites = list(product(range(2), repeat=3))
    edges = [(i, j) for i, x in enumerate(sites) for j, y in enumerate(sites)
             if i < j and sum(a != b for a, b in zip(x, y)) == 1]
    faces_at = [{2*axis + bit for axis, bit in enumerate(x)} for x in sites]
    edge_faces = [faces_at[i] & faces_at[j] for i, j in edges]
    incident = [[a for a, ends in enumerate(edges) if v in ends] for v in range(8)]
    return edges, faces_at, edge_faces, incident


def high_support(occupied, edges):
    if 0 not in occupied:
        return False
    vertices = {v for a in occupied for v in edges[a]}
    m = len(occupied)
    if 10000*(m-len(vertices)) <= m:
        return False
    if any(sum(v in edges[a] for a in occupied) < 2 for v in vertices):
        return False
    reached = {edges[0][0]}
    while True:
        more = {v for a in occupied if reached.intersection(edges[a]) for v in edges[a]}
        if more <= reached:
            return reached == vertices
        reached |= more


def vertex_norm(face_count, triplet_count):
    if face_count == 0:
        return Q(1)
    if face_count == 1:
        return Q(2)
    if face_count == 2:
        return Q(1 + 2*triplet_count)
    return (Q(1, 2), Q(0), Q(3, 2), Q(3))[triplet_count]


def cube_coefficients():
    edges, faces_at, edge_faces, incident = cube_geometry()
    all_masks = {frozenset(a for a in range(12) if mask >> a & 1)
                 for mask in range(1, 1 << 12, 2)}
    high = {occ for occ in all_masks if high_support(occ, edges)}
    coefficients = defaultdict(Q)
    seen = set()
    for active in product(range(2), repeat=6):
        selected = {f for f in range(6) if active[f]}
        singles = {a for a, faces in enumerate(edge_faces) if len(faces & selected) == 1}
        doubles = [a for a, faces in enumerate(edge_faces) if faces <= selected]
        sector_sum = Q(0)
        for bits in product(range(2), repeat=len(doubles)):
            triplets = {a for a, bit in zip(doubles, bits) if bit}
            occupied = frozenset(singles | triplets)
            local = prod(vertex_norm(len(faces & selected), len(triplets.intersection(star)))
                         for faces, star in zip(faces_at, incident))
            norm_squared = local / (2**len(singles) * 3**len(triplets))
            sector_sum += norm_squared
            if occupied not in high or not norm_squared:
                continue
            labels = (frozenset(singles), frozenset(triplets))
            assert labels not in seen
            seen.add(labels)
            key = (len(selected), len(singles), len(triplets))
            coefficients[key] += norm_squared
        # Independent face sewing of the norm of this single magnetic monomial.
        # The character square is chi_0 + chi_2 on each selected face.
        assert sector_sum == (1 + Q(1, 81) if len(selected) == 6 else 1)
    return high, seen, coefficients


def cube_norm(side):
    # Integral of M is the sphere partition function with six identical faces.
    t = [multiplier(k)[side] for k in range(CUTOFF + 1)]
    answer = sum((k+1)**2 * v**6 for k, v in enumerate(t))
    if side:
        answer += Q(4, 5**6)**(CUTOFF+1)/(1-Q(4, 5**6))
    return answer


def cube_remainder():
    # ||M - M1|| squared via three sphere partition functions.
    b = bessel(1, BETA)
    b2 = bessel(1, 2*BETA)
    mean_square_hi = BETA * b2[1] / (4*b[0]**2)
    # At 2 beta, successive ratios are <= (4/5)/(k+2) <= 2/5.
    ratio = Q(4) * Q(2, 5)**6
    tail = ratio**(CUTOFF+1)/(1-ratio)
    full_hi = mean_square_hi**6 * (
        sum((k+1)**2 * multiplier(k, 2*BETA)[1]**6 for k in range(CUTOFF+1)) + tail)
    t_hi = multiplier(1)[1]
    truncated_hi = ((1+4*t_hi**2)**6 + 4*(2*t_hi)**6
                    + 9*(4*t_hi**2/3)**6)
    cross_lo = Q(0)
    t_lo = multiplier(1)[0]
    for k in range(CUTOFF+1):
        coeff = (k+1)*multiplier(k)[0] + 2*t_lo*(k+2)*multiplier(k+1)[0]
        if k:
            coeff += 2*t_lo*k*multiplier(k-1)[0]
        cross_lo += (k+1)**2 * (coeff/(k+1))**6
    return full_hi + truncated_hi - 2*cross_lo


def cube():
    high, seen, coefficients = cube_coefficients()
    bounds = []
    for side in (0, 1):
        t, r = multiplier(1)[side], multiplier(2)[side]
        bounds.append(sum(c*(2*t)**(2*f)*(Z*t)**s*(Z*r)**q
                          for (f, s, q), c in coefficients.items()))
    # Every high support has m>=7 and a trivalent vertex, hence an even positive spin.
    max_weight = (Z*multiplier(1)[1])**6 * Z*multiplier(2)[1]
    error = square_root(max_weight * cube_remainder(), upper=True)
    lo = (max(Q(0), square_root(bounds[0]) - error)/cube_norm(1))**2
    hi = ((square_root(bounds[1], upper=True) + error)/cube_norm(0))**2
    print("cube: rooted high supports", len(high), "nonzero truncated sectors", len(seen))
    print("cube: weighted truncated norm squared (before vacuum normalization)",
          decimal(bounds[0], 15), decimal(bounds[1], 15, upper=True))
    print("cube: upper bound on omitted weighted norm", decimal(error, 12, upper=True))
    return lo, hi


if __name__ == "__main__":
    for name, test in (("ladder", ladder), ("cube", cube)):
        lower, upper = test()
        print(name, "full marked sum", decimal(lower, 15), decimal(upper, 15, upper=True))
        assert 0 <= lower <= upper <= Q(239, 1000)
