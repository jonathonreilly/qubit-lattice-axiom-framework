"""MP37 small probability controls, no Wilson samples. Uses Python stdlib."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp, log, e


def h(parts):
    return -sum(float(x) * log(float(x)) for x in parts if x)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


# One normalized second difference at disjoint positions of an iid sign field.
# Choose the binary record to be the first sign in each triple.
tr = list(product((-1, 1), repeat=3))
g = [F(a - 2*b + c, 4) for a, b, c in tr]
score = sum(t[0]*x for t, x in zip(tr, g)) / len(g)
require(score == F(1, 4), "coefficient at the first site")
require(sum(g) == 0 and sum(x*x for x in g)/8 == F(3, 8), "second difference")
pmf = {x: F(g.count(x), len(g)) for x in set(g)}
joint = {(z, x): F(sum(t[0] == z and y == x for t, y in zip(tr, g)), 8)
         for z in (-1, 1) for x in pmf}
mi = h(pmf.values()) + log(2) - h(joint.values())
# Exact moments of the mean under every fixed sign pattern by symmetry.
# Compare independent convolution to the even-moment recursion.
M, orders = 16, 6
p = {F(0): F(1)}
mom = [F(1)] + [F(0)] * orders
single = [sum(a*x**(2*i) for x, a in pmf.items()) for i in range(orders+1)]
for j in range(M):
    new = {}
    for x, a in p.items():
        for y, b in pmf.items():
            s = x + (-1)**j * y
            new[s] = new.get(s, 0) + a*b
    p = new
    mom = [sum(comb(2*i, 2*k)*mom[k]*single[i-k] for k in range(i+1))
           for i in range(orders+1)]
for i in range(1, orders+1):
    require(sum(a*x**(2*i) for x, a in p.items()) == mom[i], "moment recursion")
    require(mom[i]/M**(2*i) <= (F(i, M))**i, "iid moment test")
# The unit constant is used for this iid control only.
mgf = sum(float(a)*exp(float(x*x)/(2*e*M)) for x, a in p.items())
require(mgf < 2 and mi > float(score**2)/(2*e), "KL score")
require(F(3, 8) > F(1, M), "same triple repeated must break the iid bound")
print("iid line   score", score, "information per site %.8f exp moment %.8f" % (mi, mgf))
print("repeated-triple control exceeds iid second-moment estimate")


def transition(p, t):
    # With probability t retain the label, otherwise resample from p.
    return [[t*(i == j) + (1-t)*p[j] for j in range(len(p))]
            for i in range(len(p))]


def act(k, a):
    return [sum(x*y for x, y in zip(row, a)) for row in k]


def entropy(j, p):
    return sum(float(a)*log(float(a/b)) for a, b in zip(j, p) if a)


def tilted(p, d, t):
    k = transition(p, t)
    joint = [x*y for x, row in zip(p, k) for y in row]
    prod = [x*y for x in p for y in p]
    w = [x*x for x in d for _ in p]
    q = sum(x*y*y for x, y in zip(p, d))
    o = sum(x*min(a, b) for a, b, x in zip(joint, prod, w))
    direct = q - sum(x*abs(a-b) for a, b, x in zip(joint, prod, w))/2
    require(direct == o, "meet versus variation")
    jt = [a*x/q for a, x in zip(joint, w)]
    pt = [b*x/q for b, x in zip(prod, w)]
    it, ik = entropy(jt, pt), entropy(joint, prod)
    require(float(o/q) >= exp(-it)/2 - 1e-12, "tilted affinity")
    require(it <= max(map(float, w))*ik/float(q)+1e-11, "weighted KL")
    return o, q


p = [F(1, 2), F(1, 3), F(1, 6)]
u = [F(1), F(0), F(-1, 2)]
# Independent Markov sign with lag-one eigenvalue 1/2. D is the difference
# between the sign times u read at times 1 and 2. Y records only the label.
for t in (F(1), F(7, 8), F(1, 3), F(0)):
    k = transition(p, t)
    v = act(k, u)
    d = [x/2 - y/4 for x, y in zip(v, act(k, v))]
    o, q = tilted(p, d, t**4)
    # Check q directly by the autocovariance at lags 2, 3 and 4.
    corr = []
    v = u
    for r in range(5):
        corr.append(sum(x*y*z for x, y, z in zip(p, u, v))/2**r)
        v = act(k, v)
    require(q == corr[2]-2*corr[3]+corr[4], "reflected temporal difference")
    same = sum((x*y)**2 for x, y in zip(p, d))
    require(o == t**4*same + (1-t**4)*q, "diagonal and product mixture")
    if t == 1:
        require(o < q and o == same, "static phase")
        require(o != q*sum(x*x for x in p), "unweighted substitution must fail")
        print("static case   q", q, "weighted overlap", o, "unweighted times q",
              q*sum(x*x for x in p))
print("four reversible label laws   meet, reflected difference and KL tested")

# One atom plus a growing discrete approximation to a diffuse remainder.
for n in (2, 8, 64):
    masses = [F(1, 2)] + [F(1, 2*n)]*n
    unweighted = sum(x*x for x in masses)
    a, q = tilted(masses, [0]+[F(1, 4)]*n, F(1))
    b, _ = tilted(masses, [F(1, 4)]+[0]*n, F(1))
    require(a == F(1, 64*n) and b == F(1, 64), "excited atom")
    require(unweighted > F(1, 4) and a < b, "inactive atom trap")
    print("labels %2d   collision %s   diffuse excitation %s   atom excitation %s"
          % (n+1, unweighted, a, b))
# Splitting an atom into a visible and an invisible child can leave the
# collision probability for excitation-tilted phase weights unchanged.
before, after = [F(1)], [F(1, 3), F(2, 3)]
require(sum(x*x for x in before) > sum(x*x for x in after), "unweighted split")
require(sum(x*x for x in [1, 0]) == 1, "excitation-only split is invisible")
print("unweighted collision drops from 1 to 5/9 for an invisible child")

# A surviving slow sign at fixed physical gap S, but independent after
# first sending S to infinity at every finite cutoff.
for length in (8, 32, 128):
    t = exp(-1.0/length**2)
    meet = 1-t/2
    after = 1-t**(length**3)/2
    require(meet < 0.51 and after > 0.999, "order of limits")
    print("L %3d   sign overlap at 1 %.8f   at L^3 %.8f" % (length, meet, after))

# A finite boundary channel with nonuniform marginal. Density is relative
# to uniform counting probability. Compare the meet before and after a
# conditionally independent interior record is appended.
rows = [[F(9, 10), F(1, 10), 0], [F(1, 5), F(3, 5), F(1, 5)],
        [0, F(1, 2), F(1, 2)]]
channel = transition([F(1, 4), F(1, 2), F(1, 4)], F(1, 3))
marg = [sum(x*r[j] for x, r in zip(p, rows)) for j in range(3)]
tight = 3 * max(max(r) for r in rows)
weights = [F(1, 4), F(1), F(4)]
q = sum(x*w for x, w in zip(p, weights))
small = sum(x*w*min(y, b) for x, w, row in zip(p, weights, rows)
            for y, b in zip(row, marg))
large = sum(x*w*min(y*c, b*c) for x, w, row in zip(p, weights, rows)
            for y, b, ch in zip(row, marg, channel) for c in ch)
info = sum(float(x)*entropy(row, marg) for x, row in zip(p, rows))
require(small == large and small >= q**2 / (4*tight), "boundary meet")
require(info <= log(float(tight)), "boundary information")
# The channel to an extra observation of X would invalidate screening.
wrong = sum(x*x*w for x, w in zip(p, weights))
require(wrong < small, "uncut dependence on X")
print("boundary overlap", small, "screened", large, "leaking", wrong)

# Each forest edge is unconstrained after independent sign changes at vertices.
# All four transformed edges retain a single cycle invariant.
from collections import Counter
records = [tuple(g[i]*g[(i+1)%4] for i in range(4))
           for g in product([-1, 1], repeat=4)]
require(len(Counter(z[:3] for z in records)) == 8, "tree gauge")
require(set(Counter(z[:3] for z in records).values()) == {2}, "tree not Haar")
require(len(Counter(records)) == 8, "a chord must be retained")
tilt = [a*b/sum(c*d for c,d in zip(p, weights)) for a,b in zip(p, weights)]
require(h(tilt) >= -log(max(tilt)) - 1e-12, "entropy maximum")
require(h(tilt) <= max(weights)*h(p)/q + 1e-12, "tilted entropy")
print("forest uniform, cycle retained, finite entropy and excitation bound checked")
