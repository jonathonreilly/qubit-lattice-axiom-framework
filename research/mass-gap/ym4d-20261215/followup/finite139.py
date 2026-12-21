"""FA139. Finite algebra checks. Run with python3 -B -W error finite139.py."""
from fractions import Fraction as F
from math import comb, prod
from itertools import combinations

if not __debug__:
    raise RuntimeError("assertions required")


def harmonics():
    # Condition on the walk length. Check every cut and every weight of U_j.
    for n in range(25):
        def p(j):
            return F(comb(n,(n+j)//2),2**n) if 0<=j<=n and (n+j)%2==0 else F()
        for d in range(n+1):
            coefficients = [p(j)-(p(j+2) if j+2<=d else 0) for j in range(d+1)]
            assert min(coefficients) >= 0
            for i in range(d+1):
                assert sum(coefficients[i::2]) == p(i)
            assert sum((1+j)*x for j,x in enumerate(coefficients)) <= 1
    # One fixed walk step, viewed as a character polynomial, is not nonnegative.
    assert F(1,2)*(-2) < 0
    # Aliasing control. Angular mesh q integrates unbalanced monomials of
    # degree at most q-1, but the qth power itself survives.
    for q in (11,21,31):
        assert all((j % q == 0) == (j == 0) for j in range(1-q,q))
        assert q % q == 0


def costs():
    B, e = F(49),F(1,10**8)
    # Half deletions select the geometric mean of the two symmetric costs.
    total = 0
    for i in range(10):
        for marked in combinations(range(9),i):
            a,b,c = (sum(t//3 == j for t in marked) for j in range(3))
            weight = F(7)**(a+b)*B**c
            assert weight**2 == B**(a+c)*B**(b+c)
            total += (2*e)**i*weight
    assert total == (1+2*e*7)**6*(1+2*e*B)**3
    assert total > 1+2*e*9
    # Independent deletions can still contribute after an error on one face.
    for k in (3,4,5):
        z = F(1,2)
        assert (z+8*e)**k-z**k <= 8*k*e*(1+8*e)**(k-1)
        assert (F(0)+2*e)**k > 0


def det(p):
    return prod(1-F(5,4)*x for x in p)


def check_values():
    for M in (4,8,16):
        for q in (F(0),F(1,3),F(5,6),F(999,1000),F(1)):
            for n in (1,3,128):
                # Replace a group of small eigenvalues including multiplicity.
                def heat(r):
                    a = 1+n*r**M
                    return a, [1/a]+[r**M/a]*n
                z,x = heat(q)
                w,y = heat(min(F(1),q+F(1,10000)))
                assert sum(x) == sum(y) == 1
                a = max(abs(u-v) for u,v in zip(x,y))
                assert abs(det(x)-det(y)) <= 2*F(5,4)**2*a
                assert a <= F(M,10000)+abs(w/z-1)
                assert (det(x)<0) == (z<F(5,4))
    # Uniform entrywise (supremum over eigenvalues) convergence does not
    # imply trace-norm convergence when an unbounded number of levels moves.
    for n in (2,8,128):
        x = [F(1,n)]*n+[0]*n
        y = [F(1,2*n)]*(2*n)
        assert sum(abs(u-v) for u,v in zip(x,y)) == 1
        assert abs(det(x)-det(y)) <= F(5,4)**2/n


harmonics()
costs()
check_values()
print("FA139 character, deletion and spectral controls passed")
