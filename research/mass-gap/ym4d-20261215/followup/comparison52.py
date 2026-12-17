"""QC52. Deterministic finite algebra and rounded adverse controls. Python 3."""
from fractions import Fraction as Q
from itertools import product
from math import comb, exp, fsum, lgamma, log, log1p, pi, prod, sqrt


def multiply(x, y):
    # Units encoded as +-(1,i,j,k) by +-(1,2,3,4).
    table = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))
    return table[abs(x)-1][abs(y)-1] * (1 if x*y > 0 else -1)


def inverse(x):
    return x if abs(x) == 1 else -x


def real(x):
    return x if abs(x) == 1 else 0


def loop(seq):
    value = 1
    for x in seq:
        value = multiply(value, x)
    return value


def square():
    # Q8 is an exact second-moment quadrature here. Each gauge occurs twice.
    unit = (-4, -3, -2, -1, 1, 2, 3, 4)
    amp = Q(2, 5)
    for true in ((2, 3, -4, 1), (3, 2, 4, -1)):
        for labels in ((1, 1, 1, 1), (2, 4, 3, 1), (1, 2, 3, 1)):
            acc = 0
            for g in product(unit, repeat=4):
                a = 1
                for i, obs in enumerate(labels):
                    x = multiply(multiply(g[i], true[i]), inverse(g[(i+1) % 4]))
                    a *= 5 + 2*real(multiply(inverse(obs), x))
                acc += a
            v = Q(acc, 5**4 * len(unit)**4)
            pred = 1 + amp**4 * real(loop(true))*real(loop(labels))/64
            assert v == pred
            if pred != 1:
                assert v != 1  # independent vertex frames on every edge
                assert v != 1 + (pred-1)*4  # missing one dimension division
    print("quaternion plaquette: common-frame coefficient", amp**4/64)


def haar(k):
    if k % 2:
        return Q(0)
    j = k//2
    return Q(comb(2*j, j), (j+1)*4**j)


def characters():
    # Integrate the actual powers against S^3 Haar moments and Chebyshev U_j.
    for b in range(1, 15):
        def moment(k):
            return sum(comb(b, l)*haar(k+l) for l in range(b+1))
        mass = moment(0)
        assert 2*(1-moment(1)/mass) == Q(6, b+3)
        prev, cur = [], [1]
        for j in range(b+3):
            val = sum(a*moment(k) for k, a in enumerate(cur))/(mass*(j+1))
            theory = prod(Q(b-i, b+3+i) for i in range(j))
            assert val == theory
            nxt = [0] + [2*a for a in cur]
            for k, a in enumerate(prev):
                nxt[k] -= a
            prev, cur = cur, nxt
    print("beta kernels: moments and all nonzero coefficients through b=14")
    for n in (100, 10000, 1000000):
        b = int(2*n/log(n))
        rho = exp(-n*log1p(3/b))
        print("line", n, b, "n^3 rho^2", format(n**3*rho**2, ".7g"),
              "n^2 rho", format(n*n*rho, ".7g"))


def entropy_check():
    # A finite input, tilted rows and four binary reference coordinates.
    prior = (Q(1, 3), Q(1, 2), Q(1, 6))
    cols = list(product((-1, 1), repeat=4))
    weights = ((2, -1, 2, 0), (-2, 1, 1, -2), (1, -2, 0, 2))
    rows = [[prod(1+Q(a*y, 1000) for a,y in zip(w, d)) for d in cols] for w in weights]
    assert all(sum(row) == len(cols) for row in rows)
    unnorm = (Q(0), Q(4), Q(9))
    grad = (Q(2), Q(0), Q(1))
    def dot(p, x):
        return sum(a*t for a,t in zip(p, x))
    r = [x/dot(prior, unnorm) for x in unnorm]
    def ent(p):
        mean = dot(p, r)
        return fsum(float(a*x)*log(float(x/mean)) for a,x in zip(p,r) if x)
    v = 4*log(1002/998)**2/8
    z = v + 2*sqrt(v*log(12*len(cols)))
    lower = exp(-2*z)-(exp(2*z)-1)**2/2
    assert lower > 0
    base = ent(prior)
    for i in range(len(cols)):
        mass = [prior[k]*rows[k][i] for k in range(3)]
        post = [x/sum(mass) for x in mass]
        center = dot(post, r)
        breg = fsum(float(a)*(float(x)*log(float(x))-float(x)+1 if x else 1)
                    for a,x in zip(post,r))
        rem = float(center)*log(float(center))-float(center)+1
        assert abs(ent(post) - (breg-rem)) < 2e-14
        assert ent(post) >= lower*base
        assert dot(post, grad) <= exp(2*z)*dot(prior, grad)
    mixed = [float(dot(prior, vcol)) for vcol in zip(*rows)]
    for q in (-17, -1, 0.5, 2, 23):
        logmom = log(fsum(x**q for x in mixed)/len(cols))
        assert logmom <= v*(q*q+max(0,-q)) + 1e-14
    print("posterior entropy: single-label transfer factor", format(exp(2*z)/lower, ".8f"))


def rare_control():
    # Reference sign event and exact likelihood ratio of its two probabilities.
    c = 4/(3*pi)
    for k in (32, 64, 128, 256):
        J, s, r = k**3, k*k, 1/(k*k)
        m = (J+s)//2
        neglogp = J*log(2) - lgamma(J+1) + lgamma(m+1) + lgamma(J-m+1)
        odds = s*(log1p(c*r)-log1p(-c*r))
        assert abs(odds-2*c) < 2*r*r
        assert abs(neglogp-k/2) < 2*log(k)
        print("rare event", k, "negative log mass / k", format(neglogp/k, ".7f"),
              "log odds", format(odds, ".7f"))


if __name__ == "__main__":
    square()
    characters()
    entropy_check()
    rare_control()
