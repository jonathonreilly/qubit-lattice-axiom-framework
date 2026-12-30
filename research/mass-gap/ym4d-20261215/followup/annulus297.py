"""TA297 finite algebra diagnostics. No evaluation of Wilson asymptotics."""
from fractions import Fraction as F
from math import factorial
from itertools import product
# Two-dimensional Abel summation with zero extension.
for w,h in product(range(1,8), repeat=2):
    z = {(i,j): (i+1)**2-3*j+i*j for i,j in product(range(w),range(h))}
    f = lambda i,j: z.get((i,j),0)
    field = {(i,j): 1+i**2+3*i*j-4*j for i,j in z}
    left = sum(z[t]*field[t] for t in z)
    right = sum((f(i,j)-f(i+1,j)-f(i,j+1)+f(i+1,j+1))
                *sum(v for (x,y),v in field.items() if x<=i and y<=j)
                for i,j in z)
    assert left == right
# Scalar projection with E[(X-Y)f]=C E[partial_X f]+A E[partial_Y f].
for C,A in ((F(2),F(1,3)),(F(5,2),F(-1,7))):
    y = [F(1),F(0),F(2),F(0),F(7)]
    def moment(i,j):
        if not i:
            return y[j]
        n = moment(i-1,j+1)
        if i>1:
            n += (i-1)*C*moment(i-2,j)
        if j:
            n += j*A*moment(i-1,j-1)
        return n
    assert moment(4,0)==y[4]+6*(C+A)*y[2]+3*(C+A)**2
    assert moment(2,0)!=y[2]+C
for n in range(1,13):
    a = F(1,n)
    for k in range(1,8):
        a *= F(k,n)
    assert a/factorial(7)==F(1,n**8)
assert F(1,8)/factorial(7)==F(1,factorial(8))
print("TA297 Abel, mixed-derivative and spectral identities passed")
