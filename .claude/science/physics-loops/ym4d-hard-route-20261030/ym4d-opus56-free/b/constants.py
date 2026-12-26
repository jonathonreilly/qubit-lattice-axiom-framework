# Exact rational / high-precision check of the constants used in attack.md section 2.
# Plain python3, no numpy. All comparisons are done with Fractions; e^{1/36} is bounded above by a
# rational (Taylor partial sum plus geometric tail), so every inequality printed is certified.
from fractions import Fraction as F

z0 = F(1,36)
# upper bound for e^{z0}-1
term = F(1); s = F(0)
for n in range(1,8):
    term = term*z0/n
    s += term
tail = term*z0/8/(1-z0)          # sum_{n>=8} z0^n/n! <= term8 * 1/(1-z0)
d_hi = s + tail
print("e^{1/36}-1 <=", float(d_hi), " 4*delta<=1:", 4*d_hi <= 1)
# step (4): z >= delta(2-5 delta)  => delta <= z/(2-5 delta)
d1 = z0/(2-5*d_hi); f1 = 2-5*d1
d2 = z0/f1;         f2 = 2-5*d2
print("delta <= ", float(d1), float(d2), " divisor f =", float(f1), float(f2))
c0 = F(216,100)
f = F(19252,10000)
print("f1 >= 1.9252:", f1 >= f, "   8/f^2 =", float(8/f**2), " <= 2.16:", 8/f**2 <= c0)
# four axes
eps = F(1,300); u = c0*eps
Ak = [((1+u)**(2**k)-1)/c0 for k in range(4)]
print("A(x_k) bounds:", [float(a) for a in Ak], " all <= 1/36:", all(a <= z0 for a in Ak))
r = [((1+u)**(2**k)-1)/(2**k*u) for k in range(4)]
K = c0*sum(F(2)**(3-k)*(F(2)**k*r[k])**2 for k in range(4))
print("r_k:", [float(v) for v in r], "  K =", float(K), " <= 270:", K <= 270, "  K*eps =", float(K*eps))
# best threshold obtainable with the same scheme (scan)
import math
def run(eps, cap=4):
    # cap = |A|^2. returns K*eps or None
    lo=None
    c=cap/2*1.0
    for _ in range(200):
        u=c*eps
        A=[((1+u)**(2**k)-1)/c for k in range(4)]
        z=max(A)
        d=math.expm1(z)
        for _ in range(50): 
            den=2-(1+cap)*d
            if den<=0: return None
            d=z/den
        if cap*d>1: return None
        cn=2*cap/(2-(1+cap)*d)**2
        if abs(cn-c)<1e-13: break
        c=cn
    u=c*eps
    r=[((1+u)**(2**k)-1)/(2**k*u) for k in range(4)]
    K=c*sum(2**(3-k)*(2**k*r[k])**2 for k in range(4))
    return K*eps,K,c
for cap,name in ((1,"trivial centre subgroup"),(4,"Z2"),(9,"Z3")):
    best=None
    for n in range(50,3000):
        v=run(1/n,cap)
        if v and v[0]<1: best=(n,v); break
    print(name,"cap",cap,"largest threshold 1/n with contraction:",best)
