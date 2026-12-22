# twoloop_int.py -- check 2541. Exact evaluation of massless two-loop propagator integrals
#   F(a1..a5) = int int  A^-a1 B^-a2 C^-a3 H^-a4 E^-a5 ,   P^2 = 1,
#   A=K^2, B=(K-P)^2, C=L^2, H=(L-P)^2, E=(K-L)^2, integer a_i of either sign, D = 4 - 2 eps.
# Measure per loop: d^Dk / pi^(D/2) divided by g1 = Gamma(1+eps) Gamma(1-eps)^2 / Gamma(1-2 eps)  ("G-scheme").
# A value is a pair (Sp, Sn) of Laurent series in eps with RATIONAL coefficients:
#   value = Sp + tau(eps) * Sn ,  tau = 1 - 6 zeta3 eps^3 - 9 zeta4 eps^4 - 42 zeta5 eps^5 + O(eps^6)
# (Sp: products of two integer-index one-loop integrals; Sn: nested ones).
from fractions import Fraction as Fr
from math import factorial

NT = 14   # number of retained terms of each series (relative)

class S:
    __slots__ = ('v', 'c')
    def __init__(self, v, c):
        self.v = v; self.c = (list(c) + [Fr(0)] * NT)[:NT]
    @staticmethod
    def const(x): return S(0, [Fr(x)])
    @staticmethod
    def lin(j, c): return S(0, [Fr(j), Fr(c)])       # j + c*eps
    def iszero(self): return all(x == 0 for x in self.c)
    def __mul__(self, o):
        if not isinstance(o, S): o = S.const(o)
        c = [Fr(0)] * NT
        for i, x in enumerate(self.c):
            if x == 0: continue
            for j in range(NT - i):
                y = o.c[j]
                if y != 0: c[i + j] += x * y
        return S(self.v + o.v, c)
    __rmul__ = __mul__
    def __add__(self, o):
        if not isinstance(o, S): o = S.const(o)
        if self.iszero(): return S(o.v, o.c)
        if o.iszero(): return S(self.v, self.c)
        v = min(self.v, o.v)
        c = [Fr(0)] * NT
        for i, x in enumerate(self.c):
            k = i + self.v - v
            if k < NT: c[k] += x
        for i, x in enumerate(o.c):
            k = i + o.v - v
            if k < NT: c[k] += x
        return S(v, c)
    def __neg__(self): return S(self.v, [-x for x in self.c])
    def __sub__(self, o): return self + (-o)
    def norm(self):
        c = list(self.c); v = self.v
        while c and c[0] == 0:
            c.pop(0); v += 1
        if not c: return S(0, [])
        return S(v, c)
    def inv(self):
        s = self.norm()
        a0 = s.c[0]
        assert a0 != 0
        b = [Fr(0)] * NT
        b[0] = 1 / a0
        for n in range(1, NT):
            acc = Fr(0)
            for k in range(1, n + 1):
                acc += s.c[k] * b[n - k]
            b[n] = -acc / a0
        return S(-s.v, b)
    def coef(self, order):
        k = order - self.v
        if k < 0: return Fr(0)
        if k >= NT: raise ValueError('precision exhausted')
        return self.c[k]
    def show(self, lo, hi):
        return '  '.join('e^%d: %s' % (k, self.coef(k)) for k in range(lo, hi + 1))

ZERO_S = S(0, [])
EPS = S(1, [Fr(1)])
DSER = S(0, [Fr(4), Fr(-2)])

_lininv = {}
def gam_ratio(n, c):
    """Gamma(n + c eps) / Gamma(1 + c eps) as a series (c != 0), or Gamma(n) for c == 0.
       returns None when the value is infinite (integer n <= 0 and c == 0)."""
    c = Fr(c)
    if c == 0:
        if n <= 0: return None
        return S.const(factorial(n - 1))
    r = S.const(1)
    if n >= 1:
        for j in range(1, n):
            r = r * S.lin(j, c)
    else:
        for j in range(n, 1):
            key = (j, c)
            if key not in _lininv: _lininv[key] = S.lin(j, c).inv()
            r = r * _lininv[key]
    return r

_Gcache = {}
def G(a, u, b, w, n=0, r=0):
    """one-loop coefficient for int (2k.v)^n / (k^2)^alpha ((k-p)^2)^beta, alpha = a+u eps, beta = b+w eps,
       term with (v^2 p^2)^r (2 p.v)^(n-2r), WITHOUT the combinatorial n!/((n-2r)! r!).
       returns (series, signature) with signature = dict c -> power of Gamma(1+c eps), divided by g1."""
    key = (a, u, b, w, n, r)
    if key in _Gcache: return _Gcache[key]
    u = Fr(u); w = Fr(w)
    num = [(a + b - r - 2, u + w + 1), (2 - a + n - r, -1 - u), (2 - b + r, -1 - w)]
    den = [(a, u), (b, w), (4 - a - b + n, -2 - u - w)]
    sig = {}
    val = S.const(1)
    zero = False
    for (m, c) in num:
        g = gam_ratio(m, c)
        if g is None: raise ValueError('divergent Gamma in numerator %r' % (key,))
        val = val * g
        if c != 0: sig[c] = sig.get(c, 0) + 1
    for (m, c) in den:
        g = gam_ratio(m, c)
        if g is None:
            zero = True; break
        val = val * g.inv()
        if c != 0: sig[c] = sig.get(c, 0) - 1
    if zero:
        res = (ZERO_S, None)
    else:
        # divide by g1 = Gamma(1+eps) Gamma(1-eps)^2 / Gamma(1-2eps)
        for c, p in ((Fr(1), -1), (Fr(-1), -2), (Fr(-2), 1)):
            sig[c] = sig.get(c, 0) + p
        sig = {c: p for c, p in sig.items() if p != 0}
        res = (val, sig)
    _Gcache[key] = res
    return res

SIG_ONE = {}
SIG_NEST = {Fr(2): 1, Fr(-2): 2, Fr(1): -2, Fr(-1): -1, Fr(-3): -1}   # outer integral divided by g1: log = sum_k zeta_k/k c_k eps^k, c_k=(-2)^k+2*2^k-2(-1)^k-1-3^k  (c_1=c_2=0, c_3=-18, c_4=-36, c_5=-210)

def multinom(n, parts):
    r = factorial(n)
    for p in parts: r //= factorial(p)
    return r

_Fcache = {}
def F(a1, a2, a3, a4, a5):
    key = (a1, a2, a3, a4, a5)
    if key in _Fcache: return _Fcache[key]
    res = _F(a1, a2, a3, a4, a5)
    _Fcache[key] = res
    return res

def _F(a1, a2, a3, a4, a5):
    if a5 <= 0:
        return (_Fprod(a1, a2, a3, a4, -a5), ZERO_S)
    if a1 <= 0:
        return (ZERO_S, _Fnest(a1, a2, a3, a4, a5))
    if a2 <= 0:
        return F(a2, a1, a4, a3, a5)
    if a3 <= 0:
        return F(a3, a4, a1, a2, a5)
    if a4 <= 0:
        return F(a4, a3, a2, a1, a5)
    # all positive: triangle rule on the K loop
    pref = (DSER + S.const(-2 * a5 - a1 - a2)).inv()
    t1 = F(a1 + 1, a2, a3, a4, a5 - 1); t2 = F(a1 + 1, a2, a3 - 1, a4, a5)
    t3 = F(a1, a2 + 1, a3, a4, a5 - 1); t4 = F(a1, a2 + 1, a3, a4 - 1, a5)
    sp = pref * ((t1[0] - t2[0]) * a1 + (t3[0] - t4[0]) * a2)
    sn = pref * ((t1[1] - t2[1]) * a1 + (t3[1] - t4[1]) * a2)
    return (sp, sn)

def _Fprod(a1, a2, a3, a4, m):
    # int int E^m / (A^a1 B^a2 C^a3 H^a4),  E = A + C - 2 K.L
    if a1 <= 0 or a2 <= 0 or a3 <= 0 or a4 <= 0: return ZERO_S
    tot = ZERO_S
    for i in range(m + 1):
        for j in range(m + 1 - i):
            n = m - i - j
            cm = multinom(m, (i, j, n)) * (-1) ** n
            for r in range(n // 2 + 1):
                g1v, sg = G(a1 - i, 0, a2, 0, n, r)
                if g1v.iszero(): continue
                assert sg == SIG_ONE, sg
                comb = Fr(factorial(n), factorial(n - 2 * r) * factorial(r))
                q = n - 2 * r        # power of (2 P.L) = (1 + C - H)
                for s in range(q + 1):
                    for t in range(q + 1 - s):
                        cq = multinom(q, (s, t, q - s - t)) * (-1) ** t
                        g2v, sg2 = G(a3 - j - r - s, 0, a4 - t, 0)
                        if g2v.iszero(): continue
                        assert sg2 == SIG_ONE, sg2
                        tot = tot + g1v * g2v * (cm * comb * cq)
    return tot

def _Fnest(a1, a2, a3, a4, a5):
    # a1 <= 0, a5 >= 1.  K = L + k:  A = k^2 + 2k.L + C,  B = (k-N)^2, N = P-L,  E = k^2
    n1 = -a1
    tot = ZERO_S
    for i in range(n1 + 1):
        for j in range(n1 + 1 - i):
            m = n1 - i - j
            cm = multinom(n1, (i, j, m))
            for r in range(j // 2 + 1):
                g1v, sg = G(a5 - i, 0, a2, 0, j, r)
                if g1v.iszero(): continue
                assert sg == SIG_ONE, sg
                comb = Fr(factorial(j), factorial(j - 2 * r) * factorial(r))
                q = j - 2 * r        # power of (2 N.L) = (1 - C - H)
                for s in range(q + 1):
                    for t in range(q + 1 - s):
                        cq = multinom(q, (s, t, q - s - t)) * (-1) ** (s + t)
                        # C^(m+r+s) H^(r+t + D/2 - (a5-i) - a2) / (C^a3 H^a4)
                        al = a3 - m - r - s
                        be = a4 - r - t + (a5 - i) + a2 - 2          # + eps
                        g2v, sg2 = G(al, 0, be, 1)
                        if g2v.iszero(): continue
                        assert sg2 == SIG_NEST, sg2
                        tot = tot + g1v * g2v * (cm * comb * cq)
    return tot

if __name__ == '__main__':
    # self tests (guides): known values in this normalisation
    g11, _ = G(1, 0, 1, 0)
    print('G(1,1)          ', g11.show(-1, 3))        # 1/(eps(1-2eps))
    sp, sn = F(1, 1, 1, 1, 0); print('F(1,1,1,1,0) p  ', sp.show(-2, 1))
    sp, sn = F(1, 1, 1, 1, -1); print('F(1,1,1,1,-1) p ', sp.show(-2, 1), ' expect -G^2/2')
    sp, sn = F(1, 1, 1, 1, 1)
    print('F(1,1,1,1,1) p  ', sp.show(-3, 1))
    print('F(1,1,1,1,1) n  ', sn.show(-3, 1))
    tot = sp + sn
    print('  p+n (tau->1)  ', tot.show(-3, 1), '  and zeta3 coefficient = -6 * [eps^-3 of n] =', -6 * sn.coef(-3))
    # symmetry tests of the tensor formulas: same integral through different branches
    def val(t): return (t[0] + t[1])
    for idx in [(1, 1, 1, 1, -2), (2, 1, 1, 1, -1), (1, 2, 2, 1, -2)]:
        a = F(*idx); b = F(idx[2], idx[3], idx[0], idx[1], idx[4])
        print(idx, 'K<->L symmetric:', all((a[0] - b[0]).coef(k) == 0 for k in range(-4, 3)))
    for idx in [(-1, 1, 1, 1, 1), (-2, 1, 1, 2, 1), (-1, 1, 1, -1, 1), (0, 1, 1, 0, 1), (-2, 2, 1, -1, 2)]:
        a = F(*idx)
        b = F(idx[3], idx[2], idx[1], idx[0], idx[4])     # combined K<->L and reflection
        print(idx, 'reflected equal:', all((a[1] - b[1]).coef(k) == 0 for k in range(-4, 3)), a[1].show(-2, 0))
