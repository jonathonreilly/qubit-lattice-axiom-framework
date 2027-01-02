"""Guide (floats): size of the constant C in (19) of row 1912 and the time extent a
needed for C*512^3*a^4*Omega^a <= h/2, h = log(625/457). Not a proof step."""
import math
h2 = math.log(625/457)/2
for label, beta, r, q in (("r=1/64, beta=11/25", 0.44, 1/64, 0.9999),
                          ("r=1/50, beta=219/500", 0.438, 1/50, 0.9999)):
    s = 20001/20000; D = 5008/5; g = 1; nminus = 72
    C = 16*r + 8*D*g*(6*beta + r)/(nminus*(1-q)*math.log(s))
    Om = max(2**(-1/16), s**(-1/8))
    a = 48
    f = lambda a: math.log(C) + 3*math.log(512) + 4*math.log(a) + a*math.log(Om)
    lo, hi = 48, 10**12
    while hi - lo > 1:
        mid = (lo + hi)//2
        if f(mid) <= math.log(h2): hi = mid
        else: lo = mid
    print(f"{label}: C = {C:.4e}, 1-Omega = {1-Om:.4e}, a_min ~ {hi:.4e}")
