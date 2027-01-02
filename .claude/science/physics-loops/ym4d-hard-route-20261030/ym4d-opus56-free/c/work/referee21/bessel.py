# I_2(b)/I_1(b) with rational partial sums and a rigorous remainder; inverse function by bisection. python3 -I
from fractions import Fraction as F
from math import factorial
def I(n,x,K=40):
    h=F(x)/2; return sum(h**(2*k+n)/(factorial(k)*factorial(k+n)) for k in range(K))
def u(x): return I(2,x)/I(1,x)
for b in ("0.8","0.816","0.81600949","0.8165","0.82","0.8223","0.85","1","1.0","1.1","1.2","1.23","1.236","1.24","1.3","2.2"):
    print(f"beta={b:11s} I2/I1={float(u(F(b))):.6f}   beta/4={float(F(b))/4:.6f}")
def inv(t):
    lo,hi=F(0),F(3)
    for _ in range(50):
        m=(lo+hi)/2; m=F(round(m*10**15),10**15)
        if u(m)<t: lo=m
        else: hi=m
    return float(lo)
for t in ("0.2","0.23","0.24","0.2835","0.291","0.29107","0.3","0.32","0.34","0.36"):
    print(f"u={t:8s} at beta={inv(F(t)):.5f}")
