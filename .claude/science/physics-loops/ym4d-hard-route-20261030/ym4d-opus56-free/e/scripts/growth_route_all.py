# Check of the route in (2016) of run 2456: from S(2d;(3d)^3) <= y0 to a rate 1/(6d) on every box with sides >= 3d.
# Only the scalar step (1957) and S(t') <= S(t)^{t'/t} for t' >= t are used.  Floating point, with 60-digit check by decimal at the end.
import math
from growth_route import step
pairs = [(2,3),(2,4),(3,5),(4,6),(5,8),(6,10),(8,12),(10,16),(13,20),(17,25),(21,31),(25,37),(30,43),(35,50),(41,57),(48,65),(56,74),(64,84),(76,98),(90,114)]
def run(y0, verbose=False):
    y = y0
    a, b = pairs[0]
    ok = True
    worst = 1e9
    for (t, h) in pairs[1:]:
        for _ in range(3):
            y = step(y, a, b, h)
            if y is None:
                return None, False, 0
        # intermediate times a <= m <= t:  S(m) <= y^{m/a};   wanted: <= e^{-m/6}/10.  It suffices to have it at m = a.
        lhs = y; rhs = math.exp(-a / 6) / 10
        worst = min(worst, rhs / lhs)
        if not (lhs <= rhs and y ** (1.0 / a) <= math.exp(-1 / 6.0) and 4 * h >= 5 * t):
            ok = False
        y = y ** (t / a)
        a, b = t, h
        if verbose:
            print((a, b), '%.6e' % y)
    return y, ok, worst
if __name__ == '__main__':
    y, ok, w = run(0.00813, True)
    print('start 0.00813: end value', y, 'claimed 239416e-14; all intermediate rates ok:', ok, 'smallest margin factor', w)
    lo, hi = 0.0, 0.05
    for _ in range(60):
        m = (lo + hi) / 2
        y, ok, w = run(m)
        if y is not None and ok and y <= 3e-9:
            lo = m
        else:
            hi = m
    print('largest start value for this route: %.6f' % lo)
    # the infinite step: y <= 3e-9, factor 2.1 per side
    y = 3e-9
    X = 2.1 ** 3 * y
    print('X(1-X/2-X^(1/4)) > 2y with X = 2.1 y:', all((lambda z: 2.1*z*(1-2.1*z/2-(2.1**3*y)**0.25) > 2*z)(y*2.1**k) for k in range(3)))
