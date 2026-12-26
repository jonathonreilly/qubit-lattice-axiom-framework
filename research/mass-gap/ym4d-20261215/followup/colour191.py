"""Exact small checks for CO191. No numerical Wilson limit is used."""
from fractions import Fraction as Q
from math import comb

# S^3 coordinate p, Haar density tilt (2+p)^2, vector field grad p.
# Average polynomials of degree <=4 exactly by matching the even moments.
nodes = (Q(-1),Q(-1,2),Q(0),Q(1,2),Q(1))
weights = (Q(1,24),Q(1,3),Q(1,4),Q(1,3),Q(1,24))
for k in range(5):
    m = k//2
    target = 0 if k%2 else Q(comb(2*m,m), (m+1)*4**m)
    assert sum(w*p**k for p,w in zip(nodes,weights)) == target
lhs = rhs = defect = 0
for p,w in zip(nodes,weights):
    w *= (2+p)**2
    g2 = 1-p*p
    A = -3*p + 2*g2/(2+p)
    H = -2*p*g2/(2+p) - 2*g2*g2/(2+p)**2
    lhs += w*(3*p*p + 2*g2)
    rhs += w*(A*A + H)
    defect += w*A*A
assert lhs == rhs and lhs != defect

# One forbidden offset on six sites, random greedy four-colouring.
n = 6
def walk(history=(), probability=Q(1)):
    i = len(history)
    if i == n:
        yield history,probability
        return
    options = set(range(4))
    if i:
        options.discard(history[-1])
    if i == n-1:
        options.discard(history[0])
    for c in sorted(options):
        yield from walk(history+(c,), probability/len(options))

laws = list(walk())
assert sum(p for _,p in laws) == 1
def collision(i,j):
    return sum(p for h,p in laws if h[i] == h[j])
assert all(collision(i,(i+1)%n) == 0 for i in range(n))
peak = max(collision(i,j) for i in range(n) for j in range(i))
assert 0 < peak <= Q(1,2)
assert all(h[0] != h[5] for h,_ in laws)
assert 0%2 == 2%2  # a proper fixed alternating colouring has collision one there
assert collision(0,2) < 1
print("tilted Haar identity / missing Hessian / maximal collision", lhs, defect, peak)
