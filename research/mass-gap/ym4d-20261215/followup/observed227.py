"""Finite adversarial checks for OC227, Python 3 and SymPy."""
from sympy import Matrix, Rational as Q, sqrt, eye, simplify, symbols, log, diff

# Construct the full lazy five-state chain from the conductances.
pi = [Q(1,4)**min(j,4-j) for j in range(5)]
P = eye(5)
for j in range(4):
    c = min(pi[j],pi[j+1])/4
    for u,v in [(j,j+1),(j+1,j)]:
        P[u,v] += c/pi[u]
        P[u,u] -= c/pi[u]
odd = Matrix([[1,0],[0,1],[0,0],[0,-1],[-1,0]])
H = (P*odd)[:2,:]
assert odd*H == P*odd
g = (3-2*sqrt(2))/16
assert (H-(1-g)*eye(2)).det().simplify() == 0
assert 2**8*g/4 > Q(1,2)
# Binary products cover the fine grid. A coarse grid leaves holes.
def grid(indices):
    k = {0}
    for j in indices:
        k |= {n+2**j for n in k}
    return k
assert grid(range(8)) == set(range(256))
assert 127 not in grid(range(1,8))
print("odd restriction, second ratio, hidden grid and missing bit")

# Conditional averaging under independent hidden signs leaves the observed trace.
p = Q(1,5)
A = Matrix([[1-p,p],[p,1-p]])
from sympy import kronecker_product
K = kronecker_product(P,A)
for t in (1,2,7):
    D = K**t
    for i in range(5):
        assert sum(D[2*i,2*i+j] for j in range(2)) == (P**t)[i,i]
    assert D.trace() != (P**t).trace()
print("unchanged histogram returns with changed total heat")

x = symbols("x",positive=True)
u = 1-log(x)
assert simplify(diff(-log(u),x)-1/(x*u)) == 0
assert simplify(diff(1/u,x)-1/(x*u**2)) == 0
print("different reciprocal integrability after a log multiplier")
