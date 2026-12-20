"""BA109. Finite exact and scalar tests, no Wilson simulations."""
from fractions import Fraction as F
from math import log
from itertools import product

# Cosine table with no angular data. Q00=q^2+z and Q11=(1-q)^2+z.
def local(p, q, z):
    t = 1 - q
    a, b = q*q+z, t*t+z
    h = (q-p)**2+z
    loss = float(q)*log(a/(p*p))+float(t)*log(b/(1-p)**2)
    assert loss + 2e-13 >= 2*h
    assert loss <= -2*log(min(p, 1-p)) + 2e-13
    if F(1, 3) <= p <= F(2, 3):
        assert loss <= 9*h + 2e-13
    # The square-root upper (2a) before weighting by the median law.
    bound = (2*(q-p)**2+z)/(p*(1-p))
    assert loss <= float(bound)+2e-13
    assert 6*p*(1-p)*bound <= 12*h
    return loss, h

count = 0
for i, j, l in product(range(1, 15), range(1, 15), range(8)):
    p, q = F(i, 15), F(j, 15)
    local(p, q, q*(1-q)*F(l, 7))
    count += 1
print("binary conditional tables verified", count)
half = F(1, 2)
assert local(half, half, F(1, 4))[1] == F(1, 4)
assert local(half, half, 0) == (0, 0)
# Reuse of a single reference bit instead of two gives spurious variance.
assert half-2*half*half+half**2 == F(1, 4)
moment = 12*sum(a*(1-half**b)/b for a, b in [(1, 3), (-1, 4)])
assert moment == F(11, 16)
print("median of three, mean larger fraction", moment)

# Positive symmetric PSD half-arc K. Opposite pairs have unnormalized
# weights K(x,y)^2 at B, and (K^2)(x,x')^2 at 2B.
size = 8
K = [[1+(i+1)*(j+1)+(10+i*i)*(i == j) for j in range(size)]
     for i in range(size)]
R = range(size)
D = [[sum(K[i][k]*K[k][j] for k in R) for j in R] for i in R]
def mass(x):
    return sum(D[i][i] for i in x)
def overlap(x, y):
    return sum(D[i][j]**2 for i in x for j in y)
def purity(x):
    return F(overlap(x, x), mass(x)**2)
def recurse(x):
    if len(x) == 1:
        assert purity(x) == 1
        return 0., 0., 0.
    a, b = x[:len(x)//2], x[len(x)//2:]
    denom = overlap(x, x)
    p = F(mass(a), mass(x))
    q = F(overlap(a, x), denom)
    z = F(overlap(a, a), denom)-q**2
    assert z >= 0
    assert p*p*purity(a)/purity(x) == q*q+z
    assert p*(1-p)*F(overlap(a, b), mass(a)*mass(b))/purity(x) == q*(1-q)-z
    w = F(overlap(a, a), overlap(a, a)+overlap(b, b))
    loss, h = local(p, q, z)
    # Enumerate the bounded product read with two independent references.
    value = 0
    for i, j, k, l in product([0, 1], repeat=4):
        prob = F(overlap((b, a)[i], (b, a)[j]), denom)
        value += (i-k)*(j-l)*prob*(1-p, p)[k]*(1-p, p)[l]
    assert value == h
    A, B = recurse(a), recurse(b)
    result = tuple(loss+float(r)*A[i]+float(1-r)*B[i]
                   for i, r in enumerate([q, p, w]))
    assert abs(result[0]+log(purity(x))) < 1e-12
    return result
out = recurse(R)
assert min(abs(out[0]-x) for x in out[1:]) > 1e-5
print("purity", purity(R))
print("restart, ordinary, and agreeing-child sums", *(round(x, 9) for x in out))
print("exact pair and reference probabilities checked at all seven splits")

# Noise moments of geometric waits and the averaged overhead.
# With u >= 1/16, the omitted geometric tail after 2048 trials
# is negligible for both moments (use H_j <= j).
for u in [1/16, 1/8, 1/3, 1/2, 3/4, 1.0]:
    x = 1-u
    prob = u
    harmonic = mean = second = 0.
    for j in range(1, 2049):
        mean += prob*harmonic
        second += prob*harmonic**2
        prob *= x
        harmonic += 1/j
    var = sum(x**j/j**2 for j in range(1, 2049))
    assert abs(mean+log(u)) < 1e-12 and abs(second-mean**2-var) < 1e-12
    assert var <= 2
for i, j in product(range(1, 16), range(5)):
    q = F(i, 16)
    z = q*(1-q)*F(j, 4)
    assert sum(t*t/(t*t+z) for t in (q, 1-q)) <= 2
    assert 6*q*(1-q)*(1/q+1/(1-q)) == 6
print("geometric moment pairs verified", 6, "overhead controls", 75)

# Central split probability and toy exchange retaining each rail.
third = F(1, 3)
assert 1-2*(3*third**2-2*third**3) == F(13, 27)
def face(a, b, rail):
    return 1+F(a*b, 500)+(-1)**rail*F(a+b+1, 200)
def step(a, b):
    return sum(face(a, b, r) for r in (0, 1))/2
def middle(a, b):
    return sum(step(a, i)*step(i, b) for i in range(4))
cell = [0, 1, 3]
orig = joined = F(0)
for a, b, i, j, r, t in product(cell, cell, range(4), range(4), range(2), range(2)):
    w = step(a, i)*step(b, j)*face(i, a, r)*face(j, b, t)/4
    ratio = face(i, b, r)*face(j, a, t)/(face(i, a, r)*face(j, b, t))
    assert abs(log(ratio)) <= .3
    orig += w
    joined += w*ratio
assert orig == sum(middle(a, a) for a in cell)**2
assert joined == sum(middle(a, b)**2 for a, b in product(cell, repeat=2))
print("central probability 13/27, restricted two-step exchange purity", joined/orig)

# Reusable positive grid and two unequal diagonal restrictions, no
# symmetry assumption for the discrete transfer. B=2 in this toy test.
R = range(3)
C = [[i+3*j+1 for j in R] for i in R]
C2 = [[sum(C[i][j]*C[j][k] for j in R) for k in R] for i in R]
v, w = [1, F(1, 3), 0], [0, F(2, 5), F(1, 2)]
direct = sum(v[i]*w[k]*C[i][j]*C[j][k]*C[k][l]*C[l][i]
             for i, j, k, l in product(R, repeat=4))
assert direct == sum(v[i]*w[k]*C2[i][k]*C2[k][i] for i, k in product(R, repeat=2))
assert sum(v[i]*C2[i][i] for i in R) == sum(v[i]*C[i][j]*C[j][i]
                                             for i, j in product(R, repeat=2))
print("unequal rectangle fractions, grid cycle weight", direct)
