"""Predeclared scalar guide. No proof depends on floating point."""
from math import exp, log, log1p

def log_y(t, a, b):
    if not a:
        return -t
    x, y = sorted((log(a) - b*t, -t))
    return y + log1p(exp(x-y))

for a,b in ((1.,0.), (1e-8,0.), (1e-8,1e-6), (0.,0.)):
    def excess(t):
        return log_y(t,a,b)-log_y(2*t,a,b)
    grid = (2**(k/32) for k in range(-16*32,6*32+1))
    t = max(grid, key=excess)
    e = excess(t)
    gains = [excess(2**j*t)-e for j in range(1,33)]
    first = next((j for j,g in enumerate(gains,1) if g > 0),None)
    print(f"{a=} {b=} {t=:.12g} {e=:.12g} {first=} best_gain={max(gains):.12g}")
    print("gains through 32",*(f"{g:.12g}" for g in gains))
