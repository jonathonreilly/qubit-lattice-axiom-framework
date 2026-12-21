"""Run with python3 converse138.py. Standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log


def constants():
    # Independent rational upper e^x <= 1/(1-x) on [0,1).
    h = Q(1, 10**7)
    assert (1+h)/(1-5*h/16)-1 < Q(14, 10)*h
    assert h < Q(1, 3000)**2
    assert 1/(1-Q(5, 4*3000)) < Q(101, 100)
    assert Q(101, 100)*Q(14, 10)/4 < 1
    enlargement = 5*2**30
    assert enlargement**6 < 2**198 and 198-8192 < -4096
    # e > 8/3 and e > 2.
    assert 8*10*Q(1, 2**512) < Q(1, 2048)**2
    assert Q(896, 1) < (12*Q(8, 3))**2
    bound = Q(57, 4)*Q(7, 2048)**2
    assert bound < Q(1, 6000)
    print("rational ceiling", bound)


def dot(x, y):
    return sum(u*v for u, v in zip(x, y)) % 2


def triangular(p, q):
    return sum((a-b)**2/(2*(a+b)) for a, b in zip(p, q) if a+b)


def charge(period):
    # Integrate the 8 twists in squared amplitudes. One charge survives.
    p = Q(1, period)
    prob = [p, 1-p]
    c = (1-2*p)**(period//2)
    w = 1/(1+c*c)
    signs = list(product(range(2), repeat=3))
    q = (1, 0, 1)
    pair = []
    for x, y in product(range(2), repeat=2):
        if x*y:
            # Weighted ± signs are evaluated before squaring.
            entries = [1-p+(-1)**dot(q, a)*c for a in signs]
            assert min(entries) > 0
            v = sum(z*z for z in entries)/len(signs)
        else:
            v = prob[x]*prob[y]
        pair.append(w*v)
    assert sum(pair) == 1
    marg = [sum(pair[:2]), sum(pair[2:])]
    val = triangular(pair, [i*j for i, j in product(marg, repeat=2)])
    low = w*(1-w)**2*p*p/(2*(1+w))
    assert val >= low > 0
    return float(val*period**2), float(low*period**2)


def neutral():
    # For the two-level transfer the actual squared normalized antipode
    # has covariance c. The final coordinate cost uses its true marginal.
    for m in (8, 32, 128, 512):
        half = (1-Q(1, m*m))**(m//2)
        a = (1+half)**2/(2*(1+half**2))
        b = 1-a
        corr = 2*half/(1+half**2)
        val = triangular([a, b], [Q(1, 2)]*2)
        assert val == corr**2/(4-corr**2) and val > Q(1, 4)
        assert half**2 > Q(1, 4)
    print("hidden neutral final cost", float(val))
    # Rescaled ratio avoids underflow of both waited norms.
    eps = 1e-90
    fast, slow = 2., .001
    def ret(w):
        log_ratio = log(1-eps**2)-2*log(eps)-2*(fast-slow)*w
        ratio = exp(log_ratio)
        return (ratio*exp(-2*fast)+exp(-2*slow))/(1+ratio)
    assert ret(0) < .02 and ret(200) > .99
    print("unit-time squared returns", ret(0), ret(200))


if __name__ == "__main__":
    constants()
    for k in (8, 32, 128, 512):
        print("period, scaled cost, lower", k, *charge(k))
    neutral()
