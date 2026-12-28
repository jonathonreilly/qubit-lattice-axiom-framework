"""RC250 finite diagnostics. No claims about a physical limit."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, log1p, sqrt

# AM-GM saddle: for a^2 z^4 = 1, the scaled defect factors exactly.
for a in (F(1,13),F(2,3),F(1),F(5,3),F(11)):
    assert a*a + 2/a - 3 == (a-1)**2*(a+2)/a
a0 = 2**(-1/3)
alpha = (a0*a0 + 1/a0)/2
assert abs(alpha-3/2**(5/3)) < 1.e-12 and alpha < 1
# Uniform shell using worst-case norm errors for all three normals.
for beta, root in product([2, 7, 80], [64, 96, 160]):
    L = sqrt(beta)*root**2
    a_lo, a_hi = a0-1/L-2/root**2, a0+1/L+2/root**2
    z = 1/sqrt(a0) + 20/root
    lo = sqrt(a_lo)*(z-1/L)-2*a_hi/root
    hi = sqrt(a_hi)*(z+1/L)+2*a_hi/root
    assert 1 < lo < hi < 2
    assert sqrt(a_lo)*(1/sqrt(a0)-1/L)-2*a_hi/root < 1
# Noncommuting positive kernels, subprobability record, exact cyclic checks.
def matmul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def tracepower(a,n):
    c = a
    for _ in range(n-1):
        c = matmul(c,a)
    return sum(c[i][i] for i in range(len(c)))
P = [[F(x,10) for x in row] for row in ((7,2,1),(2,5,3),(1,3,6))]
A = [[F(x,8) for x in row] for row in ((5,2,1),(2,4,2),(1,2,5))]
w = [F(2,3), F(3,4), F(4,5)]
B = matmul(A,A)
Bg = matmul(A,[[z*x for x in row] for z,row in zip(w,A)])
assert matmul(P,B) != matmul(B,P)
ratio = [a/b for u,v in zip(Bg,B) for a,b in zip(u,v)]
for n in range(2,9):
    r = tracepower(matmul(P,Bg),n)/tracepower(matmul(P,B),n)
    assert min(ratio)**n < r < max(ratio)**n
    assert r < min(ratio)  # charging the loss only once fails
# Free binary modes and one invisible extra mode.
for period in [1,2,5,12]:
    modes = [sqrt(i*i+j*j+k*k) for i,j,k in product(range(-3,4),repeat=3)
             if (i,j,k)!=(0,0,0)]
    heat = lambda m: sum(log1p(exp(-period*(m+x/3))) for x in modes)
    assert heat(0) > heat(1) > 0
    assert heat(1) <= len(modes)*exp(-period)
    assert 0 < log1p(exp(-period/100)) < log(2)
print("RC250 saddle, uniform shell, noncommuting cycle and binary controls passed")
