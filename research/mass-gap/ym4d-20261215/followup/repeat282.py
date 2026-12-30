"""Finite rational controls for RC282. Run with Python 3.12."""
from fractions import Fraction as F
from itertools import product
from functools import reduce
from operator import xor

# Machin enclosure from alternating series, then a lower for gamma.
def arctan(q, n):
    return sum((-1)**i * F(1, (2*i+1) * q**(2*i+1)) for i in range(n))

lo = 16*arctan(5, 12) - 4*arctan(239, 5)
hi = 16*arctan(5, 13) - 4*arctan(239, 4)
cmin, cmax = 11/(3*hi**2), 11/(3*lo**2)
gamma = 10*((lo/10)**2/2 - (hi/10)**4/24)
assert 1-F("10.556")*cmin < -F("2.921")
assert 2-(12+3*gamma)*cmin < -3
assert 4-F("10.74")*cmax > 0
assert 1-F("10.38")*cmax > -F("2.921")  # earlier prism insufficient

def dot(i, j):
    return (i & j).bit_count() % 2

def rank(xs):
    basis = {}
    for x in xs:
        while x:
            col = x.bit_length()
            if col in basis:
                x ^= basis[col]
            else:
                basis[col] = x
                break
    return len(basis)

# One common check and one common character, three sign bits, four times.
# Matrix rows here are unencoded. Replicate each column on its own four faces.
N, L = 3, 4
G = range(1 << N)
y = F(2, 7)
raw = [F(0)] * len(G)
for w in product(G, repeat=L):
    if reduce(xor, w):
        continue
    r = rank(w)
    surviving = [u for u in G if all(not dot(i, u) for i in w)]
    assert F(len(surviving), len(G)) == F(1, 2**r)
    k = sum(bool(i) for i in w)
    assert k <= L*r
    wt = y**sum(i.bit_count() for i in w)
    for u in surviving:
        raw[u] += wt
even = ((1+y)**L + (1-y)**L)/2
for u in G:
    direct = sum(sum((-1)**dot(i,z)*y**i.bit_count()
                     for i in G if not dot(i,u))**L for z in G)/len(G)
    assert direct == raw[u] >= even**N / 2**(L-1)
assert raw[0] == even**N > 1
assert min(raw) > 1  # independent characters at every seam give exactly 1 here

# Exact noncommuting positive transfer. U exchanges the two coordinates.
def mul(x, y):
    return [[sum(a*b for a, b in zip(row,col)) for col in zip(*y)] for row in x]

def power(x, n):
    return reduce(mul, [x]*n)

def trace(x):
    return x[0][0]+x[1][1]

S = [[3, 1], [1, 2]]
R = power(S,2)
W = [[[1,j],[j,1]] for j in (-1,1)]
assert mul(W[0],R) != mul(R,W[0])
Y = [power(mul(mul(power(S,3),w),power(S,3)),2) for w in W]
ref = power(R,6)
z = trace(power(ref,2))
mixed = sum(trace(mul(t,ref)) for t in Y)
sq = sum(trace(power(t,2)) for t in Y)
assert mixed > 2*z and 0 <= sq-2*mixed+2*z < sq-2*z
assert all(t[0][0]*t[1][1] == t[0][1]**2 for t in Y)  # each read rank one
assert F(1, 1+F(999,1000)**12) < F(9,10)  # retained slow bit
assert F(1, 1+F(1,2)**12) > F(9,10)
print("RC282: exponents, 4096 histories, common parity, mixed trace and hidden bit pass")
