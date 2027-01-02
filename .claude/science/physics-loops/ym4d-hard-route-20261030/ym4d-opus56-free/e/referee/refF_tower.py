# Referee F.  (a) Arrays with a tower of low levels: free compact scalar in 4D (rotor zero mode, windings, oscillators), stiffness rho
#   chosen freely at each scale n ("arrays that change with n").  L = 2n = 1, t = n = 1/2:
#   N(t) = prod_{k!=0}(1-e^{-t 2pi|k|})^{-1} * sum_j e^{-t j^2/(2 rho)} * (sum_w e^{-t 2 pi^2 rho w^2})^3 .   Gapless for every rho.
#   Also q species of the minimal gapless array F*/16, and F*/16 times m0 vacua.
# (b) Conclusion (ii) on non-cubic boxes for the exact 4D determinant arrays (m = 1).
# Standard library only.  Run: python3 -I refF_tower.py
from decimal import Decimal as D, getcontext
import math
getcontext().prec = 60
PI = D('3.14159265358979323846264338327950288419716939937510582097494459')
def shells(half, cut):
    d = {}; R = int(cut)+1
    for a in range(-R, R+1):
        for b in range(-R, R+1):
            for c in range(-R, R+1):
                x = (2*a+half)**2+(2*b+half)**2+(2*c+half)**2
                if 0 < x <= 4*cut*cut: d[x] = d.get(x, 0)+1
    return sorted(d.items())
P = shells(0, 9); W = shells(1, 9)
def esym(p):
    e = [D(1)]
    for l in range(1, len(p)): e.append(sum(((1 if j % 2 else -1)*e[l-j]*p[j] for j in range(1, l+1)), D(0))/l)
    return e
osc = {}
def lnosc(j):
    if j not in osc: osc[j] = -sum(m*(1-(-j*PI/2*D(x).sqrt()).exp()).ln() for x, m in P)
    return osc[j]
def theta(c):
    s = D(1); k = 1
    while True:
        a = (-c*k*k).exp()
        if a < D(10)**-45: return s
        s += 2*a; k += 1
def e_comp(rho, r):
    f = lambda j: lnosc(j)+theta(D(j)/(4*rho)).ln()+3*theta(j*PI*PI*rho).ln()
    f1 = f(1); return esym([None]+[(f(j)-j*f1).exp() for j in range(1, r+1)])
print('(a) free compact scalar, aspect 2: minimum over the stiffness of e_{m+1}(w)')
best = {}
for i in range(-60, 61):
    rho = D(10)**(D(i)/20)
    e = e_comp(rho, 9)
    for m in (1, 2, 4, 8):
        if m not in best or e[m+1] < best[m][0]: best[m] = (e[m+1], rho)
for m in best: print('    m=%d: min e_{m+1} = %.4e at rho = %.3f' % (m, best[m][0], best[m][1]))
lw = {}
def lnw(j):
    if j not in lw: lw[j] = sum((m//8)*(1+(-j*PI/2*D(x).sqrt()).exp()).ln() for x, m in W)
    return lw[j]
for q in (1, 2, 3, 4, 8, 16):
    e = esym([None]+[(q*(lnw(j)-j*lnw(1))).exp() for j in range(1, 10)])
    print('    %2d copies of F*/16: ' % q, '  '.join('m=%d: %.3e' % (m, e[m+1]) for m in (1, 2, 4, 8)))
for k in (2, 3):
    e = esym([None]+[((lnw(j)-j*lnw(1))+(1-j)*D(k).ln()).exp() for j in range(1, 10)])
    print('    F*/16 times %d vacua: ' % k, '  '.join('m=%d: %.3e' % (m, e[m+1]) for m in (1, 2, 4, 8)))
# (b)
def lnS(B, t, mu2):
    s = 0.0
    c = [[2-2*math.cos(math.pi*(j+.5)/b) for j in range(b)] for b in B]
    for x in c[0]:
        for y in c[1]:
            for z in c[2]:
                u = (mu2+x+y+z)/2; E = math.log1p(u+math.sqrt(u*(u+2)))
                q = 2*t*E
                if q < 700: s += math.log1p(math.exp(-q))
    return s
print('(b) (ii) with m = 1, n = 3, a = 6: S = sum_{j>1}(lam_j/lam_1)^{L/2}, and -(a/L) log S')
for x in (1.0, 2.0, 3.0):
    mu2 = (x/3)**2
    e2 = None
    s1 = lnS((6, 6, 6), 3, mu2); s2 = lnS((6, 6, 6), 6, mu2); e2 = (1-math.exp(s2-2*s1))/2
    for shape in ((1, 1, 1), (1, 1, 3), (1, 2, 3), (1, 3, 3)):
        out = []
        for L in (6, 12, 24, 36):
            S = math.expm1(lnS(tuple(L*k for k in shape), L/2, mu2)); out.append('L=%d: %.2e (%.2f)' % (L, S, -6/L*math.log(S)))
        print('    mu n=%.0f e_2(w)=%.3e shape %s  %s' % (x, e2, shape, '  '.join(out)))
