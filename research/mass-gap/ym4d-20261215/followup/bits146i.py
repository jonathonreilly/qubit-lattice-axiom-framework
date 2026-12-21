"""BI146i controls. Enumerate a small ring and compare to the transfer basis."""
from fractions import Fraction as F
from itertools import product
from math import exp, fsum, log
import resource
import sys


def check_memory():
    used = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert used * (1 if sys.platform == "darwin" else 1024) < 1_900_000_000


def close(x, y):
    assert abs(x-y) < 2e-12, (x, y)


def entropy(prob):
    return -fsum(x*log(x) for x in prob if x)


def prefix_prediction(prob, x, i):
    weights = [(y[i], p) for y, p in prob.items() if y[:i] == x[:i]]
    return fsum(a*b for a, b in weights)/fsum(b for _, b in weights)


def test(stay, jump, tau):
    # Same noisy readout list at each slab. The third signal repeats the first.
    s, n = 12, 3
    signs = tuple(product((-1, 1), repeat=n))
    spins = (-1, 1)
    # Two exact sectors with different second emissions.
    states = tuple(product(spins, repeat=2))
    raw = {(a, x): (x, a*.5+x*.25, x) for a, x in states}
    channel = {z: {x: (1+tau*x[0]*raw[z][0])*(1+tau*x[1]*raw[z][1])
                       *(1+tau*x[2]*raw[z][2])/8 for x in signs} for z in states}
    counts = [{(i, j): 0 for i in spins for j in spins} for _ in range(s)]
    for path in product(spins, repeat=s):
        flips = sum(path[i-1] != path[i] for i in range(s))
        weight = jump**flips * stay**(s-flips)
        for d, y in enumerate(path):
            counts[d][path[0], y] += weight
    total = sum(counts[0].values())
    assert total == (stay+jump)**s + (stay-jump)**s
    counts = [{((a, i), (a, j)): c for a in spins for (i, j), c in table.items()}
              for table in counts]
    total *= 2
    prob = {x: fsum(counts[0][i, i]*channel[i][x] for i in states)/total
            for x in signs}
    pred = {(x, i): prefix_prediction(prob, x, i)
            for x in signs for i in range(n)}
    v = fsum(prob[x]*pred[x, i]**2 for x, i in pred)/n
    collision = sum(p*p*len(signs) for p in prob.values())
    right = 0
    for a, b in product(states, repeat=2):
        term = 1
        for i in range(n):
            term *= 1+tau**2*raw[a][i]*raw[b][i]
        right += term/16
    close(collision, right)
    assert v/2 <= log(2)-entropy(prob.values())/n + 1e-14
    assert n*log(2)-entropy(prob.values()) <= log(collision)+1e-14

    mark = {z: [fsum(channel[z][x]*(x[i]-pred[x, i]) for x in signs)
                for i in range(n)] for z in states}
    pairs = [(i, j) for a in spins for i, j in zip(mark[a, -1], mark[a, 1])]
    diag = sum((i+j)**2/4 for i, j in pairs)/(2*n)
    cross = sum((i-j)**2/4 for i, j in pairs)/(2*n)
    assert diag > .0001 and cross > .0001
    r = (stay-jump)/(stay+jump)
    z = 1+r**s
    corr = {}
    for d in range(1, s):
        joint = {(x, y): fsum(c*channel[i][x]*channel[j][y]
                              for (i, j), c in counts[d].items())/total
                 for x in signs for y in signs}
        mi = 2*entropy(prob.values())-entropy(joint.values())
        corr[d] = fsum(p*(x[i]-pred[x, i])*(y[i]-pred[y, i])
                       for (x, y), p in joint.items() for i in range(n))/n
        close(corr[d], diag + cross*(r**d + r**(s-d))/z)
        assert n*corr[d]**2 <= 8*mi + 1e-14
        gap_bound = log(2) + sum(log(1+r**(2*j))+log(1+r**(s-j))
                        for j in (d, s-d))-3*log(z)
        assert mi <= gap_bound + 1e-14 <= 4*log(2*(1+r**min(d, s-d)))
    for d in (1, 2, 3, 4):
        h = corr[d]-2*corr[d+2]+corr[d+4]
        plus = cross*r**d*(1-r**2)**2/z
        close(h, plus*(1+r**(s-2*d-4)))
        assert h/2-1e-14 <= plus <= corr[d]
    print(f"ratio={r:.6g}, sign amplitude={tau}, static={diag:.6g}, "
          f"prediction cost={v:.6g}, residual at two={corr[2]:.6g}")


def second(x):
    return x**-8 - 2*(x+1)**-8 + (x+2)**-8


if __name__ == "__main__":
    check_memory()
    assert second(F(1)) > F(99, 100)
    assert 0 < second(F(1, 2)) < 256
    assert F(45, 100)/257 > F(1, 1024)
    for beta in (F(1, 100), F(3, 4), F(7)):
        k = 2*int(20*log(2)/float(beta)+1)
        assert exp(-40*log(2)/k) >= exp(-float(beta))
    for params in ((7, 1, .15), (4, 3, .4), (100, 1, .9)):
        test(*params)
    check_memory()
