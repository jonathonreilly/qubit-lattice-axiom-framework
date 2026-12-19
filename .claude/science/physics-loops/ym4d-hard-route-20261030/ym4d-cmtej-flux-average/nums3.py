from math import factorial, comb
from fractions import Fraction as F
b=F(2,6001)
d3=36*F(180**8,factorial(8))*F(1,120)**9 + 108*F(360**17,factorial(17))*F(1,120)**18
d4=64*F(1,120)*F(29,60)**15 + 192*F(1,120)*F(29,60)**31
print(float(d3), d3<=b, float(d4), d4<=b, float(F(25,16)*F(29,60)**9))
# integer forms
lhs3=6001*(36*180**8*factorial(17)*120**9 + 108*360**17*factorial(8))
rhs3=2*factorial(8)*factorial(17)*120**18
print(lhs3<=rhs3)
# d4: 6001*(64*29^15*60^16*120^0 ... ) clear denominators: denom 120*60^31
lhs4=6001*(64*29**15*60**16 + 192*29**31)
rhs4=2*120*60**31
print(lhs4<=rhs4)
print(comb(180,8) <= 180**8//factorial(8))
