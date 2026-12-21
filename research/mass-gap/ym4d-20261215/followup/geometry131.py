"""Finite diagnostics for the two circle comparisons. No Wilson simulation."""
from itertools import product
from math import exp, fsum, log, log1p, sqrt


def check(cond):
    if not cond:
        raise AssertionError


def close(a, b):
    check(abs(a-b) < 2e-11 * (1+abs(a)+abs(b)))


def inner(a, b):
    return fsum(x*y for x, y in zip(a, b))


def matmul(a, b):
    return [[inner(r, c) for c in zip(*b)] for r in a]


n = 4
ix = range(n)
v = [[1, 2, 2, 1], [1, 1, -1, -1], [2, -1, -1, 2], [1, -1, 1, -1]]
w = [1, .48, .30, .25]
R = [[fsum(l*r[i]*r[j]/inner(r, r) for r, l in zip(v, w)) for j in ix] for i in ix]
check(min(map(min, R)) > 0)
A = [[[int(i == j) for j in ix] for i in ix]]
for _ in range(24):
    A.append(matmul(A[-1], R))


def g(t):
    z = fsum(l**t for l in w)
    if int(t) == t:
        close(z, fsum(A[int(t)][i][i] for i in ix))
    return log(z)


def pair(p, r):
    z = exp(g(p+r))
    return [[A[p][i][j]*A[r][j][i]/z for j in ix] for i in ix]


def avg(P, fn):
    return fsum(P[i][j]*fn(i, j) for i in ix for j in ix)


def marg(P):
    mu = list(map(fsum, P))
    close(fsum(mu), 1)
    return mu


def statistic(P, F, a):
    mu = marg(P)
    def ll(i, j):
        return log(P[i][j]**2/(F[i][j]*mu[i]*mu[j]))
    return avg(P, ll), log(avg(P, lambda i, j: exp(a*ll(i, j))))


def noisy(P):
    C = [[15**(2-(i ^ j).bit_count())/256 for j in ix] for i in ix]
    return matmul(matmul(C, P), C)


def probability(mu, i, bit):
    past = [j for j in ix if j >> (bit+1) == i >> (bit+1)]
    return fsum(mu[j] for j in past if (j >> bit) & 1)/fsum(mu[j] for j in past)


def kl(a, b):
    return a*log(a/b)+(1-a)*log((1-a)/(1-b))


def check_forecasts(P, F, a, bound):
    mu, nu = marg(P), marg(F)
    def path(i, j, divergence):
        terms = []
        for bit in (1, 0):
            x, y = probability(mu, i, bit), probability(P[i], j, bit)
            terms.extend([(x, probability(nu, i, bit)),
                          (y, probability(F[i], j, bit)),
                          (y, probability(mu, j, bit))])
        return fsum(divergence(*ab) for ab in terms)
    H = lambda i, j: path(i, j, lambda x, y: (x-y)**2)
    close(avg(P, lambda i, j: path(i, j, kl)), statistic(P, F, a)[0])
    if P == F:
        check(log(avg(P, lambda i, j: exp(a*H(i, j)/(1+2*a))))
              <= bound/(1+2*a)+1e-11)
    else:
        check(log(avg(P, lambda i, j: exp(a*H(i, j)/(1+4*a))))
              <= bound/(1+4*a)+1e-11)
    return avg(P, H)


def grid(P, masks):
    # Compute a two-order covariance sum by conditioning the original table,
    # without using conditional KL increments of the previous routine.
    cost = 0.
    for first in (True, False):
        for second in (True, False):
            a, b = masks
            imask, jmask = (a if first else 3-a), (b if second else 3-b)
            imap = [ix] if first else [[i for i in ix if bool(i & a) == z] for z in (False, True)]
            jmap = [ix] if second else [[j for j in ix if bool(j & b) == z] for z in (False, True)]
            for rows in imap:
                for cols in jmap:
                    cell = [[0., 0.], [0., 0.]]
                    for i in rows:
                        for j in cols:
                            cell[bool(i & imask)][bool(j & jmask)] += P[i][j]
                    (z, x), (y, w0) = cell
                    cost += (z*w0-x*y)**2/(z+x+y+w0)**3
    return cost


for p in (2, 4):
    F = pair(p, p)
    coded = noisy(F)
    mi = statistic(coded, coded, .25)[0]
    for masks in product((1, 2), repeat=2):
        cost = grid(coded, masks)
        check(8*cost <= mi <= (256/15)**2*cost)
    for a in (.125, .25, .5, .68):
        top = g((1-a)*2*p)-(1-a)*g(2*p)
        j, m = statistic(F, F, a)
        check(g(2*p)-1e-11 <= j <= m/a+1e-11 and m <= top+1e-11)
        check(statistic(noisy(F), noisy(F), a)[1] <= m+1e-11)
        check_forecasts(noisy(F), noisy(F), a, top)
    for r in (p+1, 2*p, 3*p):
        Q = pair(p, r)
        a = (r-p)/(2*p)
        top = (1+a)*g(2*p)-g(p+r)
        j, m = statistic(Q, F, a)
        check(g(2*p)-1e-11 <= j <= m/a+1e-11 and m <= top+1e-11)
        check(statistic(noisy(Q), noisy(F), a)[1] <= m+1e-11)
        h = check_forecasts(noisy(Q), noisy(F), a, top)
        close(log(avg(Q, lambda i, j: Q[i][j]/F[i][j])),
              g(2*p)+g(2*r)-2*g(p+r))
        if r == 2*p:
            check(avg(Q, lambda i, j: log(Q[i][j]/F[i][j])) < .8*g(2*p))
            print('p, g, raw J, noisy squared forecasts', p, g(2*p), j, h)

# Compare the weighted period sum with the starting heat. At each step
# the left side is computed directly from noisy antipodal readings.
window = 0.
for j in range(12, 25, 4):
    law = noisy(pair(j//2, j//2))
    value = statistic(law, law, .25)[0]
    charge = 4*value/(j*(j-4))
    check(charge <= g(j-4)/(j-4)-g(j)/j+1e-12)
    window += charge
check(0 < window <= g(8)/8)

# On a diagonal transfer the analytic interpolation is exact. The second
# state represents a whole block of equally weighted distinct words.
for a in (.125, .5, .75):
    b, e = 37*log(2), 5.
    t = e-b
    g0 = log1p(exp(e))
    moment = log((exp(a*g0)+exp(e+a*(g0-t)))/(1+exp(e)))
    close(moment, log1p(exp(b+(1-a)*t))-(1-a)*g0)
    check(moment > a*g0+1)  # Moving the earlier heat up to the target fails.

# The block disappears in the mean under a relative period increase,
# yet its selected information stays extensive at sublinear price.
for N in (1200, 12000):
    n0 = int(sqrt(N))*4
    width = int(sqrt(n0))*4
    def entropy(j):
        z = (1-j/n0)*N*log(2)
        return log1p(exp(z))+(j/n0)*N*log(2)*exp(z)/(1+exp(z))
    check(entropy(n0) > .3*N and entropy(n0+width) < .001*N)
    delta = width/n0
    v0 = N*log(2)*delta + log1p(exp(-N*log(2)*delta))
    # A single diagonal word is present in the pair and in each marginal.
    log_r = -N*log(2)/n0
    log_weight = (n0+width)*log_r
    selected_iota = log1p(exp(N*log(2)+log_weight))-log_weight
    close(selected_iota-v0, N*log(2))
    check(v0/N <= .25)
# Sharing a response with itself adds its sampling variance.
x, y = .15, .45
out = [(i-j, (x if i else 1-x)*(y if j else 1-y))
       for i, j in product((0, 1), repeat=2)]
close(fsum(a*b*p*q for a, p in out for b, q in out), (x-y)**2)
check(fsum(a*a*p for a, p in out) > (x-y)**2+.3)

# Evaluate the Poisson rejection bounds with adversarial biases, including
# small biases, the last retained scale, and exact dyadic thresholds.
for x in (1, 10, 100, 100000):
    for d in (0., .001, .08, .25, .5, .9):
        u, lo, hi = 1., 0., 0.
        while True:
            lo += x*u*.5*(d*d >= u)
            hi += x*u*(2*(4*x)**-8 if 16*d*d <= u else 1)
            if 16*x*u <= 1:
                break
            u /= 4
        check(lo+1/128+1e-12 >= x*d*d/8)
        check(hi <= 22*x*d*d+.001)
check(exp(-22/200-.001) > .88 and exp(-32/8+1/128) < .02)

# Exact heat and binary mutual information for a gapped product versus
# a soft array and zero or arbitrarily slow single hidden levels.
for S in (128, 512, 1024):
    def binary(E):
        r = exp(-log(S)*E)
        z = 2*r/(1+r*r)
        def ent(u):
            return u*log(u) if u > 0 else 0.
        return log1p(r*r), (ent(1+z)+ent(1-z))/2
    gapped, info = binary(2.)
    check(0 < gapped*S**3 < info*S**3 < 3/S)
    for E in (0., S**-2):
        h, i = binary(E)
        check(.69 < h <= i+1e-11 <= log(2)+1e-10)
    h, _ = binary(1/log(S))
    check(h*int((S/log(S))**3) > S)
print('Interpolation, forecast chains, biased replication and spectral controls verified.')
