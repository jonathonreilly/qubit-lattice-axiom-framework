"""(2045)-(2049) of run 2456 for b >= 96: one step b -> b+1 at z = 6.815 gives z' >= 6.81 + (1+1/b)(z-6.81).
Direct recomputation with 40 digits for all b up to 3000 and for a sample of larger b, in every residue class mod 7
(the time floor((8b+11)/14) depends on b mod 7)."""
import importlib.util, sys, os
from decimal import Decimal as D, getcontext
getcontext().prec = 40
def L(x): return (1 + x).ln()
def f(r, x): return L(x) - L(x ** r) / r
def inv(r, v, lo, hi):
    for _ in range(90):
        m = (lo + hi) / 2
        if f(r, m) < v: lo = m
        else: hi = m
    return hi
def a_of(b): return (8 * b + 11) // 14
def step(b, z):
    a = a_of(b); h = b + 1; x = (-z * a / b).exp(); r, R = D(b) / a, D(h) / a
    for _ in range(3): x = inv(r, D(h) / b * f(R, x), x, x * D("1.5"))
    return -x.ln() / a * h
P = D("6.81"); zs = D("6.815")
def margin(b, z): 
    k = 1 / D(b); return (step(b, z) - P - (1 + k) * (z - P)) / k
worst = min((margin(b, zs), b) for b in range(96, 3001))
print("96 <= b <= 3000, z = 6.815: smallest value of (z' - P - (1+k)(z-P))/k = %.5f at b = %d" % worst)
big = [B + j for B in (10**4, 10**5, 10**6, 10**8) for j in range(7)]
print("b about 1e4, 1e5, 1e6, 1e8 (7 residues each): smallest %.5f" % min(margin(b, zs) for b in big))
for z in ("6.9", "7.2", "8", "10", "14"):
    print("z = %s: smallest margin over b = 96..400: %.4f" % (z, min(margin(b, D(z)) for b in range(96, 401, 3))))
