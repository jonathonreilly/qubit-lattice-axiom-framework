"""TC140. Rational finite controls. No eigenvalue fitting."""
from fractions import Fraction as Q
from math import factorial
assert __debug__


def mm(a, b):
    return [[sum(x*y for x, y in zip(row,col)) for col in zip(*b)] for row in a]


def power(a, k):
    if k == 1:
        return a
    b = power(a, k//2)
    c = mm(b, b)
    return mm(c, a) if k%2 else c


def trace(a):
    return sum(row[i] for i,row in enumerate(a))


P = [[Q(6,10),Q(3,10),Q(1,10)], [Q(1,10),Q(3,10),Q(6,10)], [Q(5,10),Q(2,10),Q(3,10)]]
A = [[x * Q(95+i,100) for x in row] for i,row in enumerate(P)]
N = range(3)
Z = trace(power(P,3))
S = trace(power(P,6))/Z**2
u = {(i,j,k): A[i][j]*A[j][k]*A[k][i]/Z for i in N for j in N for k in N}
assert sum(u.values()) == trace(power(A,3))/Z
for h in N:
    H = [[u[i,j,h]/u[i,h,h] for j in N] for i in N]
    y = [1/A[i][h] for i in N]
    for i in N:
        for j in N:
            assert H[i][j]*y[j]/y[i] == A[i][j]/A[h][h]
    S0 = u[h,h,h]**2*trace(power(H,6))
    assert Q(95,100)**6*S <= S0 <= S
    assert S0 == trace(power(A,6))/Z**2
    # Relative frequencies conditional on a final h retain H but lose the scale.
    scale = sum(u[i,j,h] for i in N for j in N)
    assert scale < 1 and S0/scale**2 > S
assert (1-Q(6,10000))/(1+Q(1,1250)) > Q(625,626)
x = Q(44,7)
assert sum(x**i/factorial(i) for i in range(20))+x**20/factorial(20)/(1-x/21)<625
for m in [10,100,1000]:
    a = Q(1,2**m)
    r = Q(1)-Q(1,m**2)
    P = [[1-a*(1-r),a*(1-r)],[(1-a)*(1-r),1-(1-a)*(1-r)]]
    B = power(P,3*m)
    assert trace(B) == 1+r**(3*m)
    assert 1/trace(B)<Q(625,626)
print("TC140: directed anchor, scale, six-step trace, massive and rare-level controls passed")
