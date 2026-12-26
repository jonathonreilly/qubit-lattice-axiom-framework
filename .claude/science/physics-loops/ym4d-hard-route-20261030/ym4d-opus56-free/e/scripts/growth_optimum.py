# Best thresholds that the scalar step (1957) can give, sizes treated as real numbers (large boxes).
# State: time a = 1, spatial side rho, y = S(a;(rho a)^3).  Move: rho -> h (three sides, one after the other, at fixed time),
# then time 1 -> t with y -> y^t, new aspect h/t.  Y(rho) = largest y from which the moves drive y to 0.
import math
from growth_route import step

N = 61
grid = [1.05 + i * (4.0 - 1.05) / (N - 1) for i in range(N)]

def interp(Y, r):
    if r <= grid[0]:
        return 0.0
    if r >= grid[-1]:
        return Y[-1]
    i = int((r - grid[0]) / (grid[1] - grid[0]))
    i = min(i, N - 2)
    f = (r - grid[i]) / (grid[1] - grid[0])
    return (1 - f) * Y[i] + f * Y[i + 1]

def after(y, rho, h):
    for _ in range(3):
        y = step(y, 1.0, rho, h)
        if y is None:
            return None
    return y

# start: a safe small value, checked to be contracting:  at aspect rho one move h = 2 rho, t = 2 must not increase y
Y = [0.0] * N
for i, r in enumerate(grid):
    y = 0.2
    while y > 1e-9:
        z = after(y, r, 2 * r)
        if z is not None and z * z <= 0.5 * y:
            break
        y *= 0.97
    Y[i] = y if y > 1e-9 else 0.0

hs = [1.0 + 0.05 * k for k in range(1, 25)]
ts = [1.0 + 0.05 * k for k in range(0, 25)]
for it in range(12):
    new = Y[:]
    for i, r in enumerate(grid):
        best = new[i]
        for eta in hs:
            for t in ts:
                target = interp(Y, r * eta / t)
                if target <= 0:
                    continue
                goal = target ** (1.0 / t)      # need after(y) <= goal
                # quick upper test
                z = after(best * 1.002 + 1e-12, r, r * eta)
                if z is None or z > goal:
                    continue
                lo, hi = best, 1.0
                for _ in range(30):
                    m = (lo + hi) / 2
                    z = after(m, r, r * eta)
                    if z is not None and z <= goal:
                        lo = m
                    else:
                        hi = m
                best = lo
        new[i] = best
    d = max(abs(a - b) for a, b in zip(Y, new))
    Y = new
    print(it, 'change %.2e' % d, ' '.join('%.2f:%.4f' % (r, interp(Y, r)) for r in (1.25, 4 / 3, 1.5, 5 / 3, 1.75, 2.0, 2.5, 3.0, 4.0)), flush=True)
    if d < 1e-5:
        break
