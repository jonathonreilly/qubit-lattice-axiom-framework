"""CR132 finite diagnostics, no Wilson sampling. Run python3 -W error."""
from collections import defaultdict
from itertools import combinations
from math import exp, log, sqrt, tanh


def sigmoid(x):
    return 1/(1+exp(-x))


# A four-edge table with three link states and interacting mask weights.
M = 4
slots = frozenset(range(M))
def weight(S, v):
    return exp(-sum((1+i+v)**2 for i in S)/19 - v/2
               - len(S)**2/14 - .57*({1, 2} <= S))


def mask_list(k):
    return [frozenset(S) for S in combinations(slots, k)]


Z = [sum(weight(S, v) for S in mask_list(k) for v in range(3))
     /len(mask_list(k)) for k in range(M+1)]
L = 4.
logs = []
wrong = []
for k in range(M):
    a = log(Z[k+1]/Z[k])
    logs.append(a)
    pairs = [(weight(S, v), weight(S | {i}, v))
             for S in mask_list(k) for i in slots-S for v in range(3)]
    assert all(abs(log(x/y)) <= L for x, y in pairs)
    for t in (-3., 0., 2.):
        z = sum(x+exp(t)*y for x, y in pairs)
        local = sum((x+exp(t)*y)*sigmoid(t-log(x/y)) for x, y in pairs)/z
        assert abs(local - sigmoid(t+a)) < 1.e-14
        # Averaging normalized conditional laws keeps the wrong mask weights.
        wrong.append(abs(local-sum(sigmoid(t-log(x/y)) for x, y in pairs)/len(pairs)))
    # Integrate in pairs at t and -t. Use Simpson, with no jump at zero.
    def report(t):
        g = exp(-max(abs(t)-L, 0))
        r = (sigmoid(t+a) - (t >= 0))/g
        assert abs(r) <= 1.00001
        return g*r
    def paired(t):
        return 2*sigmoid(a)-1 if not t else report(t)+report(-t)
    length, steps = 28., 8192
    value = sum((4 if i%2 else (2 if 0<i<steps else 1))
                *paired(length*i/steps) for i in range(steps+1))
    assert abs(value*length/(3*steps) - a) < 2.e-10
assert max(wrong) > .01
star = [log(Z[-k-2]/Z[-k-1]) for k in range(M)]
assert abs(sum(star)-sum(logs)-2*log(Z[0]/Z[-1])) < 1.e-13
for a, b in zip(logs, star):
    opt = -(a+b)/2
    assert abs(abs(sigmoid(opt+a)-sigmoid(opt+b))-tanh(abs(a-b)/4)) < 1.e-14


# Build both reflected Bell mixtures as sparse three-body density matrices.
d = 8
rho = defaultdict(float)
for i in range(d):
    for j in range(d):
        for k in range(d):
            rho[(i, i, k), (j, j, k)] += .5/(d*d)
            rho[(k, i, i), (k, j, j)] += .5/(d*d)
def purity(length):
    red = defaultdict(float)
    for (x, y), v in rho.items():
        if x[length:] == y[length:]:
            red[x[:length], y[:length]] += v
    return sum(x*x for x in red.values())
assert all(rho[(a[::-1], b[::-1])] == v for (a, b), v in list(rho.items()))
assert abs(purity(0)-1) < 1.e-14
r = purity(2)/purity(1)
assert abs(r-67/32) < 1.e-14
for n in (4, 8, 16):
    s = exp(-.5*exp(-n))/sqrt(r)
    p = (1+sqrt(2*s-1))/2
    assert abs(p*p+(1-p)**2-s) < 1.e-14
    # Average products by elementary symmetric polynomials, normalized
    # after each slot. Z_0 and Z_M are independently known.
    z = [1.]
    for j, u in enumerate([r, s, s]*(n*n), start=1):
        z = [1.] + [(1-k/j)*z[k] + (k/j)*u*z[k-1] for k in range(1, j)] + [z[-1]*u]
    field = [log(v/u) for u, v in zip(z, z[1:])]
    differences = [-x-y for x, y in zip(field, field[::-1])]
    mean = sum(differences)/len(field)
    assert abs(mean - 2*exp(-n)/3) < 1.e-13
    assert differences[0] < -.01 and max(differences) > .001
    assert sum(tanh(abs(x)/4)**2 for x in differences)/len(field) > 1.e-7
print("CR132 conditional switch, normalization, report and purity checks passed")


# Four-sheet tilt. Give the two orientations equal mass on no winding.
# Integrate the actual signed numerator and second moment normalized at each t.
for plus, minus in ((1., 9.), (7., 2.), (1., 1.)):
    common = .87*min(plus, minus)
    L = 2*log(4.)
    H = 2*L+4
    length, steps = 42., 20000
    first = second = 0.
    for i in range(steps):
        t = length*((2*i+1)/steps-1)
        g = exp(-.5*max(abs(t)-L, 0.))
        pos, neg = sigmoid(t), sigmoid(-t)
        z = pos*plus + neg*minus
        for mass, diff in ((pos*(plus-common), neg), (neg*(minus-common), -pos)):
            prob = mass/z * g/H * (2*length/steps)
            value = H*diff/(2*g)
            first += prob*value
            second += prob*value**2
    assert abs(first-.5*log(plus/minus)) < 1.e-10
    assert second < H*H/2
print("CR132 tilted winding and second-moment checks passed")
