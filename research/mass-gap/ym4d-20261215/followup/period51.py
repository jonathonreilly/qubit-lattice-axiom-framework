"""Exact rational finite tests for PER51. Display only is rounded."""
from fractions import Fraction as Q
from itertools import product


def add(p, q, scale=1):
    return [(p[i] if i < len(p) else 0) + scale * (q[i] if i < len(q) else 0)
            for i in range(max(len(p), len(q)))]


def chebyshev(k, delta):
    # Polynomial T_k(2x/(1-delta)-1) divided by its value at one.
    scale = Q(2)/(1-delta)
    p, q = [Q(1)], [Q(-1), scale]
    for _ in range(1, k):
        p, q = q, add(add([0]+[2*scale*t for t in q], q, -2), p, -1)
    return [t/sum(q) for t in q]


def evaluate(p, x):
    return sum(c*x**i for i, c in enumerate(p))


def direct(k, x):
    u, v = Q(1), x
    for _ in range(1, k):
        u, v = v, 2*x*v-u
    return v


def signed_test():
    k = 5
    delta = Q(1, k*k)
    p = chebyshev(k, delta)
    l1 = sum(map(abs, p))
    assert l1 <= 11**k and sum(p) == 1
    for i in range(501):
        x = Q(i, 500)
        y = evaluate(p, x)
        assert y == direct(k, 2*x/(1-delta)-1)/direct(k, 2/(1-delta)-1)
        assert 1-y*y >= Q(1, 2)*min(1, k*k*(1-x))
    pi = [Q(1, 2), Q(1, 3), Q(1, 6)]
    z = 1-Q(1, 2**18)
    def transition(i, j, v=z):
        return v*(i == j)+(1-v)*pi[j]
    def mark(i, j):
        return Q(i+2*j-3, 3)
    a = [sum(transition(i, j)*mark(j, i) for j in range(3)) for i in range(3)]
    b = [sum(transition(i, j)*mark(i, j) for j in range(3)) for i in range(3)]
    second = sum(pi[i]*transition(i,j)*mark(i,j)**2 for i,j in product(range(3), repeat=2))
    eta = Q(1, 6)
    total = epsilon = Q(0)
    for length, weight in enumerate(p):
        sq = tail = Q(0)
        for i, j, t, u in product(range(3), repeat=4):
            law = pi[i]*transition(i,j)*transition(j,t,z**length)*transition(t,u)
            diff = mark(i,j)-mark(t,u)
            sq += law*diff*diff
            tail += law*(abs(diff)>eta)
        total += weight*sq
        epsilon = max(epsilon,tail)
    f = [sum(transition(i, j, evaluate(p,z))*b[j] for j in range(3)) for i in range(3)]
    def dot(a, b):
        return sum(x*y*w for x,y,w in zip(a,b,pi))
    assert total == 2*(second-dot(a,f))
    assert total != 2*(second-dot(b,f))  # wrong reversal
    assert 0 <= dot(b,b)-dot(f,f) <= total <= 180*eta**2 + 4*epsilon*l1
    print("signed integral %.9g  spectral loss %.9g  coefficient mass %.9g" %
          (total, dot(b,b)-dot(f,f), l1))
    print("wrong first orientation rejected")


def clusters():
    a = 4
    delta = Q(1,a*a)
    f = lambda y: 1-direct(a,1-2*y)
    s, t = Q(1,1024),Q(1,64)
    def overlay(y):
        return (1-f(y)/f(s))*(1-f(y)/f(t))
    for i in range(257):
        y = delta*i/256
        assert abs(overlay(y)) <= abs((1-y/s)*(1-y/t))
    pts = [s*(1+Q(i,4)) for i in (-1,0,1)] + [t*(1+Q(i,20)) for i in (-1,0,1)]
    cap = max(abs(overlay(y)) for y in pts)
    assert cap < Q(4,5)
    assert 0 <= overlay(Q(1,2**32)) <= 1
    adverse = abs(overlay(t*Q(13,10)))
    assert adverse > 1  # checking only the nearest cluster would admit this node
    print("cluster cap %.9g  nearest-only miss %.9g" % (cap, adverse))


def periods():
    stop = 7
    weights = [(2**i, Q(3,4**(i+1))) for i in range(stop)]
    assert sum(w for _,w in weights) == 1-Q(1,4**stop)
    assert sum(n*w for n,w in weights) == Q(3,2)*(1-Q(1,2**stop))
    def off(z):
        return sum(w*(1-z**n) for n,w in weights)
    z = 1-Q(1,2**16)
    assert 0 < off(z) <= Q(3,2)*(1-z)
    assert off(Q(1,4)) >= Q(9,16)
    p = Q(1,8)
    for z0 in [z, Q(1,4)]:
        # J as an entry density versus two independent endpoints.
        rows = [p,1-p]
        J = [[sum(w*(1-z0**n+(i==j)*z0**n/rows[j]) for n,w in weights)
              for j in range(2)] for i in range(2)]
        tail = sum(rows[i]*rows[j]*(J[i][j]<Q(1,32)) for i,j in product(range(2),repeat=2))
        reused = sum(rows[i]*(J[i][i]<Q(1,32)) for i in range(2))
        assert tail == (2*p*(1-p) if z0==z else 0) and reused == 0
        print("dyadic z %.9g  off %.9g  tail %.9g  reused %.9g" % (z0,off(z0),tail,reused))


if __name__ == "__main__":
    signed_test()
    clusters()
    periods()
