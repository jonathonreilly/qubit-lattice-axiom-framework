"""Exact rational certificates for R2332.lean. Every inequality is a/b <= c/d cleared to a*d <= c*b over Nat."""
from fractions import Fraction as F
from math import factorial
def Pn(x, n):   # partial sum of exp: a LOWER bound for e^x, x>=0
    return sum(x**j/factorial(j) for j in range(n+1))
def expUpper(x, n):  # e^x <= P_n(x) + x^(n+1)/(n+1)! * 1/(1 - x/(n+2)),  0<=x<n+2  (row 2329 L2)
    assert x < n+2
    return Pn(x, n) + x**(n+1)/factorial(n+1) / (1 - x/(n+2))
out = {}
# 1. H1 constant on G_ret: 4/515 + 2/(515*514) <= 1/128 - 1/(2*128^2) <= log(129/128)
lhs = F(4,515)+F(2,515*514); rhs = F(1,128)-F(1,2*128**2)
assert lhs == F(2058,264710) and rhs == F(255,32768) and lhs <= rhs
out['h1Const'] = (2058*32768, 255*264710)
# 2. delta_2 <= 1/126
assert F(129,128)*F(8192,8191) <= F(127,126)
out['delta2Le'] = (129*8192*126, 127*128*8191)
# 3. H2 reduction: (1/1024-1/16384)^2 >= 7/(515*16384)
assert (F(1,1024)-F(1,16384))**2 >= F(7,515*16384)
out['h2Reduce'] = (7*268435456, 225*8437760)
# 4a. e^{44/5} <= 57.76*128 = 7393.28  (zero-mode violating pair for m r <= 17.6)
U88 = expUpper(F(44,5), 40); assert U88 <= F(739328,100)
out['exp88'] = (U88.numerator*100, 739328*U88.denominator)
# 4b. Gaussian tail at 3.8 exceeds 1/16384: 16384*3.8 > 15.44 * sqrt(2pi) * e^{7.22}, sqrt(2pi)<=2.5072 from pi<22/7
assert F(25072,10000)**2 >= 2*F(22,7)
out['sqrt2pi'] = (2*22*10000**2, 25072**2*7)
U722 = expUpper(F(722,100), 40)
lhs = F(1544,100)*F(25072,10000)*U722; rhs = 16384*F(38,10)
assert lhs < rhs
out['millsTail'] = (lhs.numerator*rhs.denominator, rhs.numerator*lhs.denominator)
# 5. Gaussian sufficiency at m r >= 46 (ellipsoid R^2 = 255/131072)
U144 = expUpper(F(144,100), 30); assert U144 <= F(4236,1000)      # e^{1.44} < 4.236 <= 2+sqrt5
out['exp144'] = (U144.numerator*1000, 4236*U144.denominator)
assert F(2236,1000)**2 <= 5; out['sqrt5'] = (2236**2, 5*1000**2)
assert 3*F(5773,10000)**2 <= 1; out['invSqrt3'] = (3*5773**2, 10000**2)
assert F(288,1000)*F(5773,10000) >= F(166,1000); out['slope'] = (166*10**4, 288*5773)
L166 = Pn(F(166,1000), 3)                      # e^{0.166} >= L166, rho <= 1/L166
ratio = (L166+1)/(L166-1); assert ratio**3 <= 1762
out['latticeSum'] = ((ratio**3).numerator, 1762*(ratio**3).denominator)
L2 = Pn(F(6932,10000), 30); assert L2 >= 2; out['log2'] = (2*L2.denominator, L2.numerator)  # log 2 <= 0.6932
E = Pn(F(324,1000)*46, 60)                      # e^{14.904} >= E
lg2 = F(6932,10000)
lhs = (1+F(1,10**6))*(1762*2*lg2 + 4*15*lg2)/E
rhs = F(255,131072)*(1-1/E)**2
assert lhs <= rhs
out['suffFinal'] = (lhs.numerator*rhs.denominator, rhs.numerator*lhs.denominator)
# 6. KP failure at beta=5/2: D = 2 I_2(5/2) - I_1(5/2) > 0
x = F(5,4)
t0 = x*F(1,2)/2
neg = sum(x**(2*m+1)*(F(2*m-1,2))/(factorial(m)*factorial(m+1)*(m+2)) for m in range(1,13))
tail = 2*x**27/(factorial(13)**2)
D = t0 - neg - tail; assert D > 0
out['besselKP'] = ((neg+tail).numerator*t0.denominator, t0.numerator*(neg+tail).denominator)
# e > 8/3 so 6e > 16: P_4(1) = 65/24 > 8/3
assert Pn(F(1),4) > F(8,3); out['eLower'] = (8*24, 3*65)
for k,(a,b) in out.items():
    assert a <= b, k
    print(k, len(str(a)), len(str(b)))
import json; json.dump({k:[str(a),str(b)] for k,(a,b) in out.items()}, open('lean_inputs.json','w'))
print("numeric: D=",float(D)," e^8.8<=",float(U88)," e^7.22<=",float(U722)," E=",float(E)," lhs,rhs",float(lhs),float(rhs))
