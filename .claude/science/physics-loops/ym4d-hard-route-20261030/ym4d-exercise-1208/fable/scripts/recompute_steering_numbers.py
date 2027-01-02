#!/usr/bin/env python3
"""
Hand recomputations of numbers that steer decisions in the record (step 6c, step 8).
GUIDE only: floating point (except the exact fractions of part F). NOT pre-registered tests:
the first four were first computed inline at 21:17 EST before this script existed; this script
reproduces them so that they can be rerun. Nothing here is a proof step.
Inputs marked 'recalled' are literature values from memory (not re-read in this run).
"""
import math
from fractions import Fraction

print("A. Theorem T slack (rows 1332, 1456):")
af = 3*math.pi**2/11
print(f"   one-loop rate 3 pi^2/11 = {af:.6f}; with q = L^-2 the factor is 1 + 2/4 = 3/2; bound 9 pi^2/22 = {1.5*af:.6f}")
print(f"   one-loop decrement of the inverse coupling per doubling (11 log 2)/(3 pi^2) = {11*math.log(2)/(3*math.pi**2):.6f}; two thirds of it = {2*11*math.log(2)/(9*math.pi**2):.6f}")

print("B. N(r) at aspect 512 (cmteq-owner-decisions-neon.md Q1), with T_c/sqrt(sigma) = 0.709 (recalled):")
for x in (0.1, 5.0):
    print(f"   r sqrt(sigma) = {x}: T/T_c = {512/(x*0.709):.1f}")

print("C. Onset of N(r) at aspect 512, ideal gas of one scalar of mass 3.7 sqrt(sigma) (recalled), threshold 0.169:")
m = 3.7
def f(x):
    T = 512/x
    return x**3*(m*T/(2*math.pi))**1.5*math.exp(-m/T)
lo, hi = 100.0, 20000.0
for _ in range(80):
    mid = (lo+hi)/2
    if f(mid) > 0.169: lo = mid
    else: hi = mid
print(f"   r sqrt(sigma) about {lo:.0f}; T about T_c/{1/(512/(lo*0.709)):.2f}")

print("D. Entrance of E(r): D * a sqrt(sigma), string tensions recalled:")
for b, a, D in ((2.2, 0.4690, 6), (2.3, 0.3690, 8), (2.4, 0.2660, 11), (2.5, 0.1905, 16)):
    print(f"   beta = {b}: D = {D}: {D*a:.3f}")
print("   local growth rate of the entrance size per unit beta between neighbours:")
tab = ((2.2, 0.4690), (2.3, 0.3690), (2.4, 0.2660), (2.5, 0.1905))
for (b1, a1), (b2, a2) in zip(tab, tab[1:]):
    print(f"   {b1} -> {b2}: {math.log(a1/a2)/(b2-b1):.2f}   (allowed by Theorem T: below {1.5*af:.2f})")

print("E. Pinned slab threshold (CA-FAIL): O(N) infrared bound gives order when beta > N G_3(0), N = 4.")
# G_3(0) = int d^3k/(2pi)^3 1/(2 sum_mu (1 - cos k_mu)); midpoint rule on an n^3 grid (no k = 0 point)
n = 160
ks = [(2*math.pi*(i+0.5)/n) for i in range(n)]
c = [1-math.cos(k) for k in ks]
tot = 0.0
for i in range(n):
    ci = c[i]
    for j in range(n):
        cij = ci + c[j]
        for l in range(n):
            tot += 1.0/(2.0*(cij + c[l]))
G3 = tot/n**3
print(f"   G_3(0) (midpoint rule, n = {n}; the grid value approaches the Watson value 0.252731 from below) = {G3:.5f}; 4 G_3(0) = {4*G3:.4f}; with the Watson value: {4*0.252731:.4f}")

print("F. Proposition P arithmetic (exact): two doublings from 1/100 with the kernel constant 70:")
x0 = Fraction(1, 100)
x1 = 70*x0*x0
x2 = 70*x1*x1
print(f"   70*(1/100)^2 = {x1} = {float(x1)}; 70*({x1})^2 = {x2} = {float(x2):.6f}; below 1/100: {x2 < x0}; below 1/200: {x2 < Fraction(1,200)}")
