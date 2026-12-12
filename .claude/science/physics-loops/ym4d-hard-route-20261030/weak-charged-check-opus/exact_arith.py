"""Exact rational checks of the arithmetic in rows 1880 and 1883."""
from fractions import Fraction as F
import math

def ok(name, cond):
    print(("OK   " if cond else "FAIL ") + name)

# rigorous bounds for log 3 and pi
# log3 = 2 atanh(1/2) = sum_{j>=0} 4^-j/(2j+1) ... (row 1883 form)
s = sum(F(1, 4**j*(2*j+1)) for j in range(8))
log3_lo, log3_hi = s, s + F(4, 51*4**8)  # tail bound stated in row 1883
# independent tail bound: sum_{j>=8} 4^-j/(2j+1) <= (1/17) 4^-8 /(1-1/4)
tail = F(1, 17*4**8) * F(4, 3)
ok("row-1883 log3 tail bound 4/(51*4^8) >= true tail bound", F(4, 51*4**8) >= tail)
def atan_lo_hi(v, n):
    t = sum(F((-1)**j, (2*j+1)*v**(2*j+1)) for j in range(n))
    nxt = F((-1)**n, (2*n+1)*v**(2*n+1))
    return (t, t+nxt) if nxt > 0 else (t+nxt, t)
a = atan_lo_hi(5, 5); b = atan_lo_hi(239, 5)
pi_lo, pi_hi = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
print("pi in", float(pi_lo), float(pi_hi), " log3 in", float(log3_lo), float(log3_hi))
c_lo = 11*log3_lo/(3*pi_hi**2); c_hi = 11*log3_hi/(3*pi_lo**2)
print("c in", float(c_lo), float(c_hi))
ok("0.4081 < c < 0.4082", c_lo > F(4081, 10000) and c_hi < F(4082, 10000))
L = F(8319783554671, 11059200000000); H = F(1057253786213, 1327104000000)
ok("L > c + 1/16 (bare upper failure)", L > c_hi + F(1, 16))
print("   margin L-(c+1/16) >", float(L - c_hi - F(1, 16)))
wl, wh = c_lo + F(100, 243) - F(1, 16), c_hi + F(100, 243) + F(1, 16)
print("design window in [", float(c_lo + F(100,243) - F(1,16)), ",", float(c_hi + F(100,243)+F(1,16)), "]")
ok("L < lower edge of design window (part of enclosure outside)", L < c_lo + F(100, 243) - F(1, 16))
ok("H > lower edge of design window (overlap)", H > c_hi + F(100, 243) - F(1, 16))
ok("H < upper edge of design window", H < c_lo + F(100, 243) + F(1, 16))
# row 1883 conditional claims
ok("1/2-1/625+239/1296 > 5/12+1/4", F(1,2)-F(1,625)+F(239,1296) > F(5,12)+F(1,4))
ok("3/10-1/625+239/1296 > 5/12+1/16", F(3,10)-F(1,625)+F(239,1296) > F(5,12)+F(1,16))
ok("c < 5/12 via log3<11/10, pi>25/8", F(11,1)*F(11,10)/(3*F(25,8)**2) < F(5,12))
ok("pi > 16(1/5-1/375)-4/239 > 25/8", 16*(F(1,5)-F(1,375))-F(4,239) > F(25,8))

# quadrature bound of row 1883
MX = 7800000
br = (17*1650+3840)**2 + 2*1650*4480
print("bracket", br)
ok("bracket < 1040000000", br < 1040000000)
lhs = 248*(1040000000*MX**2 + 99000*MX) + F(4, 9)
ok("8*[...]/(2^96-1) < 1/625", 8*lhs/(2**96-1) < F(1, 625))
ok("5000[...+1] < 79e27 < 2^96-1", 5000*(248*(1040000000*MX**2+99000*MX)+1) < 79*10**27 < 2**96-1)
print("   ratio (8*[...]/(2^96-1))/(1/625) =", float(8*lhs/(2**96-1)*625))
ok("124*66000 = 248*33000 so 66000+33000=99000", 124*66000 == 248*33000)
ok("MX < 2^25 and 66000 < 2^17", MX < 2**25 and 66000 < 2**17)
ok("neutral: 8(124*2^42+4/27)/(2^96-1) < 2^-44", 8*(124*F(2**42)+F(4,27))/(2**96-1) < F(1, 2**44))
# contour constants
to = math.log(17/4); ts = math.acosh(19/8)
print("t_o", to, "t_*", ts, "log4+1/17", math.log(4)+1/17)
ok("t_o < t_*", to < ts)
ok("log(17/16) > 1/17", math.log(17/16) > 1/17)
up = F(17,4)+F(4,17); lo = F(17,4)-F(4,17)
ok("|g-2| <= 305/68 < 9/2", up == F(305,68) and up < F(9,2))
print("   true min |g| on contour >= 273/68 - 2 =", float(lo-2), "; note writes 305/68-2 =", float(up-2))
ok("|g| > 2 using the correct lower bound 273/68-2", lo - 2 > 2)
rho = F(323,68)/(F(323,68)-F(305,68))
ok("ratio bound 323/18 < 18", rho == F(323,18) and rho < 18)
print("   |g-2|*ratio/2 =", float(F(305,68)*rho/2), "(note uses 41)")
ok("41 >= |g-2|*ratio/2", 41 >= F(305,68)*rho/2)
ff = F(9,2)+41*11; fb = 23+41*math.sqrt(11*113); bb = 113+41*113
print("   blocks", float(ff), fb, bb)
ok("FF<=456, FB<=1500, BB<=4800", ff <= 456 and fb <= 1500 and bb <= 4800)
ok("sqrt(4.5*113) < 23", math.sqrt(4.5*113) < 23)
s13 = F(21,13)
ok("unscaled FF 456*(21/13)^2<=1200, FB 1500*21/13<=2450", 456*s13**2 <= 1200 and 1500*s13 <= 2450)
# 3x3 at g=1
import site, sys; sys.path.append(site.getusersitepackages())  # user site holds SymPy
import sympy as sp
r2 = sp.sqrt(2)
Mm = sp.Matrix([[2,-r2,0],[-r2,sp.Rational(3,2),-sp.Rational(1,2)],[0,-sp.Rational(1,2),sp.Rational(5,6)]])
ok("3x3 det = 1/3", sp.simplify(Mm.det()) == sp.Rational(1,3))
ok("3x3 inverse trace = 11", sp.simplify(Mm.inv().trace()) == 11)
ok("3x3 eigenvalues positive", all(sp.N(e) > 0 for e in Mm.eigenvals()))
g = sp.symbols('g')
ok("constant-mode det (9+g/2)(3-g/2)-g(4-g)/4 = 27-4g", sp.expand((9+g/2)*(3-g/2)-g*(4-g)/4-(27-4*g)) == 0)
ok("27-4g=0 at g=2+2cosh(t_*) i.e. cosh t_*=19/8", sp.Rational(27,4) == 2+2*sp.Rational(19,8))
# tree constants
ok("sqrt(108) < 10.4", 108 < F(104,10)**2)
ok("||V|| ||sigma|| = sqrt(27*8/9)=sqrt(24) < 4.9", 24 < F(49,10)**2)
ok("sqrt(12+(21/4)^2) < 13/2", 12+F(21,4)**2 < F(13,2)**2)
w1 = 1+4*10.4+4.9*4; w2 = 1+6.5*10.4+4.9*6.5
print("   W bounds", w1, w2)
ok("W < 63 and < 101", w1 < 63 and w2 < 101)
ok("1+12/(13/17)^2 < 25", 1+12/F(13,17)**2 < 25)
blocks = [63*101*1200, 63*5*2450+27, 101*5*2450+27, 25*4800]
nx = math.sqrt(sum(b*b for b in blocks))
print("   ||X|| Frobenius of block norms", nx)
ok("< 7.8e6", nx < 7.8e6)

# row 1880 strip bound (1)
ok("e^256 > 2^341 via e > 2^(4/3)", math.e**3 > 2**4)
ok("8*2^320/(e^256-1) < 1/64 (float log check)", math.log2(8)+320-256*math.log2(math.e) < -6)
ok("8*248*(2^76)^4 < 2^320", 8*248*2**(76*4) < 2**320)
ok("8*248*(2^45)^4 < 2^192", 8*248*2**(45*4) < 2**192)
ok("729/32 < 32", F(729,32) < 32)
ok("0.5*11+3*14 < 48 and 48/128 = 3/8", 0.5*11+3*14 < 48)
ok("(3/4) - (3/8)^2 >= 1/2", F(3,4)-F(9,64) >= F(1,2))
ok("2^12 > 11*9*32 and 2^14 > 32*9*32", 2**12 > 11*9*32 and 2**14 > 32*9*32)
ok("91 + 6*5*4 < 212", 91+6*5*4 < 212)
ok("sqrt(4*80) < 18", 4*80 < 18**2)
