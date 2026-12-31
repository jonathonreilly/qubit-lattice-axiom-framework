"""Finite algebra checks for strong-coupling SU(2) midpoint obstruction."""
from itertools import product, permutations
from collections import Counter
from fractions import Fraction as Q


def circuits(s):
    # Edges of the periodic cubic spatial graph are undirected here.
    vertices = list(product(range(s), repeat=3))
    def move(x, direction, step=1):
        z = list(x)
        z[direction] = (z[direction]+step) % s
        return tuple(z)

    def edges(path):
        return frozenset(frozenset((x,y)) for x,y in zip(path, path[1:]+path[:1]))

    def walk(path):
        x = path[-1]
        for i in range(3):
            for step in (-1,1):
                y = move(x, i, step)
                if y == path[0] and len(path) >= 3:
                    found.add(edges(path))
                elif y not in path and len(path) < 4:
                    walk(path+[y])

    found = set()
    squares = set()
    for x in vertices:
        walk([x])
        for i in range(3):
            for j in range(i):
                y, z = move(x,i), move(x,j)
                squares.add(edges([x,y,move(y,j),z]))
    assert len(squares) == 3*s**3
    assert squares <= found
    return Counter(map(len, found-squares))


def multiply(x, y):
    a,b,c,d = x
    e,f,g,h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def haar():
    # Signed quaternion basis integrates degree <=2 by Haar symmetry.
    group = [tuple(k*int(i==j) for i in range(4))
             for k in (-1,1) for j in range(4)]
    for x in group:
        for i in range(4):
            v = sum(sum(a*b for a,b in zip(x,y))*y[i] for y in group)
            assert Q(v,8) == Q(x[i],4)
    # Reversed links have the same distribution.
    chi = [2*multiply(multiply(a,b),multiply(c,d))[0]
           for a,b,c,d in product(group, repeat=4)]
    assert sum(chi) == 0 and sum(x*x for x in chi) == len(chi)


def coeff(cycle):
    a = Counter()
    for i,j in zip(cycle,cycle[1:]+cycle[:1]):
        a[i,i] -= 1
        a[j,i] += 1
    return a


def dot(a,b):
    return sum(a[x]*b[x] for x in a)


def moments():
    # Work per plaquette. Distinct plaquette supports give zero cross terms.
    c, d = coeff((0,1,2,3)), coeff((0,1,4,5))
    assert dot(c,c) == dot(d,d) == 8 and dot(c,d) == 3
    theta = Q(8,11)
    assert -8+theta*(dot(c,c)+dot(c,d)) == 0
    assert -16*theta+11*theta**2 == -Q(64,11)
    assert -4+Q(4,2) == -2   # two-cycle log p
    for r in (3,4,5):
        pairs = list(permutations(range(r),2))
        v = Counter()
        for i,j in pairs:
            if i < j:
                for pos,x in coeff((i,j)).items():
                    v[pos] += x
        assert dot(v,v) == r*r*(r-1)
        # Each edge belongs to a fraction 2/r of all Hamiltonian paths.
        count = Counter()
        for path in permutations(range(r)):
            for i,j in zip(path,path[1:]):
                count[tuple(sorted((i,j)))] += 1
        assert all(Q(m, sum(count.values()))*(r-1) == Q(2,r)
                   for m in count.values())
        t = Q(2,r)
        mgf = -2*r*(r-1)*t+t*t*dot(v,v)/2
        assert mgf == -2*(r-1) and mgf+r < 0


if __name__ == "__main__":
    assert circuits(5) == Counter()
    assert circuits(4) == Counter({4:48})   # extra windings at size four
    assert circuits(3) == Counter({3:27})
    haar()
    moments()
    print("Passed: short cycles, Haar and kinetic factors, covariance and path exponents")

from itertools import permutations
for r in (3,4):
    def exponent(order):
        return sum(2*int(abs(i-j)==1)-int(i in (1,r))-int(j in (1,r))
                   for i,j in zip(order,order[1:]))
    all_costs=[exponent(order) for length in range(1,r+1)
               for order in permutations(range(1,r+1),length)]
    full=[exponent(order) for order in permutations(range(1,r+1))]
    assert max(full)==2*r-4
    assert max(full)-min(all_costs)=={3:4,4:8}[r]
    if r==3:
        assert max(full)-min([0]+full)==3
print("RT315 cap exponents passed")
"""OT315. Exact leading coefficients for the overlap counterexample."""
from fractions import Fraction as Q
from itertools import product


def sums(pair, ids):
    return sum((pair[j][0]-pair[i][0])*pair[i][1]
               for i, j in zip(ids, ids[1:]+ids[:1]))


def check():
    pairs = list(product((-1,1), repeat=2))
    total = 4**6
    moments = [0]*5
    for row in product(pairs, repeat=6):
        c = sums(row, (0,1,2,3))
        d = sums(row, (0,1,4,5))
        # Likelihood derivative at zero of six independent pairs.
        score = 2*sum(x*z for x,z in row)
        for i, value in enumerate((c*c,d*d,c*d,score*c,score*d)):
            moments[i] += value
    assert [Q(x,total) for x in moments] == [8,8,3,-8,-8]
    theta = Q(8,11)
    assert -8+11*theta == 0
    log_a = -16*theta+11*theta*theta
    assert 8-2+log_a == Q(2,11)
    # Dropping the positive shared term would erase the violation.
    other = Q(8,10)
    assert 8-2-16*other+10*other**2 < 0
    positive = {}
    for k in (1,2,3):
        for r in range(k+1):
            for h in range(1+min(r,k-1)):
                e = 8-k-Q(64,8+r+h)
                if e > 0:
                    positive[k,r,h] = e
    assert positive == {(2,2,1): Q(2,11), (3,3,2): Q(1,13)}
    print("OT315 passed: all sign assignments, tilted mean, variance exponent")


if __name__ == "__main__":
    check()

