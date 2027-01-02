"""Arithmetic for the necessary column condition (guide; formulas are symbolic in the note).
Necessary: log(1+S) <= 1/(2592 n0^3 q^3). Since S >= g1*exp(-n0*eps) and log(1+x) >= x/2 for x<=1,
a per-cell gap eps with multiplicity g1 must satisfy eps >= log(1296*g1*n0^3*q^3)/n0.
Fixed-h with optimal-size gap c/h and crude prefactor exp(12 beta h^3): needs h^4 <= c N/(12 beta)."""
from math import log
for q in (256,1024):
    for n0 in (8,16,32,64,128):
        thr=1/(2592*n0**3*q**3)
        eps=log(1296*n0**3*q**3)/n0
        print(f"q={q} n0={n0}: log(1+S) <= {thr:.3e}; per-cell gap eps >= {eps:.3f} (g1=1)")
