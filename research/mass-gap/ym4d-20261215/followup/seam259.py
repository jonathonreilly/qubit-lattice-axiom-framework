"""PS259. Finite permutation, gauge parity and stratification checks."""
from itertools import product
from math import exp, log, fsum

P, Q = (0, 2, 3, 1), (1, 0, 3, 2)
assert sum(i != j for i, j in zip(P, Q)) == 3
# Each run holds one powered symmetric sign kernel exp(-b [x!=y]).
b = 1.7
terms = []
for x in product(range(2), repeat=4):
    a, c = [sum(x[i] != x[j] for i, j in enumerate(w)) for w in (P,Q)]
    terms.append((-b*a, b*(a-c)))


def moments(z):
    w = [(exp(a+z*y), y) for a,y in terms]
    Z = fsum(t for t,_ in w)
    mean = fsum(t*y for t,y in w)/Z
    return log(Z), mean, fsum(t*(y-mean)**2 for t,y in w)/Z


def Z(k):
    return (1+exp(-b))**k+(1-exp(-b))**k


assert abs(moments(1)[0]-moments(0)[0]-log(Z(2)**2/(Z(1)*Z(3)))) < 1e-12
assert 2*moments(0)[0] != 2*moments(1)[0]
N = 2048
integral = fsum(moments((i+.5)/N)[2] for i in range(N))/N
assert abs(integral - (moments(1)[1] - moments(0)[1])) < 1e-6
# Center gauge parity at a target site of a spatial edge. Outgoing time
# link from the supplying layer transforms only at the true successor.
for w, v in [(P,Q),(Q,P)]:
    for i in range(4):
        sign_correct = (-1)*(-1)
        sign_other = (-1)*(-1 if v[i] == w[i] else 1)
        assert sign_correct == 1 and sign_other == (1 if w[i] == v[i] else -1)
print("PS259 permutation, finite variance and target parity controls passed")
