"""SS206b. Exact geometry and finite adverse checks. Standard Python 3."""
from itertools import combinations, product
from math import exp, tanh, sqrt, fsum

# Enumerate actual plaquettes touching the spatial star, including wraps.
s, B = 64, 64
dims = (s, s, s, 2*B)
def step(z, i, d=1):
    return tuple((v+(d if j == i else 0)) % dims[j]
                 for j, v in enumerate(z))

star = {}
for t in range(2*B):
    x = (0, 0, 0, t)
    for i in range(3):
        star[x, i] = 2*i, t
        star[step(x, i, -1), i] = 2*i+1, t
faces = set()
for z, i in star:
    for j in range(4):
        if i != j:
            for a in (z, step(z, j, -1)):
                faces.add((a, min(i,j), max(i,j)))
pairs = []
for a, i, j in faces:
    edges = [(a,i), (step(a,i),j), (step(a,j),i), (a,j)]
    assert all(any(n % 8 in (0,7) for n in z[:3]) for z,_ in edges)
    u,v = [star[e] for e in edges if e in star]
    pairs.append(frozenset([u,v]))
want = set()
for t in range(2*B):
    for i, j in combinations(range(6),2):
        if i//2 != j//2:
            want.add(frozenset([(i,t),(j,t)]))
    for i in range(6):
        want.add(frozenset([(i,t),(i,(t+1)%(2*B))]))
assert set(pairs) == want and len(pairs) == len(want) == 36*B

# Number of distinct repeated temporal label patterns under center gauges.
for n in (4,6,8):
    signs = set()
    for row in product((-1,1), repeat=n):
        signs.add(tuple(row[j-1]*row[j] for j in range(n)))
    assert len(signs) == 2**(n-1)

# Plane faces, including negative offsets and both time seams.
for z in ((7,0,0,0), (7,s-1,s-1,2*B-1)):
    for j in range(1,4):
        for a in (z, step(z,j,-1)):
            edges = [(a,0),(step(a,0),j),(step(a,j),0),(a,j)]
            assert all(x[0] in (7,8) for x,_ in edges)
            assert sum(i == 0 and x[0] == 7 for x,i in edges) == 2
            assert (z,0) in edges
# A half-period center change reverses just one lifted star sign. Only
# repeated seams change in the temporal label word.
halves = [1]*B+[-1]*B
word = [halves[t]*halves[(t+1)%(2*B)] for t in range(2*B)]
assert word[:B] == word[B:] and word[:B].count(-1) == 1
assert halves[0]*halves[B] == -1

# Number distinct temporal columns hit by one failure in each of five
# arbitrary layers. Six failures at one seam can destroy connectivity.
assert max(len(set(choices)) for choices in product(range(6),repeat=5)) == 5
assert len(set(range(6))) == 6
# Exhaust reduced window lengths for the intact-layer argument.
for k in range(2,6):
    for inner in product((0,1),repeat=10):
        v = (1,)+inner+(1,)
        if not all(any(v[i:i+k]) for i in range(len(v)-k)):
            continue
        good = [i for i,b in enumerate(v) if b]
        assert max(j-i for i,j in zip(good,good[1:])) <= k

# Check the square-root law resums over one shared exterior. Pushing
# the square root inside its mixture changes the normalized answer.
laws = [([.8,.1,.1],[.3,.4,.3]),([.1,.1,.8],[.1,.2,.7])]
r = [[sqrt(x*y) for x,y in zip(f,g)] for f,g in laws]
weights = [sqrt(fsum(v*v for v in u)) for u in zip(*r)]
wrong = [sum(u) for u in zip(*r)]
for j in range(3):
    assert weights[j]/sum(weights) <= max(row[j]/sum(row) for row in r)+1e-14
assert abs(weights[1]/sum(weights) - wrong[1]/sum(wrong)) > .001

# Joint sign / bond construction on a small finite graph.
# A square has an exactly summable spin law and 16 bond sets.
edges = [(0,1),(1,2),(2,3),(3,0)]
couplings = [.3,.7,1.,.4]
Z = corr = 0.
for x in product((-1,1),repeat=4):
    w = exp(sum(J*x[i]*x[j] for (i,j),J in zip(edges,couplings)))
    Z += w
    corr += w*x[0]*x[2]
r = min(tanh(J) for J in couplings)
mass = connected = lower = 0.
for bits in product((0,1),repeat=4):
    labels = list(range(4))
    w = w0 = 1.
    for (i,j),J,on in zip(edges,couplings,bits):
        if on:
            w *= 1-exp(-2*J)
            w0 *= r
            labels = [labels[i] if k == labels[j] else k for k in labels]
        else:
            w *= exp(-2*J)
            w0 *= 1-r
    w *= 2**len(set(labels))
    mass += w
    if labels[0] == labels[2]:
        connected += w
        lower += w0
assert abs(connected/mass-corr/Z) < 1e-12
assert lower < connected/mass
print("SS206b passed: spatial and temporal faces, wrap, plane, center orbit, strip cut, square-root weighting, bond comparison")
