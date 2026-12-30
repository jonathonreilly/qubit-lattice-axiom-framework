"""SA298 finite checks of signs and normalizations, no simulation."""
from fractions import Fraction as F
from itertools import product

for s in (4, 8, 9):
    vertices = list(product(range(s), repeat=3))
    def sign(sheet, x):
        return (-1)**sum(x) if sheet==1 else 1
    wrong = []
    for sheet,x,i in product(range(2),vertices,range(3)):
        y = list(x)
        y[i] = (y[i]+1) % s
        entering = sign(1-sheet,x)*sign(1-sheet,y)
        assert entering*sign(1-sheet,x)*sign(1-sheet,y) == 1
        wrong.append(entering*sign(sheet,x)*sign(sheet,y))
    assert len(wrong) == 6*s**3
    assert all(z == -1 for z in wrong) == (s%2 == 0)

# Let e^(-action unit) = 1/2 for exact identities.
xs = [(1,0,2), (0,3,1), (3,2,1), (2,4,0)]
t = F(1,2)
def B(a,b,flip=False):
    return sum(t**(h+a*(4-x if flip else x)+b*y) for h,x,y in xs)

q0,q1 = B(1,0),B(0,1)
p0 = [t**(h+x)/q0 for h,x,y in xs]
p1 = [t**(h+y)/q1 for h,x,y in xs]
w = [t**(y-x) for h,x,y in xs]
assert sum(a*b for a,b in zip(w,p0)) == q1/q0
second = sum(a*a*b for a,b in zip(w,p0))
assert second == t**(-4)*B(1,2,True)/q0
assert second != t**(-4)*B(1,2,False)/q0
assert B(1,1)/max(q0,q1) <= sum(min(a,b) for a,b in zip(p0,p1))
print("SA298: joined signs, odd control, moments and overlap OK")
