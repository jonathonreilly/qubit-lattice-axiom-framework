"""SB98. Exact algebra for a signed seam. No Wilson simulation."""
from fractions import Fraction as Q

def mul(a, b):
    return [[sum(x*y for x, y in zip(i, j)) for j in zip(*b)] for i in a]

def power(a, n):
    if n == 1:
        return a
    return mul(a, power(a, n-1))

def trace(a):
    return sum(row[i] for i, row in enumerate(a))

def outer(a, b):
    return [[x*y for y in b] for x in a]

def scale(a, c):
    return [[c*x for x in row] for row in a]

def add(a,b):
    return [[x+y for x,y in zip(u,v)] for u,v in zip(a,b)]

# One-link class functions. Use a positive finite central polynomial
# 1 + 2q1 chi1 + 3q2 chi2 and magnetic half weight 1 + chi1/5.
# chi1 chi_n = chi_{n+1}+chi_{n-1}. The row 3 is needed after multiplication.
d = 4
M = [[(Q(1) if i == j else Q(abs(i-j) == 1,5))
      for i in range(d)] for j in range(d)]
b = [row[0] for row in M]
qs = [Q(1), Q(1,8), Q(1,48)]
assert sum((n+1)**2 * q for n,q in enumerate(qs[1:],1)) < 1
parts = [scale(outer(v,v),q) for q,v in zip(qs,zip(*M))]
T = add(add(*parts[:2]),parts[2])

def check(j):
    A = power(T, j)
    F = mul(mul(M,A),M)
    den = F[0][0]
    nu = [r[0]/den for r in F]
    for n,(part,q) in enumerate(zip(parts,qs)):
        # Two insertions in a cyclic word after a rank-one subtraction
        total = trace(mul(A,part))
        projection = trace(mul(mul(mul(A,part),A),outer(b,b))) / den
        connected = total-projection
        assert connected == den*q*(F[n][n]/den-nu[n]**2)
        assert connected >= 0 and (connected == 0) == (n == 0)
        if n:
            assert connected != total
    return sum(q*(F[n][n]-den*nu[n]**2) for n,q in enumerate(qs))/trace(mul(A,T))

# A signed tangential multiplier needs an even power for Schatten equality.
D = [[Q(3),Q(1)],[Q(1),Q(2)]]
U = [[Q(1),0],[0,Q(-2)]]
H = mul(D,U)
# det H < 0. The roots are (-1 +- sqrt(41))/2.
assert trace(H) == -1 and trace(power(H,2)) == 21
assert trace(power(H,4)) == 241
assert abs(trace(power(H,3)))**2 < trace(power(H,2)) * trace(power(H,4))
print("signed tangential trace powers", [trace(power(H,j)) for j in (2,3,4)])
for j in (5,11,33):
    fraction = check(j)
    assert fraction > 0
    print("corridor length", j, "connected fraction %.6g" % float(fraction))

# Verify the moment extrapolation exponent 6 exactly on a likelihood pair.
p = [Q(1,65),Q(64,65)]
w = [Q(64),Q(1,64)]
root = [Q(2),Q(1,2)]
assert [x**6 for x in root] == w
moment = lambda n: sum(u*v**n for u,v in zip(p,root))
assert moment(6)==1 and moment(5)**6*moment(12)>=1
print("affinity",moment(5),"likelihood second moment",moment(12))
