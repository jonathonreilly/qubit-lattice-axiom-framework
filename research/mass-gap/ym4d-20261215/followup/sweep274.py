"""PS274. Python 3, exact rational checks, no external packages."""
from fractions import Fraction as F

x, H = F(1,10), F(2,25)
# log(10/9) > 2/19 by the positive odd series
assert H+2*x*x == F(1,10) < F(2,19)
assert H+2*F(1,4)**2 > F(1,9)  # even the linear upper on the logarithm
for L in (8, 19, 71):
    h=[]
    for i in range(1,L+1):
        u=F(i,L)
        h.append((1-(1-u)**4)/u)
        assert h[-1]==sum((1-u)**j for j in range(4))
    assert all(F(1,4*L)<=a/sum(h)<=F(4,L) for a in h)

# A string with nonconsecutive successful indices and exact drops.
A=H+2*x*x
g=[A+25]
for r in (4, 2, 1, F(1,2), F(1,4)):
    g.append(g[-1]-r*r)
    # Evaluate the sum of disjoint increments on a nonuniform subsequence.
idx=[0,2,3,5]
assert sum(g[i-1]-g[i] for i in idx[1:]) <= g[0]-g[-1]
assert sum(g[0]-g[i] for i in idx[1:]) > g[0]-g[-1]

# Backwards equality in the quadratic recurrence verifies the coefficient.
g=[A+F(1,100)]
for k in range(5):
    g.append(g[-1]+((g[-1]-A)/(4*x))**2)
g.reverse()
for a,b in zip(g,g[1:]):
    assert (b-A)**2 == 16*x*x*(a-b)
    assert (b-A)**2 > 15*x*x*(a-b)
assert (len(g)-1)*(g[-1]-A)**2 <= 16*x*x*(g[0]-g[-1])

# Adverse square-root iteration with x=1.
for k in range(1,11):
    a,b=2**(2**k),2**(2**(k-1))
    assert b*b==a and 2*b<=a and b*b<=16*(a-b)
print("PS274 threshold, taper, charging and adverse iterate passed")
