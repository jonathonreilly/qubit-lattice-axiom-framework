"""Exact finite contractions for all positive cube profiles of Taylor degree at most 12."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial, prod
from operator import mul


@lru_cache(None)
def matchings(n):
    def build(remaining):
        if not remaining:
            yield ()
            return
        first, *rest = remaining
        for i, partner in enumerate(rest):
            for tail in build(rest[:i] + rest[i+1:]):
                yield ((first, partner),) + tail

    result = []
    for pairs in build(range(n)):
        mates = list(range(n))
        for i, j in pairs:
            mates[i], mates[j] = j, i
        result.append(tuple(mates))
    return tuple(result)


def loop_weight(left, right):
    seen = set()
    weight = 1
    for i in range(len(left)):
        if i in seen:
            continue
        weight *= 2
        while i not in seen:
            seen.update((i, left[i]))
            i = right[left[i]]
    return weight


@lru_cache(None)
def gram_values(n):
    pair = matchings(n)
    return tuple(loop_weight(left, right) for left in pair for right in pair)


def flatten(shape, indices):
    pos = 0
    for width, i in zip(shape, indices):
        pos = width * pos + i
    return pos


def axes(dims, indices):
    return product(*(range(dims[v]) for v in indices))


def sliced_rows(dims, factor, outer, common):
    variables, values = factor
    shape = tuple(dims[v] for v in variables)
    order = outer + common
    offsets = tuple(order.index(v) for v in variables)
    rows = []
    for out_index in axes(dims, outer):
        row = []
        for in_index in axes(dims, common):
            index = out_index + in_index
            row.append(values[flatten(shape, (index[i] for i in offsets))])
        rows.append(row)
    return rows


def contract(dims, factors):
    scalar = 1
    active = []
    for variables, values in factors:
        if variables:
            active.append((variables, values))
        else:
            scalar *= values[0]
    while active:
        choices = []
        for a, b in combinations(range(len(active)), 2):
            lhs, rhs = active[a][0], active[b][0]
            common = tuple(v for v in lhs if v in rhs)
            if common:
                cost = prod(dims[v] for v in set(lhs + rhs))
                choices.append((cost, a, b, common))
        _, a, b, common = min(choices)
        rhs, lhs = active.pop(b), active.pop(a)
        lv = tuple(v for v in lhs[0] if v not in common)
        rv = tuple(v for v in rhs[0] if v not in common)
        left = sliced_rows(dims, lhs, lv, common)
        right = sliced_rows(dims, rhs, rv, common)
        values = [sum(map(mul, x, y)) for x in left for y in right]
        if lv or rv:
            active.append((lv + rv, values))
        else:
            scalar *= values[0]
    return scalar


# Face 2*i + s has coordinate i fixed to s. Slot labels persist along every edge.
edges = [(v, v + (1 << axis)) for v in range(8) for axis in range(3)
         if not v & (1 << axis)]
sides = [tuple(2*i + ((a >> i) & 1) for i in range(3)
               if ((a ^ b) & (1 << i)) == 0) for a, b in edges]


def canonical(k):
    return tuple(n for pair in sorted(tuple(sorted(k[i:i+2])) for i in (0, 2, 4))
                 for n in pair)


def even_links(k):
    return len({n % 2 for n in k}) == 1


@lru_cache(None)
def unrestricted(k):
    if not even_links(k):
        return 0
    dims, factors = {}, []
    legs = [[] for _ in range(8)]
    for e, ((v, w), adjacent) in enumerate(zip(edges, sides)):
        occurrences = [(p, i) for p in adjacent for i in range(k[p])]
        n = len(occurrences)
        pair = matchings(n)
        if len(pair) > 1:
            variables = (2*e, 2*e+1)
            for var in variables:
                dims[var] = len(pair)
        else:
            variables = ()
        factors.append((variables, gram_values(n)))
        for end, vertex in enumerate((v, w)):
            legs[vertex].append((2*e+end, occurrences, pair))

    for incident in legs:
        variables = tuple(var for var, _, pair in incident if len(pair) > 1)
        corner, previous = [], {}
        for _, occurrences, _ in incident:
            for label in occurrences:
                i = len(corner)
                corner.append(i)
                if label in previous:
                    j = previous.pop(label)
                    corner[i], corner[j] = j, i
                else:
                    previous[label] = i
        assert not previous
        values = []
        for states in axes(dims, variables):
            endpoint = []
            for var, _, pair in incident:
                index = states[variables.index(var)] if var in variables else 0
                offset = len(endpoint)
                endpoint.extend(offset + i for i in pair[index])
            values.append(loop_weight(corner, endpoint))
        factors.append((variables, values))
    return contract(dims, factors)


@lru_cache(None)
def joined(k):
    total = unrestricted(k)
    if not total or not any(k):
        return 0
    b = next(i for i, n in enumerate(k) if n)
    for u in product(*(range(n+1) for n in k)):
        if u == k or not u[b] or not even_links(u):
            continue
        choices = prod(comb(n - (i == b), m - (i == b))
                       for i, (n, m) in enumerate(zip(k, u)))
        rest = canonical(tuple(n-m for n, m in zip(k, u)))
        total -= choices * joined(canonical(u)) * unrestricted(rest)
    return total


def coefficient(k):
    den = prod(factorial((k[p]+k[q])//2 + 1)**2 for p, q in sides)
    return Fraction(joined(canonical(k)), den)


profiles = sorted({canonical(k) for k in product((1, 3, 5, 7), repeat=6)
                   if sum(k) <= 12} | {(2,)*6}, key=lambda k: (sum(k), k))
assert len(profiles) == 11
print("Opposite face pairs | connected absolute coefficient before face factors")
for profile in profiles:
    value = coefficient(profile)
    if sum(profile) == 6:
        assert value == Fraction(1, 16)
    if sum(profile) == 8:
        assert value == Fraction(21590, 2187*16)
    if profile == (1, 1, 1, 1, 3, 3):
        assert value == Fraction(21590, 2187)**2 / 16
    print(" ".join(f"{profile[i]},{profile[i+1]}" for i in (0, 2, 4)), "|", value)
