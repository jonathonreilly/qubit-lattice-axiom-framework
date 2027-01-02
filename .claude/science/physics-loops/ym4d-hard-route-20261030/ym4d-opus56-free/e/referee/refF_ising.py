# Referee F.  Exact checks of Section 4.3 (Theorem FL) on the two-dimensional Ising model.
# The 2D analogue of the theorem has the same proof (one transverse side instead of three).
# Z(T,L) from Kaufman's formula, in 80-digit decimal arithmetic; validated against brute force.
# Standard library only.  Run: python3 -I refF_ising.py
from decimal import Decimal as D, getcontext
import itertools, math, sys
getcontext().prec = 80
ONE = D(1); TWO = D(2)
def pi_():
    # Machin
    getcontext().prec += 5
    def atan_inv(n):
        x = ONE/n; s = x; k = 1; t = x; n2 = n*n
        while True:
            t = -t/n2; k += 2; u = t/k
            if abs(u) < D(10)**(-getcontext().prec): break
            s += u
        return s
    p = 4*(4*atan_inv(5)-atan_inv(239))
    getcontext().prec -= 5
    return +p
PI = pi_()
def dcos(x):
    x = x % (2*PI)
    s = ONE; t = ONE; k = 0; x2 = x*x
    while True:
        k += 2; t = -t*x2/(k*(k-1)); s += t
        if abs(t) < D(10)**(-getcontext().prec-2): break
    return s
def cosh(x): e = x.exp(); return (e+1/e)/2
def sinh(x): e = x.exp(); return (e-1/e)/2
def acosh(c): return (c+(c*c-1).sqrt()).ln()
class Ising:
    def __init__(self, K):
        self.K = K = D(K)
        self.s2 = sinh(2*K); self.c = cosh(2*K)*cosh(2*K)/self.s2
        self.lnA = (2*self.s2).ln()/2
        t = K.exp(); tanhK = (t-1/t)/(t+1/t)
        self.g0 = 2*K + tanhK.ln()       # signed gamma_0: < 0 for K < K_c
        self.cache = {}; self.zc = {}
    def gam(self, L):
        if L not in self.cache:
            odd = [acosh(self.c-dcos(PI*(2*r+1)/L)) for r in range(L)]
            even = [self.g0]+[acosh(self.c-dcos(PI*(2*r)/L)) for r in range(1, L)]
            self.cache[L] = (odd, even)
        return self.cache[L]
    def lnlam1(self, L):
        return L*self.lnA + sum(self.gam(L)[0])/2
    def lnZ(self, T, L):
        if (T, L) in self.zc: return self.zc[(T, L)]
        odd, even = self.gam(L)
        # factor out exp(T/2 sum |gamma|) of the odd set
        base = sum(odd)*T/2
        def pr(gs, sgn):
            p = ONE
            for g in gs:
                p *= (1 + sgn*(-T*g).exp())
            return (sum(gs)*T/2-base).exp()*p
        tot = pr(odd, 1)+pr(odd, -1)+pr(even, 1)+pr(even, -1)
        v = T*L*self.lnA + base + (tot/2).ln()
        self.zc[(T, L)] = v
        return v
    def f(self):
        # bulk free energy; trapezoid rule converges exponentially off criticality
        L = 1500
        return self.lnlam1(L)/L
def brute(K, T, L):
    K = float(K); tot = 0.0
    N = T*L
    for conf in range(1 << N):
        e = 0
        for t in range(T):
            for x in range(L):
                a = (conf >> (t*L+x)) & 1
                b = (conf >> (t*L+(x+1) % L)) & 1
                c = (conf >> (((t+1) % T)*L+x)) & 1
                e += (1 if a == b else -1)+(1 if a == c else -1)
        tot += math.exp(K*e)
    return math.log(tot)
def esym(p):
    """p[1..r] power sums -> e_0..e_r"""
    r = len(p)-1; e = [ONE]
    for l in range(1, r+1):
        s = D(0)
        for j in range(1, l+1):
            s += (1 if j % 2 else -1)*e[l-j]*p[j]
        e.append(s/l)
    return e
def e_w(mod, n, r, asp=2):
    B = asp*n; z = mod.lnZ(n, B)
    return esym([None]+[(mod.lnZ(j*n, B)-j*z).exp() for j in range(1, r+1)])
class Grid:
    """lists y_i(v) of step (3), 2D version: y_i(v) = lam_i(av)^a exp(-c_a a^2 v)"""
    def __init__(self, mod, a):
        self.mod = mod; self.a = a; self.ca = mod.lnlam1(a)/a
    def F(self, i, h):   # h may be a rational with a*h integer
        a = self.a; ah = a*h
        ah = int(ah)
        return (self.mod.lnZ(a*i, ah) - self.ca*a*i*ah).exp()
    def er(self, h, r):
        return esym([None]+[self.F(i, h) for i in range(1, r+1)])[r]
    def y1(self, h):
        L = int(self.a*h)
        return (self.a*(self.mod.lnlam1(L)-self.ca*L)).exp()
def fmt(x): return '%.3e' % x if x != 0 else '0'
def main():
    Kc = (1+TWO.sqrt()).ln()/2
    print('validation of Kaufman formula against brute force (log Z):')
    for K in ('0.3', '0.44', '0.6'):
        m = Ising(K)
        for T, L in ((3, 3), (3, 4), (4, 4), (3, 5), (5, 3)):
            print('  K=%s T=%d L=%d  %.10f  %.10f' % (K, T, L, m.lnZ(T, L), brute(K, T, L)))
    print('symmetry Z(T,L)=Z(L,T):', max(abs(Ising(k).lnZ(6, 11)-Ising(k).lnZ(11, 6)) for k in ('0.35', '0.44', '0.52')) < D(10)**-60)
    # ---- the theorem: e_{m+1}(w) at one n against the behaviour at all larger boxes
    print()
    print('2D Ising: n, e_2(w), e_3(w), e_4(w) for the box n x 2n, and T p(T) = T^2 (c(T)-f) at T = 2n, 8n, 32n')
    for name, K in (('Kc-0.04', Kc-D('0.04')), ('Kc-0.01', Kc-D('0.01')), ('Kc', Kc), ('Kc+0.01', Kc+D('0.01')), ('Kc+0.04', Kc+D('0.04'))):
        m = Ising(K)
        if name == 'Kc':
            G = D('0.91596559417721901505460351493238411077414937428167213426649811962176301977625476947935651292611510624857442261919619957903589880332585905943159473748115840699533202877331946051903872747816')
            f = TWO.ln()/2+2*G/PI
        else: f = m.f()
        for n in (3, 6, 12, 24, 48):
            e = e_w(m, n, 4)
            tp = [T*(m.lnlam1(T)-T*f) for T in (2*n, 8*n, 32*n)] if n <= 24 else [T*(m.lnlam1(T)-T*f) for T in (2*n, 8*n)]
            print('  %-8s n=%3d  e2=%-10s e3=%-10s e4=%-10s  Tp(T): %s' % (name, n, fmt(e[2]), fmt(e[3]), fmt(e[4]), ' '.join(fmt(x) for x in tp)))
    # ---- steps (4), (5), (6)
    print()
    for mm in (1, 2):
        r = mm+1; DD = (mm+1)**r; M = r+DD
        print('m=%d: r=%d D=%d M=%d gamma=1/%d' % (mm, r, DD, M, 2*DD))
        Ks = [Kc-D(x) for x in ('0.20', '0.12', '0.08', '0.05', '0.03')] + ([Kc+D(x) for x in ('0.03', '0.06', '0.12')] if mm == 2 else [])
        for K in Ks:
            mod = Ising(K)
            for a in ((3, 5, 8) if mm == 1 else (3, 4)):
                g = Grid(mod, a); g2 = Grid(mod, 2*a)
                d = max(g.er(l, r) for l in range(1, M+1))
                d2 = max(g2.er(l, r) for l in range(1, M+1))
                hs = [M+1, 2*M, 4*M] + [D(M)+D(1)/a, D(M)+ONE/2 if a % 2 == 0 else D(2*M)+D(2)/a]
                worst = max((g.er(h, r)/d) for h in hs)
                gam = 1/(2.0*DD)
                y = max(-g.y1(v).ln() for v in range(1, M+1))
                print('  K-Kc=%+.2f a=%d  delta_a=%s delta_2a=%s  delta_2a/delta_a^2=%s  (4): max_h e_r(y(h))/d=%s   (5): max -log y1=%s  /d^gamma=%s'
                      % (K-Kc, a, fmt(d), fmt(d2), fmt(d2/d/d), fmt(worst), fmt(y), fmt(float(y)/float(d)**gam)))
if __name__ == '__main__':
    main()
