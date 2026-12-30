"""Finite checks for the cubic Z2 Wilson control. Python 3 and NumPy."""
import numpy as np

# Each of the 24 directed positive links is a separate bit.
V = range(8)
axes = range(3)


def edge(v, i):
    return 1 << (3*v + i)


faces = [edge(v, i) ^ edge(v ^ (1 << i), j) ^
         edge(v ^ (1 << j), i) ^ edge(v, j)
         for v in V for i in axes for j in axes if j > i]
assert len(set(faces)) == 24 and all(f.bit_count() == 4 for f in faces)
seams = [sum(edge(v, i) for v in V if not (v & (1 << i))) for i in axes]
stars = [sum(edge(v, i) | edge(v ^ (1 << i), i) for i in axes) for v in V]
G = {0}
for star in stars:
    G |= {h ^ star for h in G}
assert len(G) == 128 and min(h.bit_count() for h in G if h) == 6


def combine(g, words):
    out = 0
    for i, w in enumerate(words):
        if (g >> i) & 1:
            out ^= w
    return out


for g in V:
    counts = [(combine(g, seams) ^ h).bit_count() for h in G]
    assert min(counts) == 4*g.bit_count()
    assert counts.count(4) == (2 if g.bit_count() == 1 else 0)

# Tree paths from vertex 0, then cycle coordinates on the gauge quotient.
paths = [0]
tree = 0
for v in range(1, 8):
    u = v & (v-1)
    link = edge(u, (v ^ u).bit_length()-1)
    paths.append(paths[u] ^ link)
    tree |= link
chords = [3*v+i for v in V for i in axes if not (edge(v, i) & tree)]
basis = [paths[e//3] ^ (1 << e) ^ paths[(e//3) ^ (1 << (e % 3))]
         for e in chords]
assert len(basis) == 17


def contract(x, words):
    return sum(((x & w).bit_count() & 1) << j for j, w in enumerate(words))


def cycle_bits(x):
    return contract(x, [1 << e for e in chords])


assert all(contract(star, basis) == 0 for star in stars)
assert all(combine(cycle_bits(f), basis) == f for f in faces)
N = 1 << len(chords)
idx = np.arange(N)
par = np.array([i.bit_count() & 1 for i in range(N)])
a = sum(par[idx & cycle_bits(f)] for f in faces)
flats = np.array([contract(combine(g, seams), basis) for g in V])
assert sorted(flats) == np.flatnonzero(a == 0).tolist()
assert a[a > 0].min() == 4
assert all(np.array_equal(a[idx ^ j], a) for j in flats)

# Exhaust all allowable erased sets and detour all three generating loops.
stars_of_link = [[f for f in faces if f & (1 << j)] for j in range(24)]
forbidden = [0]*24
for j, near in enumerate(stars_of_link):
    assert len(near) == 4
    for f in near:
        forbidden[j] |= f


def separated(available, selected=0):
    yield selected
    while available:
        e = available & -available
        available ^= e
        yield from separated(available & ~forbidden[e.bit_length()-1], selected | e)


loops = [edge(0, i) | edge(1 << i, i) for i in axes]
examples = []
n = 0
for D in separated((1 << 24)-1):
    n += 1
    for i, loop in enumerate(loops):
        w = loop
        for j in range(24):
            if loop & D & (1 << j):
                w ^= stars_of_link[j][0]
        assert w & D == 0
        assert contract(w, seams) == 1 << i
        assert combine(cycle_bits(w), basis) == w
        if i == 0 and w != loop:
            examples.append(w)
assert examples and n == 745
# Negative control. Erasing an entire seam makes the two opposite
# holonomy classes indistinguishable even on flat inputs.
bad = seams[0]
assert any((bad & f).bit_count() > 1 for f in faces)
assert contract(bad, loops) == 1 and contract(bad, faces) == 0
# Exhaust all gauge-invariant sign monomials in the retained links.
# Each Fourier monomial in the sought class must touch the deleted cut.
touch = np.zeros(N, dtype=bool)
for j in range(24):
    if bad & (1 << j):
        touch |= par[idx & contract(1 << j, basis)].astype(bool)
twisted = par[idx & contract(bad, basis)].astype(bool)
assert twisted.sum() == N//2 and not (twisted & ~touch).any()
print("orbits, flats, separated sets", N, len(flats), n)

# Kernel on the quotient by XOR convolution. Every Fourier character is
# a cycle in the original 24-bit space. Its weight gives the eigenvalue.
wt = sum(par[idx & contract(1 << j, basis)] for j in range(24))


def hadamard(y):
    y = y.copy()
    step = 1
    while step < N:
        blocks = y.reshape(-1, 2*step)
        left, right = blocks[:, :step], blocks[:, step:]
        old = left.copy()
        left += right
        right[:] = old-right
        step *= 2
    return y


def scan(r):
    z = 1./r
    diag = z**(a//2)
    freq = (1-z)**wt * (1+z)**(24-wt)
    kernel = hadamard(freq)/N
    for g, f in enumerate(flats):
        val = sum(z**(combine(g, seams) ^ h).bit_count() for h in G)
        assert abs(kernel[f]-val) < 1e-13

    def apply(y):
        return diag*hadamard(freq*hadamard(diag*y))/N

    # One trial per weight, using cubic symmetry. Four power steps suppress
    # the excited block. Check the residual rather than assuming convergence.
    vectors = []
    levels = []
    for k in (0, 1, 3, 7):
        y = np.zeros(N)
        y[flats] = 1-2*par[np.arange(8) & k]
        for _ in range(4):
            y = apply(y)
            y /= np.sqrt(y @ y)
        image = apply(y)
        levels.append(y @ image)
        assert np.max(abs(image-levels[-1]*y)) < 1e-11
        vectors.append(y)
    psi, odd = vectors[:2]
    detour = 1-2*par[idx & cycle_bits(examples[0])]
    template = psi*detour
    overlap = template @ odd
    residual = odd-template/overlap
    assert abs(residual @ odd) < 1e-12
    assert residual @ residual < 200*z**6
    scaled = (1-np.array(levels[1:])/levels[0])/z**4
    price = psi[a > 0] @ psi[a > 0]/z**6
    print("r, scaled gaps, defect", r, np.round(scaled, 6), round(price, 6))
    return scaled, price


for r in (16, 32, 64):
    gaps, defect = scan(r)
assert np.allclose(gaps, [4, 8, 12], rtol=0.003)
assert abs(defect-24) < 0.2
