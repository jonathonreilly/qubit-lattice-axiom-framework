"""Finite TC45 identities and adverse cases. No Wilson expectation estimated."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def partition_costs():
    # Count partitions by inserting a labeled derivative at each step.
    counts = [1]
    for k in range(1, 19):
        prev = counts + [0]
        counts = [0]+[prev[j-1]+j*prev[j] for j in range(1,k+1)]
        for J, h in product((1, 2, 4, 11), (Q(1,8), Q(1,3), Q(1))):
            exact = sum(counts[j]*h**j for j in range(1,min(k,J)+1))
            bound = sum(comb(k,j)*j**(k-j)*h**j for j in range(1,min(k,J)+1))
            assert exact <= bound <= h*((1+J)**k-J**k) <= h*k*(1+J)**(k-1)
            if k == 1 and h < 1:
                assert exact > h**2  # paying h twice on the same side
    print("partition at order 18, four classes", counts[4])


def signs_and_halves():
    D = 4
    signs = list(product((-1,1), repeat=D))
    def distance(x, y):
        return Q(sum(abs(a-b) for a,b in zip(x,y)),D)
    def rise(a, x, y):
        return Q(sum(s*(v-u) for s,u,v in zip(a,x,y)),D)
    states = list(product((-1,0,1), repeat=D))
    needed = set()
    for x in states:
        y = tuple(-u for u in x)
        g = Q(sum(map(abs,x)),D)
        assert distance(x,y) == 2*g
        if g == 1:
            winners = [a for a in signs if rise(a,x,y)==2]
            assert len(winners) == 1
            needed.update(winners)
        for z in states:
            inc = distance(x,z)
            assert inc == max(rise(a,x,z) for a in signs)
            if g > Q(1,16):
                assert max(inc,distance(z,y)) >= Q(1,16)
    assert len(needed) == 2**D
    x = (-1,1,-1,1)
    y = tuple(-u for u in x)
    assert rise((1,)*D,x,y) == 0 < distance(x,y)
    print("distinct maximizing signs", len(needed), "common-sign loss", distance(x,y))


def rates():
    # m = beta, s = m beta^(3/4), gamma = 1/16. Exponents exclude logs.
    alpha, gamma = Q(3,4), Q(1,16)
    k = alpha + gamma
    rho = (1+k)/2
    assert k < rho < 1
    assert alpha+k-1 > 0  # one strip would fail even at rho = beta^alpha
    assert rho+k-1-k < 0
    print("single strip obstruction exponent", alpha+k-1,
          "many strips residual exponent", rho-1)
    for width, r0, j in product((13, 65, 323), (2, 4, 8), range(7)):
        # s=8, rho=width, v0=r0. Last admissible even n for this j.
        s = 8
        r = s*r0
        n = 4**(j+1)*s*width - 2
        u = 2**j*r
        t = Q(s*width*n*n,r*r)
        T = 2 * (-(-t // 2))
        assert t <= T < t+2
        assert T <= 128*s*width**3*(u//s)**4
        assert Q(n,u)**2*width*4**j == width*Q(n,r)**2
        if j:
            assert Q(n,u)**2*width*2**j < width*Q(n,r)**2
    print("window and both independent transverse powers hold")


if __name__ == "__main__":
    partition_costs()
    signs_and_halves()
    rates()
