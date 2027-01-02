# Referee B: independent evaluation of the Weyl datum of Proposition W (does not use work/scripts/weyl_datum.py).
# Method: split the s-integral at s=c.  Below c expand in images (elementary integrals); above c expand in
# momenta k in Z^4 (exponential integral E1).  The result must not depend on c.  Second method: trace form,
# with E0 fixed by two different times.  Third: Dirichlet series / zeta values.  Standard library only.
import math, itertools
from math import exp, log, pi, sqrt, log1p, expm1

EULER = 0.57721566490153286061
def E1(x):
    if x < 1.5:
        s, t, k = 0.0, 1.0, 1
        while True:
            t *= -x/k
            s -= t/k
            if abs(t/k) < 1e-19: break
            k += 1
        return -EULER - log(x) + s
    # Lentz continued fraction
    b = x + 1.0; c = 1e300; d = 1.0/b; h = d
    for i in range(1, 500):
        a = -i*i; b += 2.0
        d = 1.0/(a*d + b); c = b + a/c; dl = c*d; h *= dl
        if abs(dl-1.0) < 1e-16: break
    return h*exp(-x)

def F(L, c=None):
    V = math.prod(L)
    g = V**0.25
    c = c or g*g*0.9                       # split point in s (s has dimension length^2)
    # images: -(V/pi^2) sum_{n!=0} (-1)^{|n|} e^{-A/c}(1/(A c)+1/A^2)
    cut = 45.0
    R = [int(sqrt(cut*c)/l)+1 for l in L]
    tot = 0.0
    for n in itertools.product(*[range(-r, r+1) for r in R]):
        A = sum((a*l)**2 for a, l in zip(n, L))
        if A == 0 or A/c > cut: continue
        tot -= (-1)**(sum(n) & 1) * exp(-A/c)*(1/(A*c)+1/(A*A))
    tot += 1/(2*c*c)
    val = V/pi**2*tot
    # momenta: - sum_{k in Z^4} E1(B_k c),  B_k = pi^2 sum ((k_i+1/2)/L_i)^2
    K = [int(l*sqrt(cut/c)/pi)+1 for l in L]
    s2 = 0.0
    for k in itertools.product(*[range(0, kk+1) for kk in K]):
        B = pi*pi*sum(((a+.5)/l)**2 for a, l in zip(k, L))
        if B*c > cut: continue
        s2 += 16*E1(B*c)
    return val - s2

def logTr(T, B, cut=42.0):                 # 2 sum_k log(1+e^{-T w_k})
    K = [int(cut/T*l/(2*pi))+1 for l in B]
    t = 0.0
    for k in itertools.product(*[range(0, kk+1) for kk in K]):
        x = T*2*pi*sqrt(sum(((a+.5)/l)**2 for a, l in zip(k, B)))
        if x < cut: t += 16*log1p(exp(-x))
    return t
S = lambda T, B: expm1(logTr(T, B))

l2 = log(2)
print("cube, three split points:", ["%.12f" % F((1, 1, 1, 1), c) for c in (0.6, 0.9, 1.5)], " (2/3)log 2 = %.12f" % (2*l2/3))
print("scale invariance F(3,3,3,3) = %.12f" % F((3, 3, 3, 3)))
print("symmetry F(1,2,1.5,1.3) = %.12f, permuted %.12f" % (F((1, 2, 1.5, 1.3)), F((1.3, 1.5, 2, 1))))
# trace property: F(T,B) - logTr(T,B) must be linear in T (= -T E0)
for B in ((1, 1, 1), (2, 2, 2), (3, 3, 3), (1, 1.5, 2)):
    e = [(F((T,)+B) - logTr(T, B))/T for T in (0.7, 1.0, 1.9, 3.0)]
    print("B=%s: [F - log Tr part]/T at T=0.7,1,1.9,3 :" % (B,), ["%.12f" % x for x in e])
print("lowest w on the unit cube", 2*pi*sqrt(3)/2, " = pi sqrt3 =", pi*sqrt(3))
# Dirichlet series by brute force: sum (-1)^{n+1} r4(n) n^{-z}, z = 3 and 4, against 8(1-2^{1-z})(1-2^{2-z}) zeta(z) zeta(z-1)
def r4(n): return 8*sum(d for d in range(1, n+1) if n % d == 0 and d % 4 != 0)
def zeta(z, N=4000): 
    s = sum(k**-z for k in range(1, N)); return s + N**(1-z)/(z-1) + 0.5*N**-z + z*N**(-z-1)/12
R4 = [0]+[r4(n) for n in range(1, 1201)]
for z in (4, 5, 6):
    lhs = sum((-1)**(n+1)*R4[n]*n**-z for n in range(1, 1201))
    print("z=%d: series %.10f  closed form %.10f" % (z, lhs, 8*(1-2**(1-z))*(1-2**(2-z))*zeta(z)*zeta(z-1)))
print("limit z->2 numerically:", 8*(1-2**(-1-1e-7))*(1-2**(-1e-7))*pi**2/6*(1/1e-7+EULER)/pi**2)
F1 = F((1, 1, 1, 1)); F12 = F((1, 2, 2, 2)); F23 = F((2, 3, 3, 3))
print("--- table"); print("F(1,2,2,2)=%.10f F(2,3,3,3)=%.10f" % (F12, F23))
print("(E0) %.6f   two vacua %.6f" % (15*F1, 15*l2))
print("(E1),(E3) %.6f   two vacua %.6f" % (2*F12-F1, l2))
print("(E2) S(1;2^3) = %.6f" % S(1, (2, 2, 2)))
print("(E4) %.6f   two vacua %.6f" % (1.5*F23-F1, l2/2))
for r in (1, 1.2, 1.4, 1.5, 1.6, 1.65, 1.66, 1.7, 2): print("S(1;(%.2f)^3) = %.6f" % (r, S(1, (r, r, r))))
lo, hi = 1.5, 2.0
for _ in range(60):
    m = (lo+hi)/2
    if S(1, (m, m, m)) < 1: lo = m
    else: hi = m
print("S = 1 at r = %.5f" % lo)
# loss form 1.5 log(1+a) - log(1+s') as a function of the ratio r (E4 has r=1.5): where does Weyl beat two vacua?
for r in (1.1, 1.2, 1.25, 1.3, 1.4, 1.5, 2.0):
    w = r*logTr(1, (r, r, r)) - logTr(r, (r, r, r))
    print("loss r F(1,r^3)-F(r^4) at r=%.2f: Weyl %.4f, two vacua %.4f" % (r, w, (r-1)*l2))
