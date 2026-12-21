"""RC141. Exact checks of constants, local projection and order of limits."""
from fractions import Fraction as Q
from itertools import product
from math import factorial

if not __debug__:
    raise RuntimeError("enable assertions")


def lower(x):
    return sum(x**j/factorial(j) for j in range(30))


def upper(x):
    assert 0 < x < 12
    return lower(x) + x**30/factorial(30)/(1-x/31)


r = Q(1,316)
d = 7*r/(1-8*r)
K = Q('3.767')*(1+Q(1,1024))
assert d == Q(1,44)
assert 8*r > d   # too large to use with CR141 second row
assert upper(K) < 44
assert 12/(1-8*r) < 13 and 6/(1-20*r) < 13
assert 1+1/r < lower(Q(7))
assert 1+1/d < lower(Q(4))
assert 21*(1+r)/(1-8*r) < lower(7-K)
assert 21*(1+r)/(1-8*r) > upper(6-K)
assert 1+d < lower(4-K)

# A single cube face has four distinct edges. Check the Haar degree-two
# identities with the signed coordinate axes of R^4, whose covariance equals
# that on the unit sphere. Multiplication table uses 1, i, j, k.
axes = list(product(range(4), (-1,1)))


def mul(a,b):
    i,s = a
    j,t = b
    if i == 0 or j == 0:
        return i+j, s*t
    if i == j:
        return 0, -s*t
    return 6-i-j, s*t*(1 if (j-i)%3 == 1 else -1)


def inverse(a):
    i,s = a
    return i, s if i == 0 else -s


def face(x):
    i,s = mul(mul(x[0],x[1]),mul(inverse(x[2]),inverse(x[3])))
    return s if i == 0 else 0


squares = list(product(axes, repeat=4))
assert sum(map(face, squares)) == 0
assert sum(face(x)**2 for x in squares)*4 == len(squares)
# The coordinate multiplier of the linear Gram term with ordinary Haar.
for coord in range(4):
    for i,s in axes:
        assert sum(Q(s*t*int(i == j)*t*int(j == coord),8) for j,t in axes) == Q(s*int(i==coord),4)
# Test the projection normalization with an inhomogeneous weight.
for a in [Q(-1),Q(0),Q(2,3)]:
    j2 = sum((face(x)-a)**2 for x in squares)/len(squares)
    w = [Q(2+face(x)) for x in squares]
    mean = sum(w)/len(w)
    f = sum(t*(face(x)-a)**2 for x,t in zip(squares,w))/len(w)
    assert j2 == Q(1,4)+a*a
    assert f*f/j2 >= (mean/2)**2*j2 >= (mean/2)**2/4

# Independent spectra including a closing ordinary charge and a fixed edge.
for M in (16,32,64,128):
    t = 2*M.bit_length()
    for rho in (Q(1,2),1-Q(1,M**2)):
        spectrum = [(rho,1),(Q(1,4),M**3)]
        short = sum(n*x**t for x,n in spectrum)
        long = sum(n*x**M for x,n in spectrum)
        if M >= 64:
            assert sum(n*x**(t//2) for x,n in spectrum) > 15
        assert short <= 15
        assert rho**M <= long <= 15*rho**(M-t)
# Without the early trace bound, the same fixed edge need not set the rate.
for M in (16,32,64):
    rho = Q(1,2)
    assert (2**M)*rho**M == 1 > 15*rho**(M-M.bit_length())

# The onset moves beyond every fixed physical period.
for m in (16,32,64,128):
    delayed = lambda A: int(A >= m)
    assert delayed(4) == 0 and delayed(m) == 1
    for a,b in product(range(1,2*m+1), repeat=2):
        if b >= a:
            assert delayed(b) >= delayed(a)
print("RC141: endpoint, growth costs, local projection, heat tails and delayed onset passed")
