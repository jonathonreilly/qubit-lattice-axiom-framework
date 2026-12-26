# Referee F.  Independent values for the ceilings of Section 4.3, and better ones.
# (1) e_{m+1}(w) at aspect 2 for: the Weyl datum F* of Proposition W; the photon without zero modes;
#     m+1 exact vacua, Z = (m+1) e^{fV}; the datum F*/16.
# (2) F*/16 is a torus datum: check of   F*(L)/16 = -T E0/16 + sum_{k in (N0+1/2)^3} log(1+e^{-T w_k})
#     in all four directions of a non-cubic box, F* from the theta integral of Proposition W.
# (3) the criteria (E0)-(E4) of 4.2 for F*/16.
# (4) an exact lattice version in 4D: Z(L) = prod_{0<=j_i<L_i} (mu^2 + sum_i (2-2cos(pi(j_i+1/2)/L_i))).
#     For each axis prod_{j0<T}(2 cosh E - 2cos(pi(j0+1/2)/T)) = 2 cosh(TE), so it is a torus array
#     (levels +-E_k/2 ... with integer multiplicities, simple top).  mu = 0: gapless, limit F*/16.
# Standard library only.  Run: python3 -I refF_ceilings.py
from decimal import Decimal as D, getcontext
import math
getcontext().prec = 90
PI = D('3.14159265358979323846264338327950288419716939937510582097494459230781640628620899862803482534211706798214808651')
def shells(half, cut):
    d = {}
    R = int(cut)+1
    for a in range(-R, R+1):
        for b in range(-R, R+1):
            for c in range(-R, R+1):
                x = (2*a+half)**2+(2*b+half)**2+(2*c+half)**2
                if 0 < x <= 4*cut*cut: d[x] = d.get(x, 0)+1
    return sorted(d.items())
W = shells(1, 16); P = shells(0, 16)
def lnN(sh, mult, stat, t):
    """log of Tr e^{-tH}/vacuum; mult = Fraction-like (num, den) applied to the shell multiplicity"""
    s = D(0)
    for x, m in sh:
        q = (-t*PI*D(x).sqrt()).exp()     # w = 2 pi sqrt(x)/2
        assert m*mult[0] % mult[1] == 0
        s += (m*mult[0]//mult[1])*((1+q).ln() if stat > 0 else -(1-q).ln())
    return s
def esym(p):
    r = len(p)-1; e = [D(1)]
    for l in range(1, r+1):
        e.append(sum(((1 if j % 2 else -1)*e[l-j]*p[j] for j in range(1, l+1)), D(0))/l)
    return e
def table(sh, mult, stat, t, r):
    L = [None]+[lnN(sh, mult, stat, j*t) for j in range(1, r+1)]
    return esym([None]+[(L[j]-j*L[1]).exp() for j in range(1, r+1)]), L[1]
half = D(1)/2
print('(1) e_{m+1}(w) on n x (2n)^3   [and (m+1)! e_{m+1}(w)]')
rows = {}
rows['Weyl F*'], lw = table(W, (2, 1), 1, half, 11)
rows['photon, no zero modes'], lp = table(P, (2, 1), -1, half, 11)
rows['F*/16'], l16 = table(W, (1, 8), 1, half, 11)
rows['F*/2'], l2 = table(W, (1, 1), 1, half, 11)
rows['m+1 vacua'] = [None]*2+[D(1)/D(r)**r for r in range(2, 12)]
for nm in rows:
    print('  %-22s' % nm, '  '.join('m=%d: %.4e [%.3e]' % (m, rows[nm][m+1], math.factorial(m+1)*rows[nm][m+1]) for m in (1, 2, 3, 4, 8)))
print('  log N: Weyl %.6f photon %.6f F*/16 %.6f' % (lw, lp, l16))
# ---------------------------------------------------------------- (2)
def theta4(q):
    s = 1.0; n = 1
    while True:
        a = q**(n*n)
        if a < 1e-18: break
        s += 2*(-1)**n*a; n += 1
    return s
def Fstar(L):
    # F* = (V/pi^2) int s^{-3} [1-prod theta4(e^{-Li^2/s})] ds ; s = e^{-u}: ds s^{-3} = e^{2u} du
    V = L[0]*L[1]*L[2]*L[3]
    def th(x):  # theta4(e^{-x}); for small x use the dual series
        if x > 1.0: return theta4(math.exp(-x))
        return 2*math.sqrt(math.pi/x)*sum(math.exp(-math.pi**2*(j+.5)**2/x) for j in range(6))
    N = 40000; a = -9.0; b = 5.5; h = (b-a)/N; tot = 0.0
    for i in range(N+1):
        u = a+i*h; y = 1.0
        for l in L: y *= th(l*l*math.exp(u))
        tot += (1 if i in (0, N) else 4 if i % 2 else 2)*math.exp(2*u)*(1-y)
    # below a: bracket = 1 - tiny product, integral of e^{2u} from -inf to a
    tot = tot*h/3+math.exp(2*a)/2
    return V/math.pi**2*tot
def modes(B, T, cut=9.0):
    """sum over k in (N0+1/2)^3 of log(1+e^{-T w_k})"""
    s = 0.0
    n = [int(cut*b)+2 for b in B]
    for i in range(n[0]):
        for j in range(n[1]):
            for k in range(n[2]):
                w = 2*math.pi*math.sqrt(((i+.5)/B[0])**2+((j+.5)/B[1])**2+((k+.5)/B[2])**2)
                if T*w < 45: s += math.log1p(math.exp(-T*w))
    return s
print('(2) F* on the cube: %.10f, (2/3) log 2 = %.10f' % (Fstar((1, 1, 1, 1)), 2*math.log(2)/3))
L = (1.0, 1.3, 1.7, 2.1)
print('    E0-free check in the four directions of', L, ': [F*(2T)-2F*(T)]/16 against the sum over k in (N0+1/2)^3')
for ax in range(4):
    B = tuple(L[i] for i in range(4) if i != ax); T = L[ax]
    l = (Fstar((2*T,)+B)-2*Fstar((T,)+B))/16
    r = modes(B, 2*T)-2*modes(B, T)
    print('    axis %d: %.9f  %.9f' % (ax, l, r))
# ---------------------------------------------------------------- (3)
print('(3) criteria of 4.2:            Weyl        F*/16      two vacua   threshold on file')
def F(t, l): return Fstar((t, l, l, l))
E0 = 16*F(1, 1)-F(2, 2); E1 = 2*F(1, 2)-F(2, 2); E4 = 1.5*F(2, 3)-F(3, 3)
S2 = float(lw); S1 = float(lnN(W, (2, 1), 1, D(1)))
l2_ = math.log(2)
print('    (E0) 16F(D^4)-F((2D)^4)     %9.4f  %9.4f  %9.4f   0.01' % (E0, E0/16, 15*l2_))
print('    (E1),(E3) 2F(D,(2D)^3)-F    %9.4f  %9.4f  %9.4f   0.01; 1/18; 0.064' % (E1, E1/16, l2_))
print('    (E2) excited sum S(M;(2M)^3)%9.4f  %9.4f  %9.4f   0.02' % (math.expm1(S2), math.expm1(S2/16), 1))
print('    (E4) (3/2)F(2u,(3u)^3)-F    %9.4f  %9.4f  %9.4f   1/120 = 0.0083' % (E4, E4/16, l2_/2))
print('    S(b;b^3)                    %9.5f  %9.5f  %9.4f   none' % (math.expm1(S1), math.expm1(S1/16), 1))
for r in (1.2, 1.4, 1.5, 1.6, 3.0, 4.0):
    s = float(lnN(W, (2, 1), 1, 1/D(r)))
    print('    S(a;(ra)^3) r=%.1f           %9.4f  %9.4f' % (r, math.expm1(s), math.expm1(s/16)))
# ---------------------------------------------------------------- (4)
def EK(B, mu2):
    out = []
    c = [[2-2*math.cos(math.pi*(j+.5)/b) for j in range(b)] for b in B]
    for x in c[0]:
        for y in c[1]:
            for z in c[2]:
                k = 1+(mu2+x+y+z)/2
                out.append(math.acosh(k))
    return out
def lnZ_lat(T, B, mu2):
    s = 0.0
    for e in EK(B, mu2):
        s += T*e+math.log1p(math.exp(-2*T*e))
    return s
def lnZ_prod(L, mu2):
    s = 0.0
    c = [[2-2*math.cos(math.pi*(j+.5)/b) for j in range(b)] for b in L]
    for x in c[0]:
        for y in c[1]:
            for z in c[2]:
                for w in c[3]: s += math.log(mu2+x+y+z+w)
    return s
print('(4) lattice array Z(L) = det: product over 4D modes against trace in each direction, L=(3,4,5,6), mu^2=0.01')
L = (3, 4, 5, 6)
print('    product %.12f ; traces' % lnZ_prod(L, .01), ' '.join('%.12f' % lnZ_lat(L[a], tuple(L[i] for i in range(4) if i != a), .01) for a in range(4)))
print('    mu = 0: e_{m+1}(w) on n x (2n)^3, m = 1, 2, 4, 8, and T^4(c(T,T,T)-f) at T = 2n (constant: gapless)')
def fbulk(mu2, N=160):
    # c(T,T,T)-f by Richardson is not needed: use T^4 (c(T)-c(2T)) instead
    return None
def c_cube(T, mu2): return sum(EK((T, T, T), mu2))/T**3
for n in (3, 4, 6, 8, 12, 16):
    E = EK((2*n,)*3, 0.0)
    r = 9
    LL = [None]
    # power sums in high precision: group equal energies to save time
    d = {}
    for e in E:
        key = round(e, 13); d[key] = d.get(key, 0)+1
    getcontext().prec = 60
    pw = [None]
    for j in range(1, r+1):
        s = D(0)
        for e, mlt in d.items():
            if 2*n*e < 60: s += mlt*(1+(-D(2*n*j)*D(e)).exp()).ln()
        pw.append(s)
    e_ = esym([None]+[(pw[j]-j*pw[1]).exp() for j in range(1, r+1)])
    T = 2*n
    print('    n=%2d  ' % n, '  '.join('%.4e' % e_[m+1] for m in (1, 2, 4, 8)), '   T^4 (c_T - c_2T) = %.5f' % (T**4*(c_cube(T, 0.0)-c_cube(2*T, 0.0))))
