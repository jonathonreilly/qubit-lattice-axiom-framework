"""SA305. Exact martingale energies and parity under independent replication."""
from fractions import Fraction as Q
from itertools import product


def trial(n, r):
    Y = list(product((-1,1), repeat=n))
    def mark(y):
        ans = 1
        for c in y:
            ans *= c
        return ans
    def mean(z):
        out = [r*mark(y) for y in Y if y[:len(z)] == z]
        return sum(out)/len(out)
    increments = []
    for i in range(n):
        increments.append(sum((mean(y[:i+1])-mean(y[:i]))**2 for y in Y)/len(Y))
    assert increments[:-1] == [0]*(n-1)
    assert sum(increments) == r*r
    # r = 24/25. sqrt(1+r)=7/5 and sqrt(1-r)=1/5.
    affinity = Q(4,5)
    assert r == Q(24,25)
    for t in (1,2,4,16):
        assert 2*(1-affinity**t) <= t*2*(1-affinity)
        assert (1+r)**t > 1


if __name__ == "__main__":
    trial(5, Q(24,25))
    print("SA305 exact controls passed")
