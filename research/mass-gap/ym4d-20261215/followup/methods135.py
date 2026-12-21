"""Exact arithmetic controls for RM135.  Run python3 -B -W error methods135.py."""
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt


def pilot(d, j, depth):
    m = 64 * (depth + 1) * 2**j
    p = (1+d)/2
    a, b = p.numerator, p.denominator
    total = 0
    for k in range(m+1):
        if (2*k-m)**2 * 2**j >= m*m:
            total += comb(m, k) * a**k * (b-a)**(m-k)
    return Q(total, b**m)


def direct_sign_moments(d, depth):
    """Average over the exact law of the first hit and both fresh means."""
    p = (1+d)/2
    miss, mean, second, cost, pilot_cost = Q(1), Q(0), Q(0), Q(0), 0
    for j in range(depth+1):
        n = 2**j
        q = Q(1, 2*n) if j < depth else Q(1, n)
        passes = pilot(d, j, depth) if j < depth else Q(1)
        if j < depth:
            pilot_cost += 64 * (depth+1) * n
        cost += q * (pilot_cost + 2*n)
        for k, l in product(range(n+1), repeat=2):
            w = Q((2*k-n)*(2*l-n), n*n)/q
            prob = (q * miss * passes * comb(n,k) * comb(n,l)
                    * p**(k+l) * (1-p)**(2*n-k-l))
            mean += prob * w
            second += prob * w**2
        miss *= (1-passes)
    assert miss == 0
    assert mean == d*d and mean**2 <= second <= 24*(d*d+Q(1,2**depth))
    assert cost <= 130*(depth+1)**2




def walk(d, level, depth):
    # Propagate integer numerators until the successive upper or lower exit.
    t_inv = 2**level
    c = 8*(depth+1)
    steps = 32*c*t_inv
    p = (1+d)/2
    a,b = p.numerator, p.denominator
    active = {0:1}
    win = loss = time = 0
    for k in range(1, steps+1):
        nxt = {}
        win *= b
        loss *= b
        time = b*(time+sum(active.values()))
        for s, mass in active.items():
            for target, weight in ((s+1,mass*a), (s-1,mass*(b-a))):
                if not weight:
                    continue
                lhs = 16*target**2*t_inv
                if lhs >= (4*t_inv*c+3*k)**2:
                    win += weight
                elif ((3*k >= 32*t_inv and lhs <= (3*k-32*t_inv)**2)
                      or k == steps):
                    loss += weight
                else:
                    nxt[target] = nxt.get(target,0)+weight
        active = nxt
    assert win+loss == b**steps and not active
    return Q(win,win+loss), Q(time,win+loss)


def sequential(d, depth):
    miss, moment, signs = Q(1), Q(0), Q(0)
    for j in range(depth + 1):
        t = Q(1, 2**j)
        z = d*d
        if j == depth:
            hit, cost, q = Q(1), Q(0), t
        else:
            hit, cost = walk(d, j, depth)
            q = t/2
            if z <= t/4:
                assert hit <= Q(1, 2**depth)
            if z >= t:
                assert hit >= Q(7,8)
        moment += miss*hit/q*(z+(1-z)*t)**2
        signs += t*cost + 2*q/t
        miss *= 1-hit
    assert not miss and signs > 0
    assert z**2 <= moment <= 24*(z+Q(1,2**depth))


def positive_root(x):
    r = Q(isqrt(x.numerator), isqrt(x.denominator))
    assert r*r == x
    return r


def multiplier():
    # Coefficients in Q(sqrt(2)), represented by (a,b) for a + b sqrt(2).
    # Verify independently by convolution with sqrt(1-y) + sqrt(2)(1-y).
    def add(x, y):
        return (x[0]+y[0], x[1]+y[1])

    def mul(x, y):
        return (x[0]*y[0]+2*x[1]*y[1], x[0]*y[1]+x[1]*y[0])

    def ge_zero(x):
        a,b = x
        if a*b >= 0:
            return a+b >= 0
        return a*a >= 2*b*b if a > 0 else 2*b*b >= a*a

    coeff, denom = [], []
    cumulative = (Q(0), Q(0))
    for k in range(65):
        c = Q(comb(2*k,k),4**k)
        b = (-c,Q(1)) if k == 0 else add(mul((2,0),coeff[-1]),(-c,0))
        coeff.append(b)
        denom.append((-c/(2*k-1), int(k == 0)-int(k == 1)))
        check = (0,0)
        for j in range(k+1):
            check = add(check, mul(coeff[j],denom[k-j]))
        assert check == (int(k == 0),0)
        assert ge_zero(b)
        cumulative = add(cumulative,b)
        sq = mul(cumulative,cumulative)
        assert ge_zero((4*(k+1)-sq[0],-sq[1]))


def purity():
    # A symmetric entrywise-positive, positive definite half-period kernel.
    k = ((5,1),(1,2))
    states = range(2)
    r = [sum(a*a for a in row) for row in k]
    z = sum(r)
    proposal, ordinary, signed, pointwise, higher = [Q(0) for _ in range(5)]
    for a,b,c,d in product(states,repeat=4):
        base = Q(r[a]*r[b],z*z)
        qpath, survivor = base, Q(1)
        for i,j,v in [(a,b,c),(b,a,d)]:
            f, h = Q(k[i][v]**2,r[i]), Q(k[j][v]**2,r[j])
            qpath *= (f+h)/2
            survivor *= 1 - ((f-h)/(f+h))**2
        fpath = Q((k[a][c]*k[b][d])**2,z*z)
        hpath = Q((k[b][c]*k[a][d])**2,z*z)
        proposal += qpath
        ordinary += fpath*positive_root(survivor)
        signed += qpath*positive_root(survivor)
        pointwise += positive_root(fpath*hpath)
        higher += k[a][b]*k[b][c]*k[c][d]*k[d][a]
    assert proposal == 1
    assert signed == pointwise == higher/(z*z)
    assert ordinary != signed


def controls():
    def binary(x):
        return 2*x/(1+x)**2

    threshold = Q(88,2025)
    assert binary(Q(1,44)) == threshold and binary(Q(1,43)) > threshold
    assert binary(Q(1,128)) < threshold
    assert binary(Q(999,1000)) > threshold
    assert 1 - (1-binary(Q(1,128)))**4 > threshold
    # Use exp(1) < 11/4 and pi < 22/7 for a rational check.
    assert (Q(11,4)**22 < Q(32)**7 and Q(2,33) > threshold)


for bias in [Q(0), Q(1,3), Q(-3,4), Q(1)]:
    direct_sign_moments(bias, 3)
    sequential(bias, 2)
multiplier()
purity()
controls()
print("RM135 exact fixed and sequential pilots, multiplier, swap, wrong-law and spectral controls passed")
