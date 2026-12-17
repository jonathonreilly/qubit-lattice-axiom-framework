"""QC41. Exact powers, self-pair and a convolution control. No field samples."""
from fractions import Fraction as F
from math import exp

p, t = F(40, 37), F(12, 25)
costs = {
    "short part times s": 2*t-p,
    "divergence times s": t-p/2,
    "self-pair coefficient": t+1-3*p/2,
    "long pair absorption": 1-p,
    "quadratic residual": 2-2*p,
    "long pair after averaging": 2-2*t-p,
    "chart coupling": 2-30*F(7, 100),
}
for term, power in costs.items():
    assert power < 0
    print(term, power)
assert 1+t-p > 0 and 1+F(3, 2)*t-3*p/2 > 0
print("crude pointwise curl and absolute residual lose", 1+t-p, 1+F(3, 2)*t-3*p/2)
# Directed cross products before versus after moving the scalar kernel.
def cross(x, y):
    return tuple(x[(d+1)%3]*y[(d+2)%3]-x[(d+2)%3]*y[(d+1)%3]
                 for d in range(3))

def combine(a, v):
    return tuple(sum(c*t for c,t in zip(a,component)) for component in zip(*v))

J = range(7)
a = [F((-1)**i, (i+1)**2) for i in J]
K = [[F(1+(i<x), (1+abs(i-x))**3) for x in J] for i in J]
X = [(1-i, i*i, 2-i) for i in J]
Y = [(2*i, i-3, i%3) for i in J]
Z = [combine(row,Y) for row in K]
left = combine(a,[cross(Z[i],X[i]) for i in J])
def regroup(table):
    W = [combine([a[i]*table[i][x] for i in J], X) for x in J]
    return combine([1]*7, [cross(Y[x], W[x]) for x in J])
assert left == regroup(K) and left != regroup(list(zip(*K)))
print("scalar-kernel regrouping exact, wrong order rejected")
# Both controls have a positive excited component. Only one has an edge.
for gap in (0,1):
    def c(t):
        return exp(-t)+2.**-80*exp(-gap*t)*(1+t)**-8
    early, late = c(1)/c(0), c(501)/c(500)
    assert early < .37 and ((late > .98) == (gap==0))
    print("threshold",gap,"fixed-increment ratios",format(early,'.9g'),format(late,'.9g'))
