"""TC114. Deterministic floating diagnostics, no trajectory data or certified errors."""
from itertools import product
from math import exp, log
import numpy as np


def relative(p, q):
    return float(np.sum(p * np.log(p/q)))


def information(p):
    return relative(p, np.outer(p.sum(axis=1), p.sum(axis=0)))


def equal(a, b):
    assert abs(a-b) < 2.e-11 * (1+abs(a)+abs(b)), (a, b)


def power(k):
    return np.linalg.matrix_power(R, k)


def heat(k):
    return log(np.trace(power(k)))


def arc(lag, period):
    out = power(lag) * power(period-lag)
    return out/out.sum()


def bit(joint, a, c, place):
    """Return the normalized next-bit probabilities at fixed binary prefixes."""
    block = joint[a[0]:a[1], c[0]:c[1]]
    if place == 0:
        return block.reshape(2, -1).sum(axis=1)/block.sum()
    return block.reshape(len(block), 2, -1).sum(axis=(0, 2))/block.sum()


def prefixes(k, m):
    length = 1 << (m-k)
    return [(i*length, (i+1)*length) for i in range(1 << k)]


def binary_costs(q, p, m):
    first = second = energy = wrong = 0.
    for i in range(m):
        for k in [0, 1]:
            for a in prefixes(i+k, m):
                for c in prefixes(i, m):
                    probq = q[a[0]:a[1], c[0]:c[1]].sum()
                    probp = p[a[0]:a[1], c[0]:c[1]].sum()
                    u, v = bit(q, a, c, k), bit(p, a, c, k)
                    first += probq * relative(u, v)
                    wrong += probp * relative(u, v)
                    energy += probq * (u[1]-v[1])**2
        for j in range(m):
            for a in prefixes(i, m):
                for c in prefixes(j, m):
                    t = q[a[0]:a[1], c[0]:c[1]]
                    weight = t.sum()
                    table = t.reshape(2, len(t)//2, 2, t.shape[1]//2).sum(axis=(1, 3))/weight
                    second += weight * information(table)
                    energy += weight * np.linalg.det(table)**2
    equal(first, relative(q, p))
    equal(second, information(q))
    assert energy <= first+second <= 32*energy
    assert abs(first-wrong) > 1.e-10
    return first, second, energy


# Dense, strictly positive, nonuniform transfer. No stochastic normalization by rows.
V = np.array([[5., 1., 2., 1.], [1., 5., 1., 1.],
              [1., 1., 4., 1.], [1., 1., 2., 6.]])
eigenvalues, evecs = np.linalg.eigh(V @ V.T)
R = (V @ V.T)/eigenvalues[-1]
psi = abs(evecs[:, -1])
d, B = 2, 4
P = arc(d, B)
stationary = np.outer(psi, psi)*power(d)
equal(stationary.sum(), 1.)
equal(relative(stationary, P)+information(stationary), heat(B))
for L in [6, 7, 8, 12, 17]:
    Q = arc(d, L)
    D, I = relative(Q, P), information(Q)
    marg = relative(Q.sum(axis=1), P.sum(axis=1))
    upper = heat(B)+B/(L-B)*(heat(B)-heat(L)-marg)
    assert heat(B)-1.e-12 <= D+I <= upper+1.e-12
    equal(D+I-heat(B), np.sum(Q*np.log(
        power(L-d)**2 / np.outer(np.diag(power(L)), np.diag(power(L))))))
    print("B,L,G_B,F_L,upper", B, L, *[f"{v:.11g}" for v in [heat(B), D+I, upper]])

# Replication by actual enumeration on the 2r-cycle versus r independent pairs.
r = 3
Q, K = arc(d, r*B), power(d)
D, I = relative(Q, P), information(Q)
u, ref = [], []
for word in product(range(4), repeat=2*r):
    u.append(np.prod([K[word[j-1], word[j]] for j in range(2*r)]))
    ref.append(np.prod([P[word[j], word[j+1]] for j in range(0, 2*r, 2)]))
u = np.array(u)/sum(u)
ref = np.array(ref)
equal(ref.sum(), 1.)
cycle = relative(u, ref)
equal(cycle, r*heat(B)-heat(r*B))
excess = 0.
for j in range(1, r):
    pair_info = information(u.reshape(16**j, 16, -1).sum(axis=2))
    assert pair_info >= I-1.e-12
    excess += pair_info-I
equal(cycle, r*D+(r-1)*I+excess)
assert D+excess <= heat(B)-heat(r*B)+1.e-12
assert abs(cycle-r*D) > 1.e-5 and abs(cycle-relative(ref, u)) > 1.e-5
print("cycle cost and residual", f"{cycle:.11g}", f"{excess:.11g}")

# Two noisy binary tests on each row, with a repeated test. Physical row 0..3.
labels = np.array([[i//2, i%2, i//2] for i in range(4)])
outcomes = np.array(list(product(range(2), repeat=3)))
channel = np.prod(np.where(labels[:, None, :] == outcomes, .75, .25), axis=2)
p, q = channel.T @ P @ channel, channel.T @ Q @ channel
first, second, energy = binary_costs(q, p, 3)
assert first+second <= D+I
print("observed D,I,energy", *[f"{v:.11g}" for v in [first, second, energy]])

# One hidden exterior carries all cross-response even when both bits are
# conditionally independent. A previous pair of opposite noisy reads remains pinned.
prior = np.array([.3, .7])
a, b = np.array([.25, .75]), np.array([.75, .25])
post = prior*a*b
post /= post.sum()
joint = sum(post[i]*np.outer([1-a[i], a[i]], [1-b[i], b[i]]) for i in range(2))
cov = np.linalg.det(joint)
equal(cov, post @ (a*b) - (post @ a)*(post @ b))
assert abs(cov) > .01
# Second experiment with a changed earlier likelihood.
changed = prior*a*(1-b)
changed /= changed.sum()
assert abs(changed @ (a*b) - (changed @ a)*(changed @ b)-cov) > .001

# Exact binomial tail against the conservative exponential penalty used in (6).
from math import comb
for ell, penalty in [(41, 2.), (101, 6.), (201, 12.)]:
    tail = sum(comb(ell, k)*3**(ell-k) for k in range(ell//2+1, ell+1))/4**ell
    assert tail*(exp(penalty)-1) <= exp(-ell/8+penalty)

# Uniform lazy transfer. Varying alphabet makes I_P too large and I_Q too small.
for m0 in [100, 10000, 1000000]:
    x = 1./m0**.5
    t = lambda n: (1+(m0-1)*x)*(1+(m0-1)*x**(n-1))/(m0*(1+(m0-1)*x**n))
    tB, tL = t(2), t(20)
    binary = lambda v: np.array([v, 1-v])
    long = relative(binary(tL), binary(1./m0))
    short = relative(binary(tB), binary(1./m0))
    discrepancy = relative(binary(tL), binary(tB))
    g = log(1+(m0-1)*x*x)
    assert long < g < short and g <= long+discrepancy+1.e-13
    print("alphabet,G_B,I_Q,I_P,D", m0, *[f"{v:.8g}" for v in [g,long,short,discrepancy]])

# The complementary adverse case is a binary sign with energy S^{-2}.
S = 1000
u = lambda w: (1-exp(-1/(8*S)))*(1-exp(-w/(8*S)))/(2*(1+exp(-(1+w)/(8*S))))
assert relative(binary(u(7)), binary(u(1))) < 1.e-6
assert relative(binary(u(7)), binary(.5)) > .69
print("opposite-sign, period, prefix, independence and shared-exterior controls passed")

# Supplemental (7). Direct summation on an odd circle, and a separated pair
# of unequal-length slabs. Use every row for the entropy curvature test.
period = 7
ell = {j: np.sum(arc(j, period)*np.log(power(j))) for j in range(1, period)}
last = np.diag(power(period))
ell[period] = np.sum(last*np.log(last))/last.sum()
e = [ell[period-j]-ell[period] for j in range(period)]
assert min(np.diff(e)) > -1.e-12
assert min(np.diff(e, n=2)) > -1.e-12
for j in range(1, period):
    equal(information(arc(j, period)), heat(period)+e[j]+e[period-j])
both = np.zeros((16, 64))
for x0, x1, x2, x3, x4, x5, x6 in product(range(4), repeat=7):
    path = [x0, x1, x2, x3, x4, x5, x6]
    both[4*x0+x1, 16*x3+4*x4+x5] += np.prod(
        [R[path[i-1], path[i]] for i in range(period)])
both /= both.sum()
slabs = information(both)
row = information(arc(2, period))
equal(slabs, heat(period)+2*e[5]-e[1]-e[2])
assert row < slabs <= 2*row-heat(period)
print("slabs, row alone, upper", *[f"{v:.11g}" for v in [slabs, row, 2*row-heat(period)]])

# Supplemental (8)-(9). Distinct noisy codewords have positive column
# overlaps. Preserving their total weight matters for the product affinity.
gram = np.sqrt(channel) @ np.sqrt(channel).T
off = gram.sum()-np.trace(gram)
prior = Q.sum(axis=1)
posteriorjoint = prior[:, None]*channel
posterior = posteriorjoint/posteriorjoint.sum(axis=0)
uncertainty = -np.sum(posteriorjoint*np.log(posterior))
assert uncertainty <= 2*log(1+off)
assert 0 <= I-second <= 2*uncertainty
observed_cost = -2*log(np.linalg.svd(np.sqrt(p), compute_uv=False)[0])
equal(-2*log(np.linalg.svd(np.sqrt(P), compute_uv=False)[0]), heat(B))
assert heat(B)-2*log(np.linalg.norm(gram, 2)) <= observed_cost <= first+second
print("code entropy and finite affinity bounds passed")
