#!/usr/bin/env python3
"""refC: exact checks for Lemma 7, Corollary 3, Corollary 4 (standard library, exact fractions where possible)."""
from fractions import Fraction as Fr
import math
# (a) geometry of the bands, units R=1
ok = True
for n in range(0, 60):
    En = (1+Fr(1, 2**n))/2; En1 = (1+Fr(1, 2**(n+1)))/2; dn = En-En1
    ok &= dn == Fr(1, 2**(n+2)) and 4**n*dn == Fr(2**n, 4)
    for l in range(0, 60):
        ok &= 1+En1+2**(l+1)*dn <= 3*2**l
print("(a) delta_n, S_n delta_n = 2^(n-2), 1+R(E_{n+1}+2^{l+1}delta_n) <= 3*2^l :", ok)
# (b) recursion with a = kappa_L, exact
def run(L, A, factor, steps=60):
    kap = Fr(2**L, 4**5)/(A*(4**L+1)); a = kap*factor
    x = 2**L*a; good = True
    for n in range(steps):
        good &= x <= 2**L*a*Fr(1, 4**(5*n))
        x = A*4**(4*n)*(x*x+a*a*Fr(1, 4**(10*n)))
        if x.denominator.bit_length() > 200000: break
        # keep it finite: round x up to 4000 bits
        e = max(0, x.denominator.bit_length()-4000)
        if e: x = Fr(-((-x.numerator) >> e), max(1, x.denominator >> e))*(1+Fr(1, 2**3000))
        if x > 10**30: return "diverges at n=%d" % n
    return "x_n <= 2^L a 4^(-5n) for all n<%d: %s" % (steps, good)
for L in (5, 6, 8, 12):
    for A in (1, 1000, 10**9):
        print("(b) L=%2d A=%-10d a=kappa_L: %s ; a=10^4 kappa_L: %s" % (L, A, run(L, A, 1), run(L, A, 10**4)))
# (c) the shell sum: 4^{4n} sum_l (2^{n-2}2^l)^{-k} (3 2^l)^{2L} <= const 4^{4n} 4^{-10n} with k=2L+20
for L in (5, 6, 8, 12):
    k = 2*L+20; vals = []
    for n in range(0, 12):
        s = sum(Fr(2**(2*k), 2**(k*n))*Fr(1, 2**(k*l))*(3*2**l)**(2*L) for l in range(0, 60))
        vals.append(float(s*4**(10*n)))
    print("(c) L=%2d sup_n 4^{10n} * shell sum = %.4g (n=0), decreasing in n: %s" % (L, vals[0], all(vals[i+1] <= vals[i]*(1+1e-12) for i in range(11))))
# (d) Corollary 3: factor 2 on a step 2^{1/L}; 2(eps/8+eps/8)=eps/2
bad = 0
for L in (5, 7, 11):
    r = 2**(1/L)
    for i in range(-400, 400):
        t = 10**(i/40); t2 = t*r
        for s in (0, .25, .5, .75, 1):
            u = t+(t2-t)*s
            if (1+1/u)**(-L) > 2*(1+1/t)**(-L)*(1+1e-12): bad += 1
print("(d) (1+R/t)^(-L) <= 2 (1+R/t_i)^(-L) on [t_i,2^(1/L) t_i]: violations", bad)
# (e) Corollary 4: bound of the quotient on dyadic shells, test functions S(t)=exp(-E t) and powers, R=1
bad = 0
for L in (5, 6, 9):
    fs = [lambda t, E=E: math.exp(-E*t) for E in (0.01, .3, 1, 5, 40)]+[lambda t, p=p: t**(-p) for p in (2, 8, 9)]
    for S in fs:
        for i in range(-300, 200):
            t = 10**(i/50); q = S(t)/(1+1/t)**(2*L)
            if t >= 1: b = S(1.)
            else:
                k = math.floor(-math.log2(t)+1e-12)
                if 2.0**(-k) < t: k -= 1
                u = 2.0**(-k-1)
                if u > t: u /= 2; k += 1
                b = 2**8*2.0**(-(2*L-8)*k)*u**8*S(u)
            if q > b*(1+1e-9): bad += 1
print("(e) Corollary 4 shell bounds: violations", bad)
