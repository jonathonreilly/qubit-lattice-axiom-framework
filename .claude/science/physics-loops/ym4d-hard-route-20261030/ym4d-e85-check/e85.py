import sys, math
from fractions import Fraction as F
from decimal import Decimal, getcontext
sys.path.insert(0, "../py")
import lean_data as LD
getcontext().prec = 60
c0, c1, c2, c3 = LD.counts
ord74 = lambda i: 4*c0[i-1][0] + 2*c1[i-1][0]
# Bessel ratio by series (independent enclosure), at beta0
def In(n, z, K=80):
    z = Decimal(z); s = Decimal(0); term = (z/2)**n / math.factorial(n)
    for k in range(K):
        s += term; term = term * (z/2)**2 / ((k+1)*(k+1+n))
    return s
b0 = Decimal(808825368)/Decimal(10**9)
r = In(2, b0)/In(1, b0)
x = Decimal(199876962)/Decimal(10**9); c = Decimal(4700771602)/Decimal(10**12)
kap = 2 + Decimal(7)/10*(1 + Decimal(687)/1000)
print("series r(beta0) =", r, "\n x e^{-kappa c} - r =", x*(-kap*c).exp() - r)
# E-85 enlarged-walk sector
u = F(99, 500); eta = F(999, 1000); xx = F(21, 100)
D12 = 6*5**12 + 16*sum((12-i)*5**(12-i-1)*ord74(i) for i in range(2, 12))
Sstar = 2*(sum(ord74(i)*u**(2*i) for i in range(2, 12)) + D12*u**24/(1 - 25*u*u))
h = xx/(u*eta)
rho17 = F(2,3)*(1 + F(17,20)**2/24)
print("D12(O) =", D12, " S* =", float(Sstar), " <1/7:", Sstar < F(1,7), " 3S*/(1-6S*) =", float(3*Sstar/(1-6*Sstar)))
print("h =", float(h), " h^18 =", float(h**18), "<3:", h**18 < 3, " h^6*25/36 =", float(h**6*F(25,36)), "<1:", h**6*F(25,36) < 1,
      " h^25 rho17^4 =", float(h**25*rho17**4), "<1:", h**25*rho17**4 < 1)
print("(23/24)^13 < (5/6)^3:", F(23,24)**13 < F(5,6)**3, float(F(23,24)**13), float(F(5,6)**3))
print("4x^18 < (0.23 eta)^18:", 4*xx**18 < (F(23,100)*eta)**18, " x*4^(1/18) =", 0.21*4**(1/18), " 0.23*eta =", 0.23*0.999)
print("eta^15000 < 2^-15:", float(eta)**15000, 2**-15)
tot = (3 + 6*F(23,100) + F(1,1000))/2**15
print("three sectors tail bound:", float(tot), " < 1/5000:", tot < F(1,5000), " remaining budget:", float(F(1,5000) - tot))
u0 = F(228,1000); B = F(1,1000); dl = F(1,2000)
print("u0 <= 0.23(1-B)^4:", u0 <= F(23,100)*(1-B)**4, float(F(23,100)*(1-B)**4))
print("delta*(6*.23+6*.23^2) =", float(dl*(6*F(23,100)+6*F(23,100)**2)), "< B:", dl*(6*F(23,100)+6*F(23,100)**2) < B)
wr = F(10801,10000); dr = F(10041,10000); t0 = F(25,24)
print("4 < wr^18:", 4 < wr**18, " 4t0/delta^2 < dr^4096:", 4*t0/dl**2 < dr**4096, " x*wr*dr < eta*u0:", xx*wr*dr < eta*u0, float(xx*wr*dr), float(eta*u0))
# Catalan claim
from math import comb
print("Catalan(s) <= 4^(s-1) s<=40:", all(comb(2*s,s)//(s+1) <= 4**(s-1) for s in range(1,41)))
# K3 at 17/20
p = F(21,1000); Q = F(137,100); rho = F(687,1000); t = 1 - p/(Q + 1/(1-rho))
R = F(17,20)/(4*(1+F(17,20)**2/24))
print("R(17/20) =", R, float(R), " 5 t R =", float(5*t*R), ">1:", 5*t*R > 1, " pole x* = 1/(5t) =", float(1/(5*t)))
print("series r(17/20) =", In(2, Decimal(17)/20)/In(1, Decimal(17)/20))
