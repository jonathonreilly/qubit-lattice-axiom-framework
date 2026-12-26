"""Arithmetic of the constants quoted in check.md section 11, 40 digits (Decimal). A guide for the text, not a proof step."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
getcontext().prec = 40
ln = lambda x: D(x).ln()
f = lambda x: -14*D(x) + 4*ln(1 + D("3.5")*D(x)) + 2*ln(14*D(x)) + 16*ln(2)
print("f(2)      =", f(2).quantize(D("1e-6")))
print("f'(2)     =", F(-14) + F(14, 8) + F(1))
print("growth    =", (4*ln(14) + 32*ln(2) - 28).quantize(D("1e-6")))
low14 = 14 - 4*ln(D("4.5"))
print("-log u(14) >=", low14.quantize(D("1e-6")), " so 1/u(14) >=", low14.exp().quantize(D("1e-2")))
print("x/2 >= 4 log(1+x/4) at 14:", 7 >= 4*ln(D("4.5")), " slope 1/2 >= 4/(x+4) for x>=4")
print("geometric later atoms 1/(1-u(14)) <=", (1/(1 - (-low14).exp())).quantize(D("1e-8")))
print("d - z >= 2 log 2 - log 2.002 =", (2*ln(2) - ln(D("2.002"))).quantize(D("1e-6")))
print("d_* = 10 log 2 =", (10*ln(2)).quantize(D("1e-6")), " entry value 7.69 above it:", D("7.69") > 10*ln(2))
# the part s >= 1 of ds at n >= 2: 2t-1-6 log(2t)-log(46080 pi) against P + 2z with t = z P 256^(n-1), z>=1, P>=14
pi = D("3.14159265358979323846264338327950288419")
t = D(14*256)
print("margin of the s>=1 part at the smallest case:", (2*t - 1 - 6*ln(2*t) - ln(46080*pi) - 14 - 2).quantize(D("1e-1")))
# predicted number: relative correction -(20/9) C_A g^2/(16 pi^2), b0 = 11 C_A/(48 pi^2), rational parts only
eta = F(-20, 9) / 16                    # times C_A g^2/pi^2
b0 = F(11, 48)                          # times C_A/pi^2
print("a = -eta/(2 b0) =", -eta/(2*b0), "=", float(-eta/(2*b0)))
print("2U2+3(V2-F2) = 144 p eta =", 144*eta, "x D_g C_A/pi^6;  via (9): a =", -F(1, 66)*144*eta)
