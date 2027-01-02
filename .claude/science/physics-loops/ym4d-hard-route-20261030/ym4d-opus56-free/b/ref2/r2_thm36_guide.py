# GUIDE: largest side needed (author's dilute-gas guide, author_copies/thresholds.py) with the thresholds of the on-file Theorem 36
import sys; sys.path.insert(0,"(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-b/work/ref2/author_copies"); sys.path.insert(0,"(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-b/work/ref2")
from thresholds import guideL
import math
def lhs(r,s): return math.log(1/s)*(1-4*s**(r-1)*(1+s)/(1+s**r))
def rhs(s): return 3*(1+s)*math.log(1+s)/s
def root(r):
    lo,hi=1e-12,0.3
    for _ in range(200):
        m=(lo+hi)/2
        if lhs(r,m)>rhs(m): lo=m
        else: hi=m
    return lo
print("Theorem OF  r=2,   l=1/100 : L=%.3f"%guideL(2,0.01))
print("Theorem E   r=3/2, l=1/120 : L=%.3f"%guideL(1.5,1/120))
for r in (2,5/3,1.5,1.4,4/3,1.25):
    s=root(r); l=r*(math.log(1+s)-math.log(1+s**r)/r); print("Theorem 36  r=%.3f l=%.6f (1/%.1f): L=%.3f"%(r,l,1/l,guideL(r,l)))
