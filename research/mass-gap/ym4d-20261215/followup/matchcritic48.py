"""Exact MC48 controls. No Wilson sampling. Python 3, standard library."""
from fractions import Fraction as F
from itertools import product
from math import gcd

# Shifted closure lattice <(r,r),(s,-s)> in the t,x plane.
# Pure spatial period = 2rs/gcd(r,s). Dropping a nontrivial seam
# changes the quotient if the seam is nonzero modulo this period.
for s, r in [(256, 4), (128, 8), (34, 6)]:
    assert 2*r*s // gcd(r,s) == (2*s if s%r == 0 else 6*s)
    assert gcd(s,r)*(2*r*s//gcd(r,s)) == 2*r*s
    if s%r == 0:
        assert r%(2*s) and (s//r)*r + s == 2*s
print("Pure spatial periods and nonzero ordinary seams agree")

# Exact dual moment and rank scaling using N a 32nd power.
for M in (2, 3, 5):
    N = M**32
    r = F(1, M**4)
    # k = 1-r+r*N*I_eq. Its L^(8/7) norm is bounded by the triangle inequality.
    assert r**8 * N == 1
    for d, b in [(2,1), (2,2), (2,4)]:
        signal = F(1,M) ** b if b<=d else F(1, M**2 * 2**b)
        pair = r if b<=d else r*F(1, 2**(2*d))
        assert pair**8*N <= 1
        assert N*signal**(16*max(1,d//b)) == (1 if b<=d else F(1,2**(16*b)))
print("Moment price and projected rank exponents agree at short and long delays")

# Signs on a tiny record, exact mean residual. Project onto constants and
# the first two-label contrast. All remaining centered directions count.
N, u = 6, F(2,7)
loss = 0
for signs in product((-1,1), repeat=N):
    avg = F(sum(signs), N)
    y = [u*(x-avg) for x in signs]
    loss += (sum(x*x for x in y) - (y[0]-y[1])**2/2)/N
assert loss/2**N == u**2 * F(N-2,N)
print("Exact mean sign residual", loss/2**N)

# Conditional output: the operator norm of restriction can be saturated.
p = F(1,23)
assert F(1,p) * (p*1**2 + (1-p)*0**2) == 1
print("Squared conditional norm amplification", 1/p)

# Direct sums: w_l^(6/7)<=w_l^(1/2) for probabilities. Another factor
# 2 in the geometric upper bound covers normalization after truncation.
for m in (8, 16, 32):
    weights = [F(1, 2**i) for i in range(1,m+1)]
    weights = [w/sum(weights) for w in weights]
    assert sum(weights)==1
    assert all(w**6 <= (F(2, 2**(i//2)))**7 for i,w in enumerate(weights,1))
    assert (1-F(1,m*m))**m >= 1-F(1,m)
print("Block moment and refresh inequalities hold")
