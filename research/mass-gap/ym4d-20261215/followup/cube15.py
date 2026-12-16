"""Exact exponents and insertion positions for cube15."""
from fractions import Fraction as Q

for e in [Q(0),Q(1,100)]:
    l,r=Q(6,5)+e,1+e/2
    U=Q(3,5)
    D=U+e/2
    assert max(3*Q(4,5)-2,1-Q(2,5),r-2)==U
    assert max(-D,D-l,D-2,U-l)<=-U
    assert 3-2*l-U==-2*e
    assert 3-3*l<0 and 3+r-3*l>0
    assert 2*D-l==0
    for j in range(1,21):
        for i in range(1,j+1):
            loss=(j-i)*(r-l)+(0 if i==1 else r-l+(i-2)*(r-l))
            assert loss==(j-1)*(r-l)
        assert 3-2*l+j*(r-l)-U<=-2*e

for d in [Q(1,3),Q(1,2),Q(3,4)]:
    for n in [5,10,20]:
        assert sum(j*d**(j-1) for j in range(1,n))==(1-n*d**(n-1)+(n-1)*d**n)/(1-d)**2
print("all cubic powers, position charges and two failed estimates passed")
