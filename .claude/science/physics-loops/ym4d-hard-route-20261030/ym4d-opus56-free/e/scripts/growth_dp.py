# Search for good integer routes for the scalar step (1957), then verify them forward with inflated rounding.
# State (a,b): time a*d, spatial cube side b*d, valid for every integer d >= 1.
import math, sys
from growth_route import step

def cube_step(y, a, b, h):
    for _ in range(3):
        y = step(y, a, b, h)
        if y is None:
            return None
        y *= 1 + 1e-9
    return y

AMAX, RMAX = 40, 4.0
states = [(a, b) for a in range(1, AMAX + 1) for b in range(a + 1, int(RMAX * a) + 1)]
# base: a value from which plain doubling (a,b)->(2a,2b) contracts at once (checked numerically, only for the search)
best = {}
nxt = {}
def contracts(y, a, b):
    for _ in range(6):
        z = cube_step(y, a, b, 2 * b)
        if z is None:
            return False
        z = z * z
        if z > 0.9 * y:
            return False
        y = z
    return True
for (a, b) in states:
    lo, hi = 0.0, 0.3
    for _ in range(40):
        m = (lo + hi) / 2
        if contracts(m, a, b):
            lo = m
        else:
            hi = m
    best[(a, b)] = lo
    nxt[(a, b)] = 'double'
order = sorted(states, key=lambda p: -p[0])
for sweep in range(6):
    changed = 0
    for (a, b) in order:
        for t in range(a, min(AMAX, 2 * a) + 1):
            for h in range(max(b, t + 1), min(int(RMAX * t), int(1.8 * b) + 1) + 1):
                if (t, h) == (a, b):
                    continue
                goal = best[(t, h)] ** (a / t)
                cur = best[(a, b)]
                z = cube_step(cur * 1.0005, a, b, h) if h > b else cur * 1.0005
                if z is None or z > goal:
                    continue
                lo, hi = cur, 1.0
                for _ in range(30):
                    m = (lo + hi) / 2
                    z = cube_step(m, a, b, h) if h > b else m
                    if z is not None and z <= goal:
                        lo = m
                    else:
                        hi = m
                best[(a, b)] = lo
                nxt[(a, b)] = (t, h)
                changed += 1
    print('sweep', sweep, 'changed', changed, flush=True)
    if not changed:
        break
def path(p):
    out = [p]
    while nxt[p] != 'double' and len(out) < 40:
        p = nxt[p]
        out.append(p)
    return out
for p in [(1, 2), (2, 3), (2, 4), (3, 4), (4, 5), (3, 5), (1, 3), (2, 5), (1, 4), (4, 6), (3, 6)]:
    print(p, '%.5f' % best[p], path(p))
