"""Exact small controls for TG236. Run python3 gram236.py."""
from fractions import Fraction as F
from itertools import product

I = range(3)
psi = [F(j,3) for j in (1,2,2)]
f,g = [8,-1,-1],[0,1,-1]
def kernel(t,i,j):
    return 1+F(f[i]*f[j],8*2**t)+F(9*g[i]*g[j],8*3**t)
def multiply(a,b):
    return [[sum(a[i][k]*b[k][j] for k in I) for j in I] for i in I]
T = [[F(5,7)*psi[i]*psi[j]*kernel(1,i,j) for j in I] for i in I]
for b in (1,3,8):
    A = T
    for _ in range(b-1):
        A = multiply(A,T)
    W = multiply(A,A)
    tr = sum(W[i][i] for i in I)
    def second_moment(weights):
        return [[sum(weights[y]*A[y][i]*A[y][j]/W[y][y] for y in I)
                 for j in I] for i in I]
    C = second_moment([W[i][i]/tr for i in I])
    assert C == [[z/tr for z in row] for row in W]
    assert C != second_moment([z*z for z in psi])
    Z = 1+F(1,4**b)+F(1,9**b)
    assert tr == F(5,7)**(2*b)*Z
    for direction,level in zip(([1]*3,f,g),(1,F(1,4**b),F(1,9**b))):
        v = [a*u for a,u in zip(psi,direction)]
        for i in I:
            assert sum(C[i][j]*v[j] for j in I) == v[i]*level/Z
    print("b", b, "Z", Z, "relative second", F(1,4**b))

# All arc entries on ordinary labels coincide, even before forming a Gram.
for B,x in product((2,8),(F(1,8),F(1,100))):
    z,d = x/2,x**3
    k = 1+(B-1-4*x)//z
    read = []
    for y in (x,4*x):
        p = d/(1-y)
        hidden = p+y*(1-p)
        bulk = 1-p+y*p
        tr = hidden+bulk+(k-1)*z
        assert F(B,2)<=tr<=B and hidden == d+y
        read.append((z+(bulk-z)/k,(bulk-z)/k))
        N = int(B/(40*x))
        assert (1-hidden/tr)**N >= F(3,4)
    assert read[0]==read[1] and 4*x>2*x

# Missing one uniform label leaves rank at most D-1. Test the violation.
D, x = 20, F(1,8)
alpha = x/(1+(D-1)*x)
h = F(1,64)
assert alpha > h*(alpha+alpha)
assert (1-F(2,D)) < (1-F(1,D))**2
# Worst allowed errors in the two directions of (5).
assert 1-4*h>=F(7,8) and 1+4*h<=F(5,4)*(1-4*h)
assert (F(7,8)/(1+h)-h)/(1+h)>=F(4,5)
assert (1+h)*(1+3*h)<=F(107,100)
assert F(5,4)*F(107,100)+h*(1+3*h)+2*h<=2*(1-h)
print("Thermal diagonal, missed labels and perturbation bounds passed.")
