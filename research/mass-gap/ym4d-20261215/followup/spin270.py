"""TR270 finite controls. No Wilson sampling, asymptotic or numerical gap claim."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb, prod


def geometry(s):
    sites = tuple(product(range(s), repeat=3))
    def move(x, i, n):
        a = list(x)
        a[i] = (a[i] + n) % s
        return tuple(a)
    def square(x, i, j):
        return {(x, i), (x, j), (move(x, i, 1), j), (move(x, j, 1), i)}
    tree = {(x, i) for x in sites for i in range(3)
            if x[i] < s-1 and not any(x[i+1:])}
    seeds = {(tuple(s-1 if j == i else 0 for j in range(3)), i)
             for i in range(3)}
    assert len(tree) == s**3 - 1
    known = tree | seeds
    faces = set()
    for i in range(3):
        for later in [False, True]:
            sequence = [x for x in sites if (x, i) not in known
                        and bool(any(x[i+1:])) == later]
            for x in sorted(sequence, key=sum):
                j = max(j for j in range(3) if x[j] and j != i)
                assert (j > i) == later
                face = square(move(x, j, -1), i, j)
                assert face - known == {(x, i)}
                faces.add(frozenset(face))
                known.add((x, i))
    assert len(faces) == 2*s**3-2 and len(known) == 3*s**3
    for parity in range(2):
        selected = {(x, 0) for x in sites
                    if x[0]%2 == x[1]%2 == 0 and x[2] and x[2]%2 == parity}
        assert not selected & tree
        for x in sites:
            for i, j in [(0, 1), (0, 2), (1, 2)]:
                assert len(selected & square(x, i, j)) <= 1
    for h in range(1, s):
        for parity in range(2):
            upper = {(x, 0) for x in sites if x[0]%2 == x[1]%2 == 0
                     and x[2] > 0 and x[2]%h == 0 and (x[2]//h)%2 == parity}
            lower = {(move(x, 2, -h), i) for x,i in upper}
            assert not upper & (tree | lower)
            for x in sites:
                for i, j in [(0, 1), (0, 2), (1, 2)]:
                    assert len(upper & square(x, i, j)) <= 1
    print("triangular faces", s, len(faces))


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def trace_power(a, j):
    p = a
    for _ in range(j-1):
        p = multiply(p, a)
    return sum(row[i] for i, row in enumerate(p))


def cycles():
    # Symmetric Gram on counting measure. Top unit (3,4)/5.
    r = Q(13, 17)
    omega = [Q(3,5), Q(4,5)]
    kernel = [[int(i == j)*r + (1-r)*omega[i]*omega[j]
               for j in range(2)] for i in range(2)]
    nu = [Q(1, 5), Q(4, 5)]
    B = max(kernel[i][i]/nu[i] for i in range(2))
    n = 5
    for j in [2, 3, 4]:
        target = trace_power(kernel, j)
        assert target == 1+r**j
        density = [(x*x + r**j*(1-x*x))/target for x in omega]
        first = Q(j*j,n)*(sum(x*x/y for x,y in zip(density,nu))-1)
        draws = tuple(permutations(range(n), j))
        mean = second = with_replacement = Q()
        for sample in product(range(2), repeat=n):
            weight = prod(nu[x] for x in sample)
            # Similar to the square-root weighted symmetric matrix.
            d = [[kernel[x][y]/nu[x] for y in sample] for x in sample]
            u = sum(prod(d[a][b] for a,b in zip(t, t[1:]+t[:1]))
                    for t in draws)/len(draws)
            mean += weight*u
            second += weight*u*u
            with_replacement += weight*trace_power(d, j)/n**j
        upper = sum(Q(comb(j,k) * comb(n-j,j-k),comb(n,j))*B**k
                    for k in range(j+1))-1
        assert mean == target and with_replacement != target
        assert first <= second/target**2-1 <= upper <= (1+(B-1)*j/n)**j-1
        print("cycle, target, relative variance", j, target, second/target**2-1)


def covariance():
    # If K=H H^*, the sampled row Gram and sampled covariance have
    # the same positive powers. A wrong importance weight breaks the mean.
    h = [[Q(1),Q(2)], [Q(2),Q(1)], [Q(1),Q(3)]]
    nu = [Q(1,6),Q(1,3),Q(1,2)]
    gram = multiply(h, list(zip(*h)))
    a = multiply(list(zip(*h)), h)
    n = 3
    hs2 = wrong_trace = Q()
    for sample in product(range(3), repeat=n):
        weight = prod(nu[i] for i in sample)
        d = [[gram[i][k]/(n*nu[i]) for k in sample] for i in sample]
        s = [[sum(h[i][u]*h[i][v]/(n*nu[i]) for i in sample)
              for v in range(2)] for u in range(2)]
        for j in [1,2,5]:
            assert trace_power(s,j) == trace_power(d,j)
        wrong_trace += weight*sum(gram[i][i]*3/n for i in sample)
        hs2 += weight*sum((s[u][v]-a[u][v])**2 for u,v in product(range(2),repeat=2))
    assert wrong_trace != trace_power(a,1)
    assert n*hs2 == sum(gram[i][i]**2/nu[i] for i in range(3)) - trace_power(a,2)
    print("covariance mean squared error", hs2)


def constants():
    assert Q(2048,8*4) == 64
    assert 12+Q(8,64) < 16
    assert Q(1,3)*Q(1,2)*Q(1,16) == Q(1,96)
    assert Q(2,64) < Q(1,8)
    # In a cyclic quaternion subgroup, two independent uniform factors
    # give a uniform product. Pairing each with its inverse gives a point.
    pairs = list(product(range(4), repeat=2))
    assert sum((x+y)%4 == 0 for x,y in pairs) == 4
    assert all((x+(-x)%4)%4 == 0 for x in range(4))
    # A slow two-state unit survives the purity test's multiplicities.
    x = Q(99,100)**2
    assert (1+x*x)/(1+x)**2 < Q(41,50)
    y = Q(1,10)
    assert (1+y*y)/(1+y)**2 > Q(41,50)


if __name__ == "__main__":
    constants()
    geometry(4)
    geometry(8)
    cycles()
    covariance()
