"""Exact checks of the finite Fourier claims. No Wilson data are used."""
from collections import Counter
from itertools import combinations

# For each n list a putative element of order n-1 and the distinct
# prime divisors of n-1. Everything, including the factor lists, is checked.
certificate = {
    36893488147419104219: (2, (2, 18446744073709552109)),
    18446744073709552109: (2, (2, 17, 47, 17467, 330441535519)),
    17: (3, (2,)), 47: (5, (2, 23)), 23: (5, (2, 11)),
    11: (2, (2, 5)), 5: (2, (2,)),
    17467: (3, (2, 3, 41, 71)), 3: (2, (2,)),
    41: (6, (2, 5)), 71: (7, (2, 5, 7)), 7: (3, (2, 3)),
    330441535519: (6, (2, 3, 55073589253)),
    55073589253: (2, (2, 3, 11, 5039, 82799)),
    5039: (11, (2, 11, 229)), 229: (6, (2, 3, 19)),
    19: (2, (2, 3)), 82799: (13, (2, 41399)),
    41399: (7, (2, 7, 2957)), 2957: (2, (2, 739)),
    739: (3, (2, 3, 41)),
}
certified = {2}
for n, (g, factors) in sorted(certificate.items()):
    assert pow(g, n-1, n) == 1
    remaining = n-1
    for ell in factors:
        assert ell in certified and remaining % ell == 0
        while remaining % ell == 0:
            remaining //= ell
        assert pow(g, (n-1)//ell, n) != 1
    assert remaining == 1
    # An element of order n-1 forces every nonzero residue to be a unit.
    certified.add(n)
prime = max(certified)
assert (prime-1)//2 in certified and prime > 2**65


def fourier_counts(p, labels):
    # H(a) is represented by an integral vector of coefficients of zeta^j.
    # All vectors here have the same total. Two evaluate equally iff they
    # coincide, since the sole rational relation is the all-ones vector.
    unit = range(1, p)
    values = {}
    for a in unit:
        vector = [0]*p
        for ell in unit:
            inv = pow(ell, -1, p)
            for b in labels:
                vector[(b*inv-a*ell) % p] += 1
        values[a] = tuple(vector)
    return values


def verify(p):
    unit = set(range(1, p))
    n = p-1
    squares = {x*x % p for x in unit}
    for ell in unit:
        assert {b*ell % p for b in squares} == {
            b*pow(ell, -1, p) % p for b in squares}
    values = fourier_counts(p, [1, 2, 2, p-1])
    for a in unit:
        for u in unit:
            assert all(values[a][i] == values[u*u*a % p][u*i % p]
                       for i in range(p))
    if p % 4 != 3:
        return 0
    d = next(j for j in range(2, n//2 + 1) if n//2 % j == 0)
    subgroup = {pow(i, d, p) for i in unit}
    assert p-1 in subgroup and len(subgroup) == n//d
    coset = {min(unit-subgroup)*i % p for i in subgroup}
    values = fourier_counts(p, subgroup)
    assert not (coset & subgroup) and len({values[a] for a in coset}) == 1

    tested = 0
    for size in range(1, n//2):
        for half in combinations(range(1, n//2+1), size):
            labels = set(half) | {p-b for b in half}
            counts = Counter(fourier_counts(p, labels).values())
            assert len(set(counts.values())) == 1
            assert max(counts.values()) <= n//d
            tested += 1
    return tested


for h in range(2, 1001):
    cluster = h//2+1
    assert 4*cluster*(cluster-1) >= h*(h-1)
tested = sum(verify(p) for p in (5, 7, 11, 13, 17, 19, 23))
print("Certified safe prime", prime)
print("Passed conjugacy, boundary and orbit checks with", tested,
      "proper nonempty symmetric supports.")
