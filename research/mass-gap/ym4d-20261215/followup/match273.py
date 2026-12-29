"""Exact two-channel static trace and spatial amplification control."""
from fractions import Fraction as F
from math import comb

a = F(2, 3)
last = 0
for n in range(1, 13):
    trace = diag = mass = var = cross = 0
    for k in range(n + 1):
        w = F(comb(n, k), 2**n)
        p, q = [(1 + s*a*a)**k * (1 - s*a*a)**(n-k) for s in (1, -1)]
        g = (p+q)/2
        y = F(2*k-n,n)
        mass += w*g
        var += w*g*y*y
        cross += w*(p-q)*y/2
        trace += w*(p-q)**2/(4*g)
        diag += w*(p*p+q*q)/(2*g)
    assert mass == 1 and diag - 1 == trace
    assert cross == a*a and var == a**4 + (1-a**4)/n
    assert 0 < cross**2/var <= trace < 1
    assert last < trace and (n != 1 or trace == a**4)
    last = trace
# Independent latent signs on the two sides give g*g in the diagonal.
assert mass - 1 == 0 < trace
print('12 exact joint trace, amplification and independent-side controls passed')
# One common finer channel. The conditional rows given a fair sign are
# pushed by a genuinely random kernel (columns overlap).
p = [F(4, 7), F(2, 7), F(1, 7)]
q = [F(1, 7), F(1, 7), F(5, 7)]
kernel = [[F(1, 7), F(6, 7)], [F(1, 2), F(1, 2)], [F(2, 3), F(1, 3)]]
def push(row):
    return [sum(v*t for v,t in zip(row, col)) for col in zip(*kernel)]
def static(p, q):
    return sum((u-v)**2/(2*(u+v)) for u,v in zip(p,q))
def diagonal(p, q):
    return sum((u*u+v*v)/(u+v) for u,v in zip(p,q))
assert sum(push(p)) == sum(push(q)) == 1
assert 0 < static(push(p),push(q)) < static(p,q)
assert diagonal(push(p),push(q)) - 1 == static(push(p),push(q))
# Using the untransported marginal of an external fair binary probe fails.
incorrect = sum(u*u + v*v for u,v in zip(push(p),push(q)))
assert incorrect != diagonal(push(p),push(q))
print('Common level, marginal and strict contraction controls passed')
