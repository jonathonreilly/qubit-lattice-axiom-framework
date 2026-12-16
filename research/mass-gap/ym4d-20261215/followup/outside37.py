"""KL37 finite diagnostics only. Python standard library, exact fractions."""
from fractions import Fraction as F
from itertools import product

# Flat Z/2 ladder, width 4. Link values are products of independent vertex signs.
# The six rails form two trees. Tilt by ratio 9:1 on each rail. The unconditioned
# covariance is identity; in the tilt the rung correlations are (4/5)^(2 distance).
k = 4
total = first = second = fixed = pinned = 0
for v in product((-1, 1), repeat=2*k):
    rails = [v[j]*v[j+1] for j in range(2*k-1) if j != k-1]
    s = sum(v[j]*v[k+j] for j in range(k))
    w = 9**rails.count(1)
    total += w
    first += w*s
    second += w*s*s
    if min(rails) == 1:
        fixed += 1
        pinned += s*s

predicted = sum(F(4, 5)**(2*abs(i-j)) for i in range(k) for j in range(k))/k
assert first == 0 and F(second, k*total) == predicted
assert F(pinned, k*fixed) == k
assert predicted > 2  # fails an all-tilts covariance bound of 2
print("Ladder unit-test variance, finite tilt and exact pins", predicted, k)

# A uniform sign cycle. Gauge-invariant label is product of the links.
# Given the erasures and the retained signs, sum conditional means exactly.
def visibility(length, p):
    ans = F(0)
    for mask in product((0, 1), repeat=length):
        keep = sum(mask)
        bins = {}
        for x in product((-1, 1), repeat=length):
            observed = tuple(v for v, b in zip(x, mask) if b)
            count, signed = bins.get(observed, (0, 0))
            bins[observed] = count+1, signed+(-1)**x.count(-1)
        ans += p**keep*(1-p)**(length-keep)*sum(
            F(s*s, c*2**length) for c, s in bins.values())
    return ans

p = F(1, 3)
for length in (4, 7):
    q = visibility(length, p)
    assert q == p**length and q < p**(length-1)
    print("Exact parity erasure", length, q)
assert visibility(3, p) > p**4  # the girth-four argument fails for triangles

# Four orthonormal inputs, a temporal filter and rank-one read.
# The average of diagonal squared gains cannot bound the entire image.
m, r = 8, F(15, 16)
b = r**m
def norm2(v):
    return sum(x*x for x in v)

def read2(v):
    return (b*sum(v)/2)**2

basis = [tuple(int(i == j) for j in range(4)) for i in range(4)]
assert sum(map(read2, basis)) == b*b
assert read2((1, 1, 1, 1)) > 4*max(map(read2, basis))
for i in range(3):
    v = [int(j == i)-int(j == 3) for j in range(4)]
    assert read2(v) == 0 and norm2(v) == 2
assert (1-r)*b*b <= F(1, 2*m+1)
print("Averaged gain needs subspace selection; invisible dimension", 3)

# Choose the rational massless correlation 1-a^2 for exact replay.
for j in (4, 8, 16):
    a = F(1, j)
    r, t = 1-a*a, F(3)
    # Linear least-squares error for Y=sqrt(t)X+Z as a function of
    # predictor coefficient c on sqrt(t)*Y.
    c = 1/(1+t)
    error = (1-c*t)**2+c*c*t
    assert error == 1/(1+t)
    assert error/(1-r) == F(j*j, 4)
    hidden = 1/(1-(1-a**3))
    assert hidden == j**3 > 1/a
    print("Inverse spacing, massless and hidden costs", j, error/(1-r), hidden)

# Cubic disjoint trees, all rungs and three-square bridge in KL37 (2a).
from math import exp, sqrt

def edge(x,y):
    assert sum(abs(v-w) for v,w in zip(x,y)) == 1
    return frozenset((x,y))

def build(d, parity):
    a = d-1+parity
    Edges = {edge((a,0,z),(a,0,z+1)) for z in range(2*d-1)}
    for z in range(parity,2*d,2):
        Edges.add(edge((a,0,z),(a,1,z)))
        if parity:
            Edges.add(edge((a,1,z),(d-1,1,z)))
        for x in range(d):
            for y in range(1,d+1):
                if y > 1:
                    Edges.add(edge((x,y,z),(x,y-1,z)))
                elif x < d-1:
                    Edges.add(edge((x,y,z),(x+1,y,z)))
    vertices = set().union(*Edges)
    seen = {(a,0,0)}
    while True:
        new = seen.union(*(e for e in Edges if e & seen))
        if new == seen:
            break
        seen = new
    assert len(Edges)+1 == len(vertices) and seen == vertices
    return vertices

for d in (1,2,3,4,10):
    A,B = (build(d,b) for b in (0,1))
    assert A.isdisjoint(B) and (len(A),len(B)) == (d**3+2*d,d**3+3*d)
    rungs = [((x,y,z),(x,y,z+1)) for x,y,z in
             product(range(d),range(1,d+1),range(0,2*d,2))]
    assert len(rungs)==d**3 and all(x in A and y in B for x,y in rungs)
print("3D forest sizes and rung counts verified through d =",d)

coords = dict(zip("ABCDEFH",("000","100","101","111","011","010","001")))
word = []
for square in ("HABCH","HCDEH","HEFAH"):
    for x,y in zip(square,square[1:]):
        edge(tuple(map(int,coords[x])),tuple(map(int,coords[y])))
        if word and word[-1] == (y,x):
            word.pop()
        else:
            word.append((x,y))
assert word == list(zip("HABCDEFA","ABCDEFAH"))
# The cyclic last and first edges cancel, leaving the six-edge loop.
assert word[-1] == word[0][::-1]
assert 2*sqrt(exp(1/12)-1)+6/sqrt(256) < 0.965
print("bridge loop","".join(x for x,y in word[1:-1])+"A","chord norm below 0.965")
