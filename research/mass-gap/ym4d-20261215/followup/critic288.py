"""Exact finite controls for PQ288. No interacting estimate."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod

one = Q(1)
clip = lambda x: min(one, x)


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def power(a, n):
    if n == 1:
        return a
    b = power(a, n // 2)
    c = multiply(b, b)
    return c if n % 2 == 0 else multiply(c, a)


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def paths(pi, groups, rho, sigma, m, p=2):
    # Stationary hierarchy with three orthogonal projections.
    states = range(len(pi))
    assert sum(pi) == 1 and 0 < sigma <= rho < 1
    group = [sum(pi[j] for j in states if groups[j] == groups[i]) for i in states]
    proj = [[pi[j] * (groups[j] == groups[i]) / group[i] for j in states]
            for i in states]
    trans = [[sigma*(i == j) + (rho-sigma)*proj[i][j] + (1-rho)*pi[j]
              for j in states] for i in states]
    assert all(sum(row) == 1 for row in trans)
    assert all(pi[i]*trans[i][j] == pi[j]*trans[j][i] for i, j in product(states, repeat=2))
    mat = power(trans, p*m)
    sq = multiply(mat, mat)
    e2 = (trace(mat)**2 - trace(sq))/2
    gram = [[(trace(mat)*mat[i][j]-sq[i][j])/e2/pi[j] for j in states]
            for i in states]
    # Independent inclusion expansion in an orthogonal partition basis.
    terms = [one] + [rho]*(len(set(groups))-1) + [sigma]*(len(pi)-len(set(groups)))
    masses = [z**(p*m) for z in terms]
    pairs = {(i,j): masses[i]*masses[j] for i in states for j in states if i < j}
    inclusion = [sum(v for pair,v in pairs.items() if i in pair)/sum(pairs.values())
                 for i in states]
    assert sum(inclusion) == 2
    for i, j in product(states, repeat=2):
        weights = [one, proj[i][j]/pi[j]-one, (i == j)/pi[j]-proj[i][j]/pi[j]]
        coeff = [inclusion[0], inclusion[1], inclusion[-1]]
        assert gram[i][j] == sum(x*y for x,y in zip(weights,coeff))
        # (I+P)^(-1) is a coordinatewise contraction for this F.
        diffs = [one/group[i]+one/group[j]-2*proj[i][j]/pi[j],
                 one/pi[i]+one/pi[j]-2*(i == j)/pi[j]]
        assert diffs[1] >= diffs[0] >= 0
    size = [gram[i][i] for i in states]
    nu = [size[i]*pi[i]/2 for i in states]
    assert sum(nu) == 1
    loss = [[size[i]+size[j]-2*gram[i][j] for j in states] for i in states]
    d = sum(h*(1-z) for h,z in zip(inclusion,terms))
    assert sum(pi[i]*trans[i][j]*loss[i][j] for i,j in product(states,repeat=2)) == 2*d
    # Compare the two fresh neighbors with the single observed displacement.
    for i in states:
        row = trans[i]
        mean = sum(row[j]*row[k]*gram[j][k] for j,k in product(states,repeat=2))
        drift = size[i] - 2*sum(row[j]*gram[i][j] for j in states) + mean
        variance = sum(row[j]*size[j] for j in states) - mean
        v_inf = sum(row[j]*row[k]*loss[j][k] for j,k in product(states,repeat=2))
        assert drift >= 0 and v_inf == 2*variance
        for t2 in size:
            g = sum(row[j]*min(t2,loss[i][j]) for j in states)
            v = sum(row[j]*row[k]*min(t2,loss[j][k]) for j,k in product(states,repeat=2))
            assert v <= 4*g and g <= 27*v + 54*v*v_inf/t2 + 3*drift
    b = c = raw = end = total = Q(0)
    parity = [defaultdict(list),defaultdict(list)]
    for path in product(states, repeat=m+2):
        x = path[0]
        edges = list(zip(path, path[1:]))
        mass = nu[x]*prod(trans[i][j] for i,j in edges)
        total += mass
        y = [loss[i][j]/size[x] for i,j in edges]
        z = [sum(trans[i][k]*clip(loss[i][k]/size[x]) for k in states) for i,j in edges]
        b += mass*clip(sum(y))
        c += mass*clip(sum(z))
        raw += mass*sum(y)
        end += mass*loss[x][path[m]]/size[x]
        for bit in (0,1):
            selected = [i for i in range(1,m+1) if i % 2 == bit]
            exterior = tuple(v for i,v in enumerate(path) if i not in selected)
            parity[bit][exterior].append((mass, [clip(y[i-1]+y[i]) for i in selected]))
    assert total == 1 and raw == (m+1)*d
    assert end == sum(h*(1-z**m) for h,z in zip(inclusion,terms))
    t = Q(0)
    for buckets in parity:
        for rows in buckets.values():
            weight = sum(w for w,_ in rows)
            means = [sum(w*y[j] for w,y in rows)/weight for j in range(len(rows[0][1]))]
            assert prod(1-z for z in means) == sum(
                w*prod(1-v for v in y) for w,y in rows)/weight
            t += weight*clip(sum(means))/2
    # 1/(1-exp(-1)) < 8/5 since e > 8/3.
    assert b/2 <= t <= 8*b/5
    assert b <= 2*c and c <= 3*b and b <= raw
    assert 1-rho**m <= 2**25*b
    return b


def rare_control():
    pi = [Q(1,10**12), one-Q(1,10**12)]
    m, rho = 4, Q(3,4)
    b = paths(pi,[0,1],rho,rho,m)
    stay = [(rho+(1-rho)*x)**(m+1) for x in pi]
    assert b == 1-sum(stay)/2
    wrong_law = sum(x*(1-v) for x,v in zip(pi,stay))
    pinned = 1-sum(v/(rho**(m+1)+(1-rho**(m+1))*x) for x,v in zip(pi,stay))/2
    # Here eta/4 <= log(2)/2 < 1/2 even for p=2.
    for damaged in [wrong_law,pinned]:
        assert 2**25*damaged + Q(1,2) < 1-rho**m
    slow = paths(pi,[0,1],Q(9999,10000),Q(9999,10000),m)
    assert 0 < slow < Q(1,1000) < b
    # An unbounded actual loss 100 occurring with chance 1/100
    # invalidates the reverse comparison without pre-capping.
    assert clip(100*Q(1,100)) > 3*Q(1,100)*clip(100)


def short_memory():
    # Exact upper without initial repeats. Starting rare, the repeated
    # two-neighbor contribution is computed from the transition itself.
    beta, m = 4, 64
    u, rho = Q(1,m**3), Q(1,beta**12)
    trans = [[rho*(i==j) + (1-rho)*p for j,p in enumerate([u,1-u])] for i in range(2)]
    visits = [Q(1,2),Q(1,2)]
    change = [2*row[0]*row[1] for row in trans]
    raw = Q(0)
    for _ in range(m+1):
        raw += sum(x*y for x,y in zip(visits,change))
        visits = [sum(visits[i]*trans[i][j] for i in range(2)) for j in range(2)]
    assert raw < Q(1,1000) and rho**m < Q(1,1000)
    assert clip(beta**25*change[0]) == 1


def main():
    k, eps = 1024, Q(1,2**16)
    assert (2+2*32)**2*eps < Q(1,4)
    assert Q(64,k) + 1024*eps <= Q(1,8)
    assert 2*256/eps == 2**25
    paths([Q(1,9),Q(2,9),Q(2,3)], [0,0,1], Q(7,8), Q(1,2), 4)
    paths([Q(1,5),Q(2,5),Q(1,10),Q(3,10)], [0,0,1,1], Q(3,5), Q(1,5), 3)
    rare_control()
    short_memory()
    print("PQ288: exact Gram, path, clipped conditional and parity controls agree."
          " Stationary-start, pinned-end and uncapped alternatives fail.")


if __name__ == "__main__":
    main()
