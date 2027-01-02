# Independent check of the scalar route (1957)-(1959) of run 2456, and a search for better thresholds.
# One step: change one spatial side b -> h at fixed time a.  y = S(a;B), x = S(a;H):
#     b log(1+x) - a log(1+x^{b/a}) <= h log(1+y)                                  (1957)
# The left side increases on 0 <= x < 1.  If h log(1+y) < (b-a) log 2 then x is at most the root in [0,1).
import math, sys

def lhs(x, a, b):
    return b * math.log1p(x) - a * math.log1p(x ** (b / a))

def step(y, a, b, h):
    """largest x in [0,1) allowed by (1957), or None if x >= 1 cannot be excluded"""
    if h == b:
        return y
    t = h * math.log1p(y)
    if t >= (b - a) * math.log(2):
        return None
    lo, hi = 0.0, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        if lhs(m, a, b) < t:
            lo = m
        else:
            hi = m
    return hi

def route(y, pairs):
    a, b = pairs[0]
    for (t, h) in pairs[1:]:
        for _ in range(3):
            y = step(y, a, b, h)
            if y is None:
                return None
        y = y ** (t / a)
        a, b = t, h
    return y

short = [(3, 4), (4, 6), (4, 8)]
long_ = [(2, 4), (3, 5), (4, 6), (5, 8), (6, 10), (8, 13), (10, 16), (13, 20), (17, 26), (21, 33), (27, 41), (32, 50), (32, 64)]

def dedupe(start, rest):
    out = [start]
    for p in rest:
        if p != out[-1]:
            out.append(p)
    return out

if __name__ == '__main__':
    print('table of run 2456: initial cap, route, final S (claimed <= 1/200)')
    for cap, start, rest in ((0.0049, (2, 3), short), (0.0144, (2, 4), short), (0.0085, (2, 3), long_), (0.0272, (2, 4), long_)):
        r = dedupe(start, rest)
        y = route(cap, r)
        print(cap, start, '->', r[-1], y, 'OK' if y is not None and y <= 0.005 else 'FAILS')
        # largest initial value that this route tolerates
        lo, hi = 0.0, 1.0
        for _ in range(60):
            m = (lo + hi) / 2
            z = route(m, r)
            if z is not None and z <= 0.005:
                lo = m
            else:
                hi = m
        print('   largest initial value for this route: %.6f' % lo)
