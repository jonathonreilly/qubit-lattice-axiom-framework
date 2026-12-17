"""Exact finite controls for SHL44. No Wilson sampling."""
from fractions import Fraction as Q
from itertools import combinations, product

# Cochain test on a finite periodic lattice, forward exterior differential
# and its counting adjoint. An incorrect sign breaks the cross-term.
side = 3
sites = list(product(range(side), repeat=4))
faces = list(combinations(range(4), 2))
triples = list(combinations(range(4), 3))


def shift(x, axis, step):
    y = list(x)
    y[axis] = (y[axis] + step) % side
    return tuple(y)


def diff(f, x, axis, step):
    return f.get(shift(x, axis, step), 0) - f.get(x, 0)


h = {(1,): {(0, 0, 0, 0): 2}}
ell = {(0, 1, 2): {(0, 0, 2, 0): 3}}
exact = {}
coexact = {}
for x, I in product(sites, faces):
    i, j = I
    exact[x, I] = diff(h.get((j,), {}), x, i, 1) - diff(h.get((i,), {}), x, j, 1)
    coexact[x, I] = sum(
        (-1) ** J.index(k) * diff(ell.get(J, {}), x, k, -1)
        for J in triples for k in J if tuple(a for a in J if a != k) == I
    )
cross = sum(v * coexact[key] for key, v in exact.items())
changed = sum((-1 if key[1] == (0, 1) else 1) * v * coexact[key]
              for key, v in exact.items())
assert cross == 0 and changed != 0
print("cochain cross term, reversed one face sign:", cross, changed)

# The final tree extension follows the reflected reverse link exactly.
# Signed edge symbols A,B,C,D in boundary order for the positive face.
def reduce_word(word):
    output = []
    for a in word:
        if output and output[-1] == -a:
            output.pop()
        else:
            output.append(a)
    return tuple(output)


forward = (1, 2, -3, -4)
inverse = tuple(-a for a in reversed(forward))
reflected = (-1, 4, 3, -2)
assert reduce_word((-1,) + inverse + (1,)) == reflected
assert reduce_word((-1,) + forward + (1,)) != reflected
for r in (2, 4, 8):
    selected = list(product(range(0, r, 2), repeat=4))
    assert 16 * len(selected) == r**4
    for x, i in product(selected, range(4)):
        y = tuple(q + (j == i) for j, q in enumerate(x))
        assert all(0 <= q < r for q in y)
        assert tuple(q - q % 2 for q in y) == x
        assert [j for j, q in enumerate(y) if q % 2] == [i]
print("parity cells and reflected path sign: exact")

# Check the conditional tripling inequality before expectations. The
# alternative difference has zero expectation under a constant law.
atoms = (-7, -2, 0, 1, 5)
for x, y, z in product(atoms, repeat=3):
    assert 2 * abs(x) <= abs(x+y) + abs(x+z) + abs(y+z)
assert 2 * abs(5) > 3 * abs(5-5)

# z*g(z) >= |z|-1 by squaring for |z|>=1. Squaring is exact there.
for k in range(4, 100):
    z = Q(k, 4)
    assert z**4 >= (z-1)**2 * (1+z*z)
assert 4**4 < (4-1)**2 * 4 * (1+4**2)  # halving g loses the bound
print("reflection triples, saturation checks:", len(atoms)**3, 96)

# A zero-total dipole gains an inverse distance. For a model k_3
# and a cutoff difference 1/D the cell sum tends to zero. A point
# source (nonzero total) would leave it exactly one.
for D in (8, 16, 32, 64):
    dipole = D**4 * (Q(1, D**3) - Q(1, (D+1)**3)) / D
    monopole = D**4 * Q(1, D**3) / D
    assert 0 < dipole < Q(3, D) and monopole == 1
    assert monopole / D**2 == Q(1, D**2)

for delta in (Q(0), Q(1, 200)):
    a, b = Q(37, 36) - delta, Q(5, 6) - delta/4
    powers = (3*(a-b)+b/2-1, a-b+b*Q(9, 10)-1, 5*(a-b)-1,
              3*a-5*b/2-1)
    assert powers == (-19*delta/8, -Q(1, 18)-39*delta/40,
                      -Q(1, 36)-15*delta/4, -19*delta/8)
    assert (max(powers) < 0) == (delta > 0)
    print("delta", delta, "score and tree powers", *(str(p) for p in powers))
