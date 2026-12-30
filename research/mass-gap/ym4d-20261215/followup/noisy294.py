"""NR294 finite controls. These do not simulate Wilson or prove the conditional inputs."""
from fractions import Fraction as F
from itertools import product
from math import cos, exp, log, sin


def speeds(precision):
    a, b = F(20, 31), F(1, precision-6)
    r = F(31, 20), F(43, 20), F(11, 4)
    # Enumerate moving neighbors and the first-stage flag pattern.
    out = []
    for center in (0, 1):
        for left, right in product((-1, 0, 1), repeat=2):
            flags = (left, right)  # -1 is a fixed end, 0 unflagged, 1 flagged
            q = flags.count(0)
            first = 2*sum((0 if f < 0 else b if f else a) for f in flags)
            out.append(first*(b if center else 1/r[q]))
    return max(out)


def binary_record():
    # Hidden spin s, two independent noisy observations e and w given s.
    # e models an exterior value. Revealing s itself models an exact pin.
    prior = {-1: F(1, 3), 1: F(2, 3)}
    joint = {}
    for s, e, w in product((-1, 1), repeat=3):
        pe = F(3 if e == s else 1, 4)
        pw = F(5 if w == s else 1, 6)
        joint[s, e, w] = prior[s]*pe*pw
    for s in prior:
        assert sum(v for i, v in joint.items() if i[0] == s) == prior[s]
    def residual(indices):
        groups = {}
        for z, p in joint.items():
            record = tuple(z[j] for j in indices)
            groups.setdefault(record, []).append((z[0], p))
        return sum(sum(p*x*x for x,p in g)-sum(p*x for x,p in g)**2/sum(p for _,p in g)
                   for g in groups.values())
    assert 0 == residual([0, 1]) < residual([1, 2]) < residual([1])


def exact_ratio():
    # A binary segment with two distinct continuations. Test the variance
    # ratio in (4) on its unique nonconstant direction.
    for x, y, a in product((F(1, 1000), F(1, 3), F(1, 2), F(17, 19)), repeat=3):
        p = a*x+(1-a)*y
        sharp = a*x*(1-x)+(1-a)*y*(1-y)
        excess = p*(1-p)-sharp
        c = max(x/y, y/x, (1-x)/(1-y), (1-y)/(1-x))
        assert 0 <= excess <= (c-1)**2*sharp
        if x != y:
            assert excess > 0
    # A shared continuation reinforces the same label across columns.
    # A deterministic comparison pretending that the ratio never compounds fails.
    p, q = F(3, 5), F(2, 5)
    for n in (8, 11):
        mean, cond = F(0), F(0)
        for s in (p,q):
            prob = sum(s**sum(z)*(1-s)**(n-sum(z))
                       for z in product((0,1), repeat=n) if sum(z)>n//2)
            mean += prob/2
            cond += prob*(1-prob)/2
        ratio = (mean*(1-mean)-cond)/cond
        assert (ratio > (p/q-1)**2) == (n == 11)


def bridge():
    # A discrete angular support checks differentiation by two independent
    # formulas. Only the proof uses continuous conditional Wilson estimates.
    beta, a, b = 1.7, .23, -.54
    def score(A, B, x):
        y = (A,)+x+(B,)
        return exp(beta*(sum(cos(u-v) for u,v in zip(y,y[1:]))
                         +sum(.13*sin(u) for u in x)))
    for length in (1, 2, 3):
        paths = list(product((0., .8, -1.4), repeat=length))
        def logZ(A,B):
            return log(sum(score(A,B,x) for x in paths))
        c = exp(logZ(a,b))
        cov = m1 = m2 = 0.
        for x in paths:
            p = score(a,b,x)/c
            f, g = sin(x[0]-a), sin(x[-1]-b)
            m1 += p*f
            m2 += p*g
            cov += p*f*g
        target = beta**2*(cov-m1*m2)
        step = 1.e-4
        estimate = sum(i*j*logZ(a+i*step,b+j*step)
                       for i,j in product((-1,1),repeat=2))/(4*step**2)
        assert abs(estimate-target) < 1.e-6
        assert abs(target-beta**2*cov) > 1.e-3


if __name__ == "__main__":
    assert speeds(9) == F(320, 341) < F(19, 20)
    assert speeds(8) > 1
    binary_record()
    exact_ratio()
    bridge()
    print("Speed, observation, ratio and bridge checks passed.")

    for n in (1, 2, 4, 9, 16):
        u = F(1, 4 * n)
        size = n*n
        ratio = size*u*u/(F(1, 4)-u*u)
        c = (1+2*u)/(1-2*u)
        assert ratio > F(1, 4)
        assert ratio <= (1+(c-1)**2)**size-1
        if n >= 9:
            assert ratio > (c-1)**2
    print('Square-root volume obstruction passed.')

    # (6). Compare the two polar tail bounds and the UV threshold.
    from math import pi, sqrt
    assert 121/(6*pi*pi) > 2 > 5*11/(3*pi*pi)
    for i in range(1, 80):
        theta = pi*i/80
        for j in range(i, 81):
            t = pi*j/80
            assert sin(t)*theta <= sin(theta)*t+1e-12
            assert cos(theta)-cos(t) >= 2*((t-theta)/pi)**2-1e-12
    # Exact product-channel witness: high influence can concentrate
    # entirely in small-resultant coordinates.
    rates = (F(1,3), F(1), F(1,2), F(1))
    for mask in product((0,1), repeat=4):
        if not sum(mask):
            continue
        keep = F(1)
        for i, hit in enumerate(mask):
            if hit:
                keep *= rates[i]
        bad = mask[1]+mask[3]
        assert 1-keep >= F(1,2)*(1-bad)
        if mask == (0,1,0,0):
            assert not 1-keep >= F(1,2)
    print('Polar, UV and exceptional-coordinate checks passed.')
