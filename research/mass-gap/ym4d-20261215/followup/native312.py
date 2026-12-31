"""NT312. Exact checks of quaternion, center, observation and rare-event steps."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))


def multiply(q, p):
    a, x, y, z = q
    b, u, v, w = p
    return (a*b-x*u-y*v-z*w, a*u+x*b+y*w-z*v,
            a*v-x*w+y*b+z*u, a*w+x*v-y*u+z*b)


def inverse(q):
    return (q[0], *(-x for x in q[1:]))


def conjugate(q, p):
    return multiply(multiply(q, p), inverse(q))


def negative(q):
    return tuple(-x for x in q)


axes = [tuple(int(i == j) for j in range(4)) for i in range(1, 4)]
g = tuple(Q(i, 15) for i in (2, 4, 6, 13))
assert dot(g, g) == 1
frame = [conjugate(g, p) for p in axes]
a, b, c = [(Q(3, 5), *(Q(4, 5)*t for t in q[1:])) for q in frame]
for p, q, r in [(a, b, c), (b, a, c), (a, g, b)]:
    x, y, z = p[1:], q[1:], r[1:]
    expected = (p[0]*q[0]*r[0]-p[0]*dot(y,z)-q[0]*dot(z,x)
                -r[0]*dot(x,y)-dot(cross(x,y),z))
    assert multiply(multiply(p,q),r)[0] == expected
# Reflection of a frame leaves singles and pairs unchanged but flips a triple.
twisted = [a, b, inverse(c)]
for i, j in combinations(range(3), 2):
    assert multiply(twisted[i],twisted[j])[0] == multiply([a,b,c][i],[a,b,c][j])[0]
assert multiply(multiply(a,b),c)[0] != multiply(multiply(*twisted[:2]),twisted[-1])[0]
# Edge traces determine the rotation in the two local frames. A lift sign escapes.
for u in (g, inverse(g), a, negative(g)):
    for p, q in product((a,b,c), axes):
        mixed = multiply(p,conjugate(u,q))[0]
        assert mixed == p[0]*q[0]-dot(p[1:],conjugate(u,q)[1:])
        assert mixed == multiply(p,conjugate(negative(u),q))[0]
    for w in (g, a, negative(u)):
        norm = sum((x-y)**2 for q in axes for x, y in
                   zip(conjugate(u,q),conjugate(w,q),strict=True))
        assert norm == 8*(1-dot(u,w)**2)
# Trace alone can miss a plaquette sign even with the complete adjoint transport.
t = axes[0]
assert t[0] == negative(t)[0]
assert any(multiply(p,t)[0] != multiply(p,negative(t))[0] for p in frame)


def binary_rank(rows):
    pivots = {}
    for x in rows:
        while x:
            b = x.bit_length()
            if b not in pivots:
                pivots[b] = x
                break
            x ^= pivots[b]
    return len(pivots)


def first_betti(n, dim, periodic):
    # Build the full complexes from elementary cells, with no spanning tree.
    if periodic:
        vertices = set(product(range(n), repeat=dim))
    else:
        vertices = {x for x in product(range(n+1), repeat=dim) if 0 in x or n in x}
    def step(x, i):
        return tuple((v+(i == j)) % n if periodic else v+(i == j)
                     for j, v in enumerate(x))
    edges = {(x, i) for x in vertices for i in range(dim) if step(x,i) in vertices}
    numbers = {e: k for k, e in enumerate(sorted(edges))}
    incidence = {x: 0 for x in vertices}
    for (x, i), k in numbers.items():
        incidence[x] ^= 1 << k
        incidence[step(x,i)] ^= 1 << k
    squares = []
    for x in vertices:
        for i, j in combinations(range(dim), 2):
            face = [(x,i), (x,j), (step(x,i),j), (step(x,j),i)]
            if all(e in edges for e in face):
                squares.append(sum(1 << numbers[e] for e in face))
    return len(edges)-binary_rank(squares)-binary_rank(incidence.values())


assert first_betti(3, 4, False) == 0
assert first_betti(3, 3, True) == 3

# Fourier coefficients of the cubed kernel for n=3, computed by enumeration.
n, p = 3, 3
hist = [0]*(p*(n-1)+1)
for a in product(range(n), repeat=p):
    hist[sum(a)] += 1
weights = [sum(hist[j]*hist[j+k] for j in range(len(hist)-k))
           for k in range(len(hist))]
assert sum(weights)*2-weights[0] == n**(2*p)
# Evaluate the even cosine polynomial against direct complex-power expansion.
for x in (Q(-1), Q(-3,5), Q(0), Q(4,5), Q(1)):
    a, b = Q(1), x
    for k, weight in enumerate(weights):
        real = sum(comb(k, 2*j)*x**(k-2*j)*(x*x-1)**j for j in range(k//2+1))
        assert a == real
        assert abs(Q(weight,weights[0])*a) <= 1
        a, b = b, 2*x*b-a
assert weights[-1] == 1  # cutting the degree by one loses a genuine mode

# Exact asymmetric posterior. Omitting a rare cell based on its marginal
# probability alone loses the relative estimate on a concentrated input.
mu = (Q(999999,10**6), Q(1,10**6))
obs = ((Q(9,10),Q(1,10)),(Q(1,4),Q(3,4)))
f = (Q(-3),Q(400))
zlaw = tuple(sum(mu[x]*obs[x][z] for x in (0,1)) for z in (0,1))
post = tuple(sum(mu[x]*obs[x][z]*f[x] for x in (0,1))/zlaw[z] for z in (0,1))
back = tuple(dot(row,post) for row in obs)
assert dot(mu,back) == dot(mu,f)
assert dot(mu,[x*x for x in back]) < dot(mu,[x*x for x in f])
wrong = tuple(dot(row,[post[z]*zlaw[z] for z in (0,1)]) for row in obs)
assert dot(mu,wrong) != dot(mu,f)
rare = (0,1)
assert dot(mu,rare) > 0 and dot(mu,[rare[0],0]) == 0

# A gapped sign, a sequence approaching zero energy, a hidden static copy.
for lag in (1,4,9):
    visible = Q(1,2)**lag
    assert max(visible,1) == 1 > visible
    slow = [Q(k,k+1)**lag for k in (2,10,1000)]
    assert visible < slow[0] < slow[1] < slow[2] < 1
print("NT312 exact frame, lift, topology, observation and posterior controls passed")
