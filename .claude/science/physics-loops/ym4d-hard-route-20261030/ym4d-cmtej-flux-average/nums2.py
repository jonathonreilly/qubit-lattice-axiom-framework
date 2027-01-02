from math import comb, factorial
from fractions import Fraction as F
budget=F(2,6001)
def tot(k, D):
    p=F(2,k); M1=D*D; M2=2*M1
    N1=F((20*M1)**(M1-1),factorial(M1-1)); N2=F((20*M2)**(M2-1),factorial(M2-1))
    return 4*D*D*N1*p**M1 + 12*D*D*N2*p**M2
for k in [150,160,170,180,190,200,210,220,230,240]:
    print(k,[ (D,float(tot(k,D)), tot(k,D)<=budget) for D in (3,4,5)])
