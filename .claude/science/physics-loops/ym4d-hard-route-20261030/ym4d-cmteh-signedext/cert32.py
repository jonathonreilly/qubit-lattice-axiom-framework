# Exact-integer certificate (Python side) for: at beta = 32, the vector-sector column operator has
# a Rayleigh quotient above A = r^4 (1 + r_1), using a 6-mode trial; and the 1-mode (signed pair) trial is below A.
# Bessel: I_nu(32) = sum_s 16^(2s+nu)/(s!(s+nu)!). H = 60! * 74!. N_nu = H * partial sum (s <= 60), exact integer.
# Tail (s >= 61): ratio <= 256/(62*63) < 1/2, so tail <= 2 t_61; H*2*t_61 = 2*16^(122+nu)*(74!/(61+nu)!)/61 <= T_nu.
from math import factorial as F
import numpy as np
from column import mats
S, BIG = 60, 74
H = F(S)*F(BIG)
def N(nu): return sum(16**(2*s+nu) * (F(S)//F(s)) * (F(BIG)//F(s+nu)) for s in range(S+1))
def T(nu): return (2*16**(122+nu)*(F(BIG)//F(61+nu)))//61 + 1
lo = {nu: N(nu) for nu in range(1, 14)}
hi = {nu: N(nu) + T(nu) for nu in range(1, 14)}
c = lambda m: m*(m+2)
def sums(y):
    M = len(y); pos = 0; neg = 0
    for m in range(1, M+1):
        for n in range(1, M+1):
            for k in range(abs(m-n), m+n+1, 2):
                coef = y[m-1]*y[n-1]*(k+1)*(c(m)+c(n)-c(k))//2
                assert (c(m)+c(n)-c(k)) % 2 == 0
                if coef >= 0: pos += coef * lo[m+1]**2 * lo[n+1]**2 * lo[k+1]
                else: neg += (-coef) * hi[m+1]**2 * hi[n+1]**2 * hi[k+1]
    W = sum(c(m)*y[m-1]**2 for m in range(1, M+1))
    neg += W * hi[2]**4 * (hi[1] + hi[3])
    return pos, neg
# trial from the 6x6 block top eigenvector (float, only used to choose integers)
a, Ds, Dv = mats(32.0, 120)
ev, V = np.linalg.eigh(Dv[:6, :6]); w = V[:, np.argmax(ev)]
y = w/np.sqrt([c(m) for m in range(1, 7)]); y = y/np.abs(y).max()
yi = [int(round(1000*t)) for t in y]
print("trial integers y =", yi)
pos, neg = sums(yi)
print("6-mode: pos > neg:", pos > neg, " ratio pos/neg ~ %.6f" % (pos/neg))
p1, n1 = sums([1])
print("1-mode (signed pair): pos < neg:", p1 < n1, " ratio ~ %.6f" % (p1/n1))
# float cross-check of the 6-mode Rayleigh quotient / A
from fractions import Fraction as Fr
print("float Rayleigh/A for this integer trial:", float(np.array(yi)@ (np.diag(np.sqrt([c(m) for m in range(1,7)])) @ Dv[:6,:6] @ np.diag(np.sqrt([c(m) for m in range(1,7)]))) @ np.array(yi)) / (sum(c(m)*yi[m-1]**2 for m in range(1,7)) * a[1]**4*(1+a[2])))
print("rel width of Bessel enclosure nu=1:", float(Fr(T(1), N(1))))
