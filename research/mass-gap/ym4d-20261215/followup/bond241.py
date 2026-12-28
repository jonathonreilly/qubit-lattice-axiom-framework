"""GB241. Rational thresholds, gauge and covariance checks. Python 3."""
from fractions import Fraction as F

def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)

basis=[tuple(int(a==b) for a in range(4)) for b in range(4)]
for a in basis[1:]:
    for j in basis[1:]:
        jaj=mul(mul(j,a),j)
        second=tuple(F(y-x,2) for x,y in zip(a,jaj))
        assert second==tuple(-x*int(a==j) for x in a)
# Removing tangency invalidates the two zero costs.
assert mul(mul(basis[1],basis[0]),basis[1])!=basis[0]
assert F(2,7)+2*F(2,5)==F(38,35)
assert F(19,35)-F(105,1000)>F(2,5)
assert 4*F(2,5)*F(1,12)>F(1,10)
for r in (F(1,3),F(9,10),F(999999,1000000)):
    C=r/(1-r*r)
    assert ((1+r*r)*r-2*r)/(1-r*r)**2==-C
for N in (2,5,19,50):
    w=[i*(N-i) for i in range(N+1)]
    assert sum(w)==N*(N*N-1)//6
    assert 5*sum(x*x for x in w)==(N*N+1)*sum(w)
    assert N*sum((x+y)**2 for x,y in zip(w,w[1:]))>=4*sum(w)**2
print("GB241 exact controls passed")
