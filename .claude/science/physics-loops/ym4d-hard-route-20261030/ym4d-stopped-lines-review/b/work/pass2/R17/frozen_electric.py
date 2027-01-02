# Row 2058: value of the "full magnetic window" if the spatial links of the electric theory
# do not move along the time circle (box side b much smaller than the coupling B).
# Then Var_0(A_m) = 3 b^3 * b^2 * 1/4, so I_0'' = 2 * D[ (3/4) b^5 ] = (3/2) * sum c_b b^5.
from fractions import Fraction as F
import math
def window(sides, n, M):
    w = F(n**4, M**4)
    c = [F(1), F(-1), -w, w]
    return F(3,2) * sum(ci * s**5 for ci, s in zip(c, sides))
print("(4,2,6,3):", float(window((4,2,6,3),2,3)), " measured first run [-770.81,-708.21], confirmation [-770.07,-720.72]")
print("(6,3,8,4):", float(window((6,3,8,4),3,4)), " measured [-3904,-3594] and [-3978,-3480]")
# Row 2058: the constant-filter residual at beta = 1024, u = 16
d = 11*math.log(2)/(3*math.pi**2)
print("H(u=16) =", 3*d/16**3, " H(u=1024) =", 3*d/1024**3, " measured residual 0.00017847 +- 0.00004785")
# Rows 2055/2056: what the flux budget 1/16 implies for the mass times the slab half-length b
a = F(4,3)*F(1,16) + F(1,128)
a = float(a)
q = (1 - math.sqrt(1-4*a*a))/(2*a)
print("a <=", a, " rate q per b steps <=", q, " so m*b >=", -math.log(q))
q4 = (1 - math.sqrt(1-4/16))/(2/4)
print("budget 1/4: q =", q4, " m*b >=", -math.log(q4))
for bs in (0.3663, 0.36022, 0.39849):
    print("b*sqrt(sigma) =", bs, " needs m/sqrt(sigma) >=", -math.log(q)/bs)
