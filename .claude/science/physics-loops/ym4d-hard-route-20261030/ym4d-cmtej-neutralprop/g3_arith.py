from fractions import Fraction as F
import math
a=F(2)**36*F(7,10)**64/1050; b=F(511*3,20)
print("Phi_512(64D) bound", float(a), "<= 511*3/20 =", float(b), a<=b)
print("20/17 < 3/2:", F(20,17)<F(3,2), " e^{3/20}-1 =", math.expm1(0.15))
print("5041*52 < 2^18:", 5041*52 < 2**18, " q=5041/2^18 =", 5041/2**18, " 1/52 =", 1/52)
print("2^-18 < 1/5041:", 5041 < 2**18)
print("gap constant 2*log(52) =", 2*math.log(52))
