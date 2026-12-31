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

