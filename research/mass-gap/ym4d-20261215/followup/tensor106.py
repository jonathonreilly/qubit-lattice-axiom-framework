"""Finite self-tests for IC106.  Standard library only.  No Wilson samples."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, exp, log


def margins():
    assert Q(17, 20)**2 < 1-Q(25, 48)**2
    assert Q(96,25)+2*(Q(17,20)-Q(1,5)) > 5
    assert (1-Q(1,25))*4 == Q(96,25)
    assert (2*2+1)*Q(1,25) == Q(1,5)
    assert Q(1,25)**2/2 == Q(1,1250)
    assert 4/(3*Q(22,7)*Q(11,4)) > Q(1,7)
    assert (7**2*12**3)**5 < Q(27,10)**58
    assert Q(7)/(1-Q(4,5)) == 35
    assert (5-Q(1,3))**-1 == Q(3,14)
    assert (1-Q(3,14)**2)**-3-1 < Q(4,25)
    assert 26 > 5**2
    for beta in (2, 100, 10**6, 10**12):
        m = ceil(2*log(5*beta)/log(5/4))
        assert 5*beta*Q(4,5)**m <= Q(1,5*beta)
    print("Margins OK. Limiting centered HS square at most", (Q(196,187)**3-1))


def tridiagonal_inverse(diagonal):
    n = len(diagonal)
    rows = [[Q(diagonal[i] if i == j else -int(abs(i-j)==1))
             for j in range(n)]+[Q(int(j == i)) for j in range(n)]
            for i in range(n)]
    for j in range(n):
        p = rows[j][j]
        assert p > 0
        rows[j] = [v/p for v in rows[j]]
        for i in range(n):
            if i != j:
                c = rows[i][j]
                rows[i] = [v-c*w for v,w in zip(rows[i], rows[j])]
    inverse = [row[n:] for row in rows]
    for i, row in enumerate(inverse):
        for j in range(n):
            y = sum(row[k]*(diagonal[k] if k == j else -int(abs(k-j)==1))
                    for k in range(n))
            assert y == int(i == j)
    return inverse


def propagation():
    count = 0
    for n in range(1, 7):
        for diagonal in product((3,5,6), repeat=n):
            inverse = tridiagonal_inverse(diagonal)
            for j, row in enumerate(inverse, 1):
                assert min(row) > 0 and sum(row) <= 1
                assert row[0] >= Q(1,6)**j
                assert row[-1] <= Q(2,3)**(n-j)
                if min(diagonal) >= 5:
                    assert sum(row) <= Q(1,3)
                    assert row[0] <= Q(1,3)*Q(2,5)**(j-1)
                    assert row[-1] <= Q(1,3)*Q(2,5)**(n-j)
            if min(diagonal) >= 5:
                assert inverse[-1][-1] <= Q(3,14)
            count += 1
    print("Tridiagonal inverses OK for", count, "field profiles")


def normalized_hs():
    # Direct discrete quadrature of the normalized joint probability table.
    s = 3/14
    grid = [i/8 for i in range(-64,65)]
    unscaled = [[exp(-(x*x+y*y)/2+s*x*y) for x in grid] for y in grid]
    total = sum(map(sum, unscaled))
    rows = [sum(row)/total for row in unscaled]
    table = [[z/total for z in row] for row in unscaled]
    hs = sum(z*z/(rows[i]*rows[j]) for i,row in enumerate(table)
             for j,z in enumerate(row))
    assert abs(hs-1/(1-s*s)) < 1e-11
    assert hs**3-1 < (2/5)**2
    print("Gaussian table HS square for one coordinate", format(hs, ".12f"))


def frozen():
    # Multiply actual link words, including the seams, rather than
    # inserting the expected plaquette signs by hand.
    for n in (8, 12):
        def shift(p, i, k):
            return tuple((x + (k if i == j else 0)) % n
                         for j,x in enumerate(p))

        def link(p, i):
            x,y,z = p
            return (1, (-1)**(x*(x-1)//2+x*y), (-1)**(y*(y-1)//2))[i]

        def face(p, i, j):
            return (link(p,i)*link(shift(p,i,1),j)*
                    link(shift(p,j,1),i)*link(p,j))

        for p in product(range(n), repeat=3):
            for i in range(3):
                staple = sum(face(shift(p,j,k),i,j)*link(p,i)
                             for j in range(3) if j != i for k in (-1,0))
                assert abs(staple) <= 2
    print("Frozen selective scan on central configurations, sides 8 and 12")


def controls():
    # Two simultaneous binary columns contracting at different bonds.
    states = list(product((-1,1), repeat=2))
    def kernel(a,b):
        return [[(1+a*x*y)*(1+b*u*v)/4 for y,v in states] for x,u in states]
    def multiply(a,b):
        return [[sum(v*w for v,w in zip(row,col)) for col in zip(*b)]
                for row in a]
    q = Q(2,5)
    pair = multiply(kernel(q,Q(1)), kernel(Q(1),q))
    assert pair == kernel(q,q)
    for f in product((-1,0,1),repeat=4):
        mean = Q(sum(f),4)
        variance = Q(sum(z*z for z in f),4)-mean**2
        loss = sum(p*(f[i]-f[j])**2 for i,row in enumerate(pair)
                   for j,p in enumerate(row))/8
        assert loss >= (1-q)*variance
    # Visible rare exterior, frozen unseen conditional bit.  On a normalized
    # rare test, the ordinary failure probability gives a false estimate.
    p = Q(1,10**12)
    weighted_failure = p*(1/p)
    assert weighted_failure == 1 > p
    # Independent bit refresh semigroups with physical energies one and 1/j.
    for j in (10,1000,10**6):
        for energy in (1,1/j):
            r = exp(-energy/j)
            escape = (1-float(p))*(1-r**j)
            assert abs(escape-(1-float(p))*(1-exp(-energy))) < 2e-10
        assert exp(-1/j)>exp(-1)
    print("Staggered contraction and rare normalizations OK")


if __name__ == "__main__":
    margins()
    propagation()
    normalized_hs()
    frozen()
    controls()
