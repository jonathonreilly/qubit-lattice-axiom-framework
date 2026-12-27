"""Exact finite controls for PH215, not a Wilson spectral computation."""
from fractions import Fraction as F
from itertools import product
from math import prod

# First coordinate of Haar S^3. Exact through degree three by symmetry
# and E[x^2]=1/4. The two-point grid below is also exact through degree 3.
H = {-1:F(1,8), 0:F(3,4), 1:F(1,8)}
Q = {-F(1,2):F(1,2), F(1,2):F(1,2)}
def kernel(y,q):
    # Degree-two reproducer at q, where q^2-1/4 vanishes.
    return 1+4*y*q
assert min(kernel(y,q) for y in H for q in Q) < 0
for q,j in product(Q,range(3)):
    assert sum(H[y]*kernel(y,q)*y**j for y in H) == q**j

# x inside, y an external neighbor, z an untouched past test.
# The second factor can be marked, in which case y is erased and we fail.
def decoder(q):
    return sum(H[x]*x*(2+x*q) for x in H)/sum(H[x]*(2+x*q) for x in H)
actual = lifted = no_failure = F(0)
for x,y,z in product(H,H,(-1,1)):
    low = F(2+y*z)
    high = (1+F(y*z,2)+y*y)/4
    success = low/(low+high)
    weight = H[x]*H[y]*(2+x*y)*(low+high)/2
    actual += weight*x*z*success
    no_failure += weight*x*z
    lifted += weight*z*success*sum(Q[q]*kernel(y,q)*decoder(q) for q in Q)
assert actual == lifted != no_failure

# A reflection-plane orbit sign has norm one before shifting. After
# translation the two vertex gauges are disjoint and averaging is valid.
signs = (-1,1)
assert sum(t*t for t in signs) == 2
assert sum(t*s for t,s in product(signs,repeat=2)) == 0

# Two axes with two slots each, a signed analogue of (4).
def score(functions):
    total = 0
    for x in product((0,1),repeat=4):
        bonds = ((0,1),(2,3),(0,2),(1,3))
        weight = prod(3 if x[i]==x[j] else 1 for i,j in bonds)
        total += weight*prod(g[v] for g,v in zip(functions,x))
    return total
for word in product(((2,-1),(-2,3),(1,1)),repeat=4):
    assert score(word)**4 <= prod(score((g,)*4) for g in word)
print("mixed signed lift, omission control, shared gauge and arrays",actual,no_failure)
