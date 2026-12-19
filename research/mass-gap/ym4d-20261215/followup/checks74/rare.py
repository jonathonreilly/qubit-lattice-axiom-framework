"""RL74 comparison with an unlikely pin in a binary chain."""
from fractions import Fraction
from itertools import product
from math import log, log1p, prod

import os
import resource
import sys


def check_limits():
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
        assert os.environ[key] == "1"
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss * (1 if sys.platform == "darwin" else 1024) < 2_000_000_000
    return rss


check_limits()


def weights(r, t, rare, changed=False):
    # Boundary signs change together, coefficient t from -1 to 1.
    n = 2*r-1
    z, event, tilt, total, numerator = 0, 0, 0, 0, 0
    for x in product((-1, 1), repeat=n):
        b = x[0]+x[-1]
        w = prod(100 + a*c for a,c in zip(x, x[1:]))
        w *= prod(8+u*(-1)**i for i,u in enumerate(x))
        if x[r-1] < 0:
            w *= rare
        if changed:
            w *= 10_000 if x[r-1] > 0 else 1
        wt = w*(100+t*x[0])*(100+t*x[-1])
        z += wt
        if x[r-1] > 0:
            event += wt
        if t == 0:
            total += wt*b
            if x[r-1] > 0:
                tilt += wt*b
        numerator += w*b*100*(x[r-1] > 0)
    diff = Fraction(tilt, 100*event)-Fraction(total, 100*z)
    return Fraction(event, z), diff, Fraction(numerator, z)


def logratio(x, y):
    return log1p(float(x/y-1))


for r in range(1, 7):
    for rarity in (1, 10**50, 10**150):
        a = weights(r, -1, rarity)[0]
        b = weights(r, 1, rarity)[0]
        p, derivative, num = weights(r, 0, rarity)
        # Compare the tilted expression with a centered rational difference.
        h = Fraction(1, 10**8)
        slope = (weights(r,h,rarity)[0]-weights(r,-h,rarity)[0])/(2*h*p)
        assert abs(slope-derivative) < Fraction(1, 10**18)
        assert num != derivative*p
        q = 0.10
        assert 0 < abs(logratio(b, a)) <= 2*q**r
        if rarity > 1:
            assert p < Fraction(2, rarity)
    print(f"distance {r}, log ratio {logratio(b,a):.4e}, rare probability {float(p):.4e}")
    changed = weights(r, 1, rarity, True)[0]
    assert logratio(changed, b) > log(9999)
print("all 18 normalizer checks passed, changing the center label breaks the bound")
print("peak RSS", check_limits(), file=sys.stderr)
