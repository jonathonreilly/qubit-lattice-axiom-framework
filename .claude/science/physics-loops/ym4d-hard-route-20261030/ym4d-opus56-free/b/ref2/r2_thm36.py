# Compare the on-file Theorem 36 (record/ym4d-method-transfer-1214-astra63/transfer.md, eq. (305)-(308)) with Theorem E of attack.md.
# D = log Z(T,b,b,b) - (1/r) log Z(b,b,b,b), b = rT.  Theorem E: l = kappa*D with kappa = r = 3/2, T = 2u; l <= 1/120 <=> D <= 1/180.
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
def d(r,s): return math.log(1+s)-math.log(1+s**r)/r
print("  r     s_r (Thm 36)   r*d_r(s_r) = loss in Theorem E units   exp(d_r)-1 (trace form)")
for r in (2,5/3,1.5,1.4,4/3,1.25,1.2):
    s=root(r); print("%.4f  %.6f (1/%.1f)   %.6f (1/%.1f)     %.6f (1/%.1f)"%(r,s,1/s,r*d(r,s),1/(r*d(r,s)),math.exp(d(r,s))-1,1/(math.exp(d(r,s))-1)))
print("Theorem E: r=1.5: loss 1/120=%.6f, trace 1/180=%.6f"%(1/120,1/180))
