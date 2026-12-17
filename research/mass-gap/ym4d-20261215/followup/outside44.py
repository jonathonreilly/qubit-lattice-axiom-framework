"""OT44. Small exact quaternion and spectral controls. No sampled trajectories."""
from fractions import Fraction as F
from itertools import product
from math import exp


def mul(p, q):
    a, b, c, d = p
    w, x, y, z = q
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
            a*y+c*w+d*x-b*z, a*z+d*w+b*y-c*x)


def word(*args):
    r = (1, 0, 0, 0)
    for q in args:
        r = mul(r, q)
    return r


def inv(q):
    return (q[0], *(-x for x in q[1:]))


def norm(q):
    return sum(x*x for x in q)


basis = [tuple(int(i == j) for j in range(4)) for i in range(4)]
one, i, j, k = basis
u = (F(2, 7), F(-3, 7), F(6, 7), 0)
v = (F(1, 2), F(1, 2), F(1, 2), F(-1, 2))


def test(q, A, B, C):
    a, b, c, d = q
    def diff(q1, q2, q3, q4):
        return tuple(x-y for x, y in zip(word(q1, A, q2, B, q3, C, q4),
                                          word(q1, q2, q3, q4)))
    delta = diff(*q)
    t = l = r = 0
    for h, g in product(basis[1:], repeat=2):
        t += diff(mul(h, a), b, c, mul(d, g))[0]**2
        l += diff(mul(h, a), mul(g, b), c, d)[0]**2
        r += diff(a, b, mul(c, g), mul(d, h))[0]**2
    assert t == 2*norm(delta)+delta[0]**2
    # Projection discards at most one singular direction. The repair by
    # P'-P costs squared norm at most 3 |P'-P|^2 in the sharper estimate.
    assert 4*norm(A[1:]) <= 2*l+3*t
    assert 4*norm(C[1:]) <= 2*r+3*t
    return t, l, r


for h, g in product([one, i, j, k, u, v], repeat=2):
    assert norm(h) == 1
    test([u, h, inv(v), k], g, v, inv(h))
t, l, r = test([one]*4, i, one, inv(i))
assert t == 0 and l > 0 and r > 0
print("terminal alone misses the two adjacent prices", t, l, r)

# An Abelian one-flux configuration on an n x n torus with row-major
# Landau gauge. The signed plaquettes have residual angle pi / n^2.
for n in [8, 16, 32]:
    def ax(x, y):
        return F(-y, n*n)
    def ay(x, y):
        return F(x, n) if y == n-1 else F(0)
    odd = 0
    for x, y in product(range(n), repeat=2):
        val = [ax(x,y), ay((x+1)%n,y), -ax(x,(y+1)%n), -ay(x,y)]
        seam = int(x == y == n-1)
        assert sum(val)+seam == F(1,n*n)
        odd += (seam + sum(abs(a)>F(1,2) for a in val)) % 2
    assert odd % 2 == 1
    print("period and number of odd nearest-sign faces", n, odd)

# Prior to the first stopping time, compute one dual shell of the
# prescribed flow by exactly partitioning the uniform slope variable.
cost = F(0)
for j0 in range(2, 33):
    cuts = sorted({F(r,d) for d in (j0,j0+1) for r in range(d+1)})
    flows = {}
    for a,b in zip(cuts, cuts[1:]):
        slope = (a+b)/2
        edge = (int(j0*slope), int((j0+1)*slope))
        flows[edge] = flows.get(edge, 0)+b-a
    sq = sum(f*f for f in flows.values())
    assert sum(flows.values()) == 1
    assert max(flows.values()) <= F(1,j0)
    assert F(1,2*j0) <= sq <= F(1,j0)
    cost += sq
print("sum of squared dual currents on shells 2 through 32", round(float(cost), 7))

# A separate tensor label can have identical twist discrepancy at all
# three energies. The time-1 return on the centered label distinguishes it.
for energy in [1., 1./1024, 0.]:
    r = exp(-energy)
    row = [(1+r)/2, (1-r)/2]
    assert abs(sum(row)-1) < 1e-15
    assert abs(row[0]-row[1]-r) < 1e-15
    print("spectator energy, return, twisted/ordinary ratio", energy, round(r,7), 1)

# Limits after the continuum spectral read. The equal-weight soft chain
# and a fixed hidden static coefficient force late ratios up to one.
def gapless(t):
    return (1-exp(-t))/t

def hidden(t):
    return (1-2**-30)*exp(-t)+2**-30

for law in [gapless, hidden]:
    first = law(2)/law(1)
    late = law(257)/law(256)
    assert first < .8 and late > .99
    print(law.__name__, "early and late unit ratios", round(first,7), round(late,7))
