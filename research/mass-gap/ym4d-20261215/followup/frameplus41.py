"""AF41+ checks use exact polynomial exponents and finite signed path data."""
from fractions import Fraction as Q

p = Q(8, 7)
L = Q(47, 50)
small = Q(23, 25)
assert Q(6, 5) * L < p and Q(103, 100) - p < Q(-112, 1000)
assert 2*(1-L) + max(Q(1, 2)-p, 2-2*p) < 0

# At p=8/7 the square-root term is critical at full radius.
# The quadratic term requires a second-moment gain for its L1 estimate.
def prices(r, p):
    return 2*r-7*p/4, 2*r+1-27*p/10, 2*r+1-5*p/2

critical, weak, strong = prices(1, p)
assert critical == 0 and weak < 0 < strong
assert max(prices(small, p)) < 0 < max(prices(L, p))
assert max(prices(1, p + Q(1, 100))[:2]) < 0
assert max(1-2*L, 2-5*p/2) < Q(-4, 5)
print("p=8/7, full radius, critical / L1 / L2 exponents", critical, weak, strong)
print("L2 loss at r=M^(47/50), r=M^(23/25)", prices(L, p)[2], prices(small, p)[2])
print("Hodge tail exponents", 1-2*L, 2-5*p/2)

# Unit Hamilton quaternions. The order-sensitive prefix error is exact.
def prod(a, b):
    s,x,y,z = a
    t,u,v,w = b
    return (s*t-x*u-y*v-z*w, s*u+x*t+y*w-z*v,
            s*v+y*t+z*u-x*w, s*w+z*t+x*v-y*u)

def add(a, b, sign=1):
    return tuple(x+sign*y for x,y in zip(a,b))

one = (Q(1), 0, 0, 0)
x = (Q(3, 5), Q(4, 5), 0, 0)
y = (Q(5, 13), 0, Q(12, 13), 0)
word = (x,y,x,x,y,y,x,y)
prefix = one
linear = error = reversed_error = (0,)*4
for link in word:
    jump = add(link, one, -1)
    offset = add(prefix, one, -1)
    error = add(error, prod(offset, jump))
    reversed_error = add(reversed_error, prod(jump, offset))
    linear = add(linear, jump)
    prefix = prod(prefix, link)
assert add(prefix, one, -1) == add(linear, error)
assert error != reversed_error and error != (0,)*4
print("ordered quaternion prefix identity exact, reversed products rejected")
