"""Integer walk checks, exact folded-chain control. Run python3 replicas138.py."""
from fractions import Fraction as Q
from math import comb, exp, log


def walks(plus, minus, den, horizon):
    # Counts of histories with no accepted step returning to 0.
    # The only remaining state 0 has had no accepted steps.
    alive = {0: 1}
    pause = den-plus-minus
    bias = Q(plus-minus, plus+minus)
    power = 1
    for b in range(horizon+1):
        surviving = Q(sum(alive.values()), power)
        square = surviving**2
        assert bias**2 <= square <= bias**2+Q(4*den, (b+1)*(plus+minus))
        if plus == minus and not pause:
            d = b//2
            assert surviving == Q(comb(2*d, d), 4**d)
        nxt = {}
        for i, n in alive.items():
            for step, count in [(1, plus), (-1, minus), (0, pause)]:
                if (step and i+step == 0) or not count:
                    continue
                nxt[i+step] = nxt.get(i+step, 0)+count*n
        power *= den
        alive = nxt
    return square


def folded():
    # Uniform binary Markov chain. K maps the sign to c times itself,
    # so the centered r-fold squared singular return is c**(2*r).
    corr = [Q(1, 3), Q(3, 4), Q(9, 10)]
    K = [[Q(1), Q(0)], [Q(0), Q(1)]]
    for c in corr:
        R = [[(1+c)/2, (1-c)/2], [(1-c)/2, (1+c)/2]]
        K = [[sum(K[i][k]*R[k][j] for k in range(2)) for j in range(2)]
             for i in range(2)]
    chi = sum((2*v-1)**2 for row in K for v in row)/4
    assert chi**3 == (corr[0]*corr[1]*corr[2])**6
    assert chi == Q(81, 1600)
    for d in [Q(1, 10), Q(1, 2), Q(999999, 1000000)]:
        p = [(1+d)/2, (1-d)/2]
        cost = sum((v-Q(1, 2))**2/(2*v+1) for v in p)
        assert cost == d*d/(4-d*d)
    print("folded chi-square and near-hidden bit", chi, float(cost))


def controls():
    ntests = 0
    for d in [2, 4, 6, 9]:
        for i in range(d+1):
            for j in range(d+1-i):
                if i+j:
                    walks(i, j, d, 120)
                    ntests += 121
    print("walk cases", ntests)
    assert ntests == 12100
    print("64 rounds, (+,-,pause) = (2,1,1)/4", float(walks(2, 1, 4, 64)))
    # A common fair path has survival probability sqrt(p), not p.
    p = walks(1, 1, 2, 128)
    assert p < .01 < float(p)**.5
    for n in (100, 10000, 1000000):
        # d=1/sqrt(n) yields n nonvanishing aggregate despite tiny entries.
        cost = Q(1, 4*n-1)
        assert Q(1, 4) < n*cost < Q(251, 1000)
        hit = 1-exp(n*log(1-float(cost)))
        assert (1-exp(-1))*n*cost <= hit <= n*cost
    assert 1/(5000*(1-exp(-1))) < 1/3000
    assert 1/(80*(1-exp(-1))) < 1/48
    folded()


if __name__ == "__main__":
    controls()
