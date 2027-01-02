# Recheck of round-1 constants and counts used in cmtex-slice-r2.md (sections 2-3).
# Exact rationals where stated; floats are guides only.
from fractions import Fraction as Fr
from math import sqrt, log, exp
import itertools, sys

# ---- Bessel ratios by series (float guide) ----
def I(n, s, terms=60):
    h = s/2.0; tot = 0.0; t = h**n
    f = 1.0
    for k in range(1, n+1): f *= k
    t = h**n / f
    for k in range(terms):
        tot += t
        t *= h*h/((k+1)*(n+k+1))
    return tot
s = b = 0.85
u = I(2,s)/I(1,s); r2 = I(3,s)/I(1,s); r3 = I(4,s)/I(1,s)
Phi = lambda t: 2*I(1,t)/t
print("u=r1(s)=%.10f r2=%.8f r3=%.8f" % (u, r2, r3))
print("Phi(s)=%.8f Phi(2s)=%.8f kappa(1)=%.6f" % (Phi(s), Phi(2*s), Phi(2*s)/Phi(s)**2))
print("4u^4=%.8f (a=0.0073)  4u^8*1536=%.6f  4u^12*11264=%.6e" % (4*u**4, 4*u**8*1536, 4*u**12*11264))
var_kb = 1 - 3*u/b - u*u
print("Var_{k_b}(x)=1-3u/b-u^2=%.6f  0.48^2=%.6f" % (var_kb, 0.48**2))
print("16u^8*Var*1536=%.6f" % (16*u**8*var_kb*1536))
# ---- B_sq exact ----
a = Fr(73,10000)
Bsq = 1536*a*a*(Fr(234,1000) + Fr(24,10000)*(Fr(16,9)*Fr(15,4) + Fr(51,100)))
print("B_sq =", Bsq, "= %.10f" % float(Bsq))
d = sqrt(exp(float(Bsq))-1)
print("d = sqrt(e^Bsq - 1) = %.6f" % d)
for c in (0.105, 0.1059, 0.106, 0.107):
    val = log(1+c*c) - 2*log(1-c*d)
    print(" c=%.4f: log(1+c^2)-2log(1-cd)=%.6f  budget 1/16-Bsq=%.6f  ok=%s" % (c, val, 1/16-float(Bsq), val < 1/16-float(Bsq)))
print("log(1+0.105^2)=%.6f" % log(1+0.105**2))
# (DB) consequence
print("log(0.064494/0.0391)/0.85 = %.4f" % (log((exp(1/16)-1)/0.0391)/0.85))

# ---- lattice (Z/8)^3: cycle counts ----
L = 8
def site(x,y,z): return (x%L) + L*(y%L) + L*L*(z%L)
def coords(v): return (v%L, (v//L)%L, v//(L*L))
E = [(1,0,0),(0,1,0),(0,0,1)]
def nb(v, i, sg):
    x,y,z = coords(v); dx,dy,dz = E[i]
    return site(x+sg*dx, y+sg*dy, z+sg*dz)
def link(v, i):  # link id from v in +i direction
    return 3*v + i
def step_link(v, i, sg):
    return link(v,i) if sg>0 else link(nb(v,i,-1), i)
# count simple cycles of length m through origin by DFS; per-site count = (#rooted oriented at origin)/(2) ... 
def count_cycles(m):
    # number of self-avoiding closed walks of length m starting at origin (rooted, oriented)
    start = 0; cnt = 0
    def dfs(v, depth, visited, last):
        nonlocal cnt
        for i in range(3):
            for sg in (1,-1):
                if last is not None and (i, -sg) == last: continue
                w = nb(v,i,sg)
                if depth == m-1:
                    if w == start: cnt += 1
                    continue
                if w in visited: continue
                visited.add(w); dfs(w, depth+1, visited, (i,sg)); visited.discard(w)
    dfs(start, 0, {start}, None)
    return cnt
for m in (4,6,8):
    c = count_cycles(m)
    # each unrooted unoriented cycle counted 2m times over all roots; per site: c/(2m)*... rooted at origin counts cycles through origin with 2 orientations
    print("m=%d: rooted oriented SA closed walks at origin=%d -> cycles through a site=%d, total on torus=%d, per site=%.2f" % (m, c, c//2, c*512//(2*m), c/(2.0*m)))
