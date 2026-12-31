"""CG313. Exact finite identities and sign controls. Run python3 contrast313.py."""
from fractions import Fraction as F
from math import factorial, prod
from itertools import combinations, permutations, product


def determinant(a):
    n = len(a)
    return sum((-1)**sum(p[i] > p[j] for i in range(n) for j in range(i+1,n))
               * prod(a[i][p[i]] for i in range(n)) for p in permutations(range(n)))


# C4, mass squared 1/2 and E=log 2. Two nonzero neighbor entries per row.
D = [[F(5,2) if i == j else -int((i-j) % 4 in (1,3)) for j in range(4)]
     for i in range(4)]
bulk_det = determinant(D)
assert bulk_det == 2**4*(1-F(1,2)**4)**2
assert bulk_det != 2**4*(1-F(1,2)**4)  # Losing the second temporal factor.
for k in range(5):
    for A in combinations(range(4), k):
        DA = [[D[i][j] for j in A] for i in A]
        assert determinant(DA)**4 >= bulk_det**k
# Dropping mixed edges in the precision matrix fails for a singleton.
assert F(1,2)**4 < bulk_det

# Exact checkerboard controls on the dyadic 8-cycle for a positive bond factor.
q = F(1, 8)
signs = list(product((0, 1), repeat=8))
cuts = [frozenset(i for i in range(8) if x[i] != x[(i+1)%8]) for x in signs]
assert all(cuts.count(a) == 2 for a in set(cuts))
W = sum(q**len(a) for a in cuts)
assert W <= 2 + 2*((1+q)**8-1)
for k in range(1,9):
    for edges in combinations(range(8), k):
        mark = sum(q**len(a) for a in cuts if set(edges) <= a)/W
        assert mark**8 <= (2*q**8/W)**k

# Each unit four-cube has 32 edges. Each edge meets 8 cubes, 6
# plaquettes and 18 other edges around those plaquettes.
def add(x,y):
    return tuple(i+j for i,j in zip(x,y))


def edge(x,y):
    return tuple(sorted((x,y)))


basis = [tuple(int(i==j) for i in range(4)) for j in range(4)]
origin = (0,)*4
cube = list(product((0,1),repeat=4))
edges = [(x,y) for x,y in combinations(cube,2) if sum(abs(i-j) for i,j in zip(x,y))==1]
assert len(edges)==32
assert sum(all(0 <= v-u <= 1 for u,v in zip(x,basis[0]))
           for x in product((-1,0),repeat=4))==8
neighbors = set()
for b in basis[1:]:
    for sig in (-1,1):
        a = tuple(sig*i for i in b)
        c = add(a,basis[0])
        neighbors.update((edge(origin,a),edge(a,c),edge(c,basis[0])))
assert len(neighbors)==18

# Strict exponential comparisons (positive series and geometric tail).
x = F(3,2)
assert sum(x**j/factorial(j) for j in range(6)) + x**6/factorial(6)/(1-x/7) < 5
assert sum(F(5**j,factorial(j)) for j in range(7)) > 100
assert F(100,3) > 10 and 2**10 > 1000
z = F(1,1000)
assert z/(1-z)*F(11,9)**3 < F(1,100)
assert (F(1,100)+F(100,99))**2 < F(25,24)
# For n>=1024, d_n <= 2 n^(-2) suffices for the animal ratio.
assert 18**2*2*F(1,16)**2 > F(1,1000)  # A crude bound here need not suffice.
assert 18**2*2*F(1,1024)**2 < F(1,1000)
print('CG313 exact determinant, boundary, chessboard and spectral controls passed')
