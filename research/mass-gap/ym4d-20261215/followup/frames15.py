"""Common partition and weighted rectangle checks for frames15."""
from fractions import Fraction as Q
from itertools import product

for a in [1,2,4,8,16,32]:
    for off in range(-2*a,2*a+1):
        for sign in [1,-1]:
            cells={((sign*i+off)//a) for i in range(a)}
            assert len(cells)**4<=16
    for j in range(8):
        m=a*2**j
        assert (m//a)**4 * Q(a**4,m**2)==m*m
for n,k in [(3,7),(8,5),(1,1)]:
    f=lambda i,j: 0 if i>=n or j>=k else 2*i*j+3*j-i+4
    c=lambda i,j: f(i,j)-f(i+1,j)-f(i,j+1)+f(i+1,j+1)
    for x,y in product(range(n),range(k)):
        assert sum(c(i,j) for i in range(x,n) for j in range(y,k))==f(x,y)

# With lambda=m^(5/2), the crude basepoint comparison grows.
for b in range(1,9):
    m=4**b
    l=2**(5*b)
    assert m*m<l<m**3 and m**3<l*l
print("shifted intersections, level cost, Abel inversion and lost power passed")
