"""Exact finite consistency test (a GUIDE, not a proof step) for check 2507.

Left side: a transcription of the NOV history recursion
  (G/Diagram.lean:17-42, G/Enumeration.lean:12-24, G/Ladder.lean:14-17,
   Dock/Recipes.lean:6-7, G/Lines.lean:18-45, KoszulAllocate.lean:23-25,
   Plane.lean:56-58)
with every node's scale integral "opened" at a finite set of distinct
scale samples (labels), each nonliteral node carrying one label that is
larger than every label below it.

Right side: an independent implementation of the conventional Gaussian
(Berezin) convolution on a free supercommutative polynomial algebra:
  Z = prod_k (1 + eta_k Delta_k) e^B,  F = log Z,  H = W(A e^B)/Z,
with Delta_k = sum K_k^{ab}(q) d_{(b,-q)} d_{(a,q)}  (K = C/2), and
coefficients [g^n eta_I] read as derivative symbols on words.

Finite mode model: atoms A (even), c (odd), K (odd); momenta in Z_N.
All arithmetic is exact (fractions). Random integer couplings.
"""
import itertools, random, sys, os
MUT = os.environ.get('MUT', '')
from fractions import Fraction as Fr
from functools import lru_cache

N = 3
ATOMS = [('A', False), ('c', True), ('K', True)]
NA = len(ATOMS)
MODES = [(a, q) for a in range(NA) for q in range(N)]
MIDX = {m: i for i, m in enumerate(MODES)}
M = len(MODES)

def par(x): return ATOMS[MODES[x][0]][1]
def mom(x): return MODES[x][1]
def neg(q): return (-q) % N
def mode(a, q): return MIDX[(a, q % N)]
def cross(p, q): return -1 if (p and q) else 1
def deg(l):
    d = False
    for x in l: d ^= par(x)
    return d
def net(l): return sum(mom(x) for x in l) % N

# ---------------- polynomial algebra (right side) -----------------
def mono_mul(m1, m2):
    lst = list(m1) + list(m2); sign = 1
    for i in range(1, len(lst)):
        j = i
        while j > 0 and lst[j-1] > lst[j]:
            if par(lst[j-1]) and par(lst[j]): sign = -sign
            lst[j-1], lst[j] = lst[j], lst[j-1]; j -= 1
    for i in range(1, len(lst)):
        if lst[i] == lst[i-1] and par(lst[i]): return None, 0
    return tuple(lst), sign

def padd(P, Q, c=1):
    R = dict(P)
    for m, v in Q.items():
        R[m] = R.get(m, 0) + c * v
        if R[m] == 0: del R[m]
    return R

def pmul(P, Q):
    R = {}
    for m1, v1 in P.items():
        for m2, v2 in Q.items():
            m, s = mono_mul(m1, m2)
            if m is None: continue
            R[m] = R.get(m, 0) + s * v1 * v2
    return {m: v for m, v in R.items() if v != 0}

def pder(x, P):
    """left derivative d_x"""
    R = {}
    for m, v in P.items():
        before = False
        for p, g in enumerate(m):
            if g == x:
                s = -1 if (par(x) and before) else 1
                mm = m[:p] + m[p+1:]
                R[mm] = R.get(mm, 0) + s * v
                if not par(x):
                    pass
            before ^= par(g)
    return {m: v for m, v in R.items() if v != 0}

def symbol_of(P, w):
    Q = P
    for x in w:          # first letter differentiated first
        Q = pder(x, Q)
        if not Q: return Fr(0)
    return Fr(Q.get((), 0))

# ---------------- model data -----------------
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 2507)
def ri(): return Fr(rng.randint(-3, 3))
E_MAX = 3
LABELS = list(range(1, E_MAX + 1))
alpha = {k: {} for k in LABELS}; beta = {k: {} for k in LABELS}
for k in LABELS:
    for q in range(N):
        if q <= neg(q):
            v = ri(); alpha[k][q] = v; alpha[k][neg(q)] = v
        beta[k][q] = ri()
def Cfull(k, a, b, q):
    if a == 0 and b == 0: return alpha[k][q]
    if a == 1 and b == 2: return beta[k][q]            # C^{cK}(q)
    if a == 2 and b == 1: return -beta[k][neg(q)]      # C^{Kc}(q) = (-1)^{1} C^{cK}(-q)
    return Fr(0)
def Khalf(k, a, b, q): return Cfull(k, a, b, q) / 2   # halfD analogue

def conserved_monos(atoms_list):
    out = []
    for qs in itertools.product(range(N), repeat=len(atoms_list)):
        if sum(qs) % N == 0:
            out.append(tuple(mode(a, q) for a, q in zip(atoms_list, qs)))
    return out

def random_poly(atom_lists, conserve):
    P = {}
    for al in atom_lists:
        for qs in itertools.product(range(N), repeat=len(al)):
            if conserve and sum(qs) % N: continue
            gens = [mode(a, q) for a, q in zip(al, qs)]
            m, s = mono_mul((), tuple(gens))
            if m is None: continue
            P = padd(P, {m: s * ri()})
    return P

A_, c_, K_ = 0, 1, 2
P1 = random_poly([[A_, A_, A_], [K_, A_, c_]], True)     # cubic bulk (rank 3 = 2*1+1)
P2 = random_poly([[A_, A_, A_, A_]], True)               # quartic bulk (rank 4)
HMARK = 3
Mk0 = random_poly([[A_, A_], [K_, c_]], False)          # mark order 0, rank 2 <= h
Mk1 = random_poly([[A_, A_, A_]], False)                 # mark order 1, rank 3 <= 2+h
BULK = {1: P1, 2: P2}
MARK = {0: Mk0, 1: Mk1}

NMAX = 3
# ---------------- right side: Gaussian convolution, log and ratio -----------------
# objects: dict (n, frozenset I) -> poly
def omul(X, Y):
    R = {}
    for (n1, I1), P in X.items():
        for (n2, I2), Q in Y.items():
            if n1 + n2 > NMAX or (I1 & I2): continue
            key = (n1 + n2, I1 | I2)
            R[key] = padd(R.get(key, {}), pmul(P, Q))
    return {k: v for k, v in R.items() if v}
def oadd(X, Y, c=1):
    R = dict(X)
    for k, v in Y.items():
        R[k] = padd(R.get(k, {}), v, c)
        if not R[k]: del R[k]
    return R
def oscale(X, c): return {k: {m: c * v for m, v in P.items()} for k, P in X.items()}
def Delta(k, P):
    R = {}
    for q in range(N):
        for a in range(NA):
            for b in range(NA):
                kv = Khalf(k, a, b, q)
                if kv == 0: continue
                R = padd(R, pder(mode(b, neg(q)), pder(mode(a, q), P)), kv)
    return R
def apply_step(k, X):
    R = dict(X)
    for (n, I), P in X.items():
        if k in I: continue
        D = Delta(k, P)
        if D:
            key = (n, I | {k})
            R[key] = padd(R.get(key, {}), D)
            if not R[key]: del R[key]
    return R

ONE = {(0, frozenset()): {(): Fr(1)}}
Bobj = {(n, frozenset()): P for n, P in BULK.items() if n <= NMAX}
expB = dict(ONE); term = dict(ONE)
for p in range(1, NMAX + 1):
    term = oscale(omul(term, Bobj), Fr(1, p)); expB = oadd(expB, term)
Aobj = {(n, frozenset()): P for n, P in MARK.items() if n <= NMAX}
Z = expB; Y = omul(Aobj, expB)
WMAX = 4
def trunc(X, dmax):
    R = {}
    for key, P in X.items():
        Q = {m: v for m, v in P.items() if len(m) <= dmax}
        if Q: R[key] = Q
    return R
for idx, k in enumerate(LABELS):
    Z = apply_step(k, Z); Y = apply_step(k, Y)
    left = len(LABELS) - idx - 1
    Z = trunc(Z, WMAX + 2 * left); Y = trunc(Y, WMAX + 2 * left)
    print('right side: applied sample', k, 'entries', len(Z), len(Y), flush=True)
X = oadd(Z, ONE, -1)
logZ = {}; Xp = dict(ONE)
for p in range(1, NMAX + 1):
    Xp = omul(Xp, X); logZ = oadd(logZ, Xp, Fr((-1) ** (p + 1), p))
Zinv = {}; Xp = dict(ONE); Zinv = oadd(Zinv, ONE)
for p in range(1, NMAX + 1):
    Xp = omul(Xp, X); Zinv = oadd(Zinv, Xp, (-1) ** p)
Hobj = omul(Y, Zinv)
print('right side done: log terms', len(logZ), 'ratio terms', len(Hobj), flush=True)

# ---------------- left side: NOV recursion transcription -----------------
def ladder(g, k):
    out = [g]
    while k > 0:
        g = ('close', g); out.append(g); k -= 1
    return out
def rankRoom(h, b, n): return 2 * n + (2 if b else h)
def tower(b, h, n, U):
    out = []
    for g in U: out.extend(ladder(g, rankRoom(h, b, n)))
    return out
def shortB(n): return [(i, n - i) for i in range(n + 1) if i < n and n - i < n]
def shortM(n): return [(i, n - i) for i in range(n + 1) if n - i < n]
_amb = {}
def ambient(n):
    if n in _amb: return _amb[n]
    if n == 0: r = []
    else:
        base = [('lit', n)]
        for (i, j) in shortB(n):
            for x in ambient(i):
                for y in ambient(j): base.append(('merge', x, y))
        r = tower(True, 4, n, base)
    _amb[n] = r; return r
_ins = {}
def insertions(h, n):
    if (h, n) in _ins: return _ins[(h, n)]
    base = [('lit', n)]
    for (i, j) in shortM(n):
        for x in ambient(i):
            for y in insertions(h, j): base.append(('merge', x, y))
    r = tower(False, h, n, base); _ins[(h, n)] = r; return r
def nodes(D):
    if D[0] == 'lit': return 0
    if D[0] == 'close': return 1 + nodes(D[1])
    return 1 + nodes(D[1]) + nodes(D[2])
def fee(b):
    if MUT == 'fee': return Fr(1)
    return Fr(1, 2) if b else Fr(1)

def scatter(w, f):
    if not w: return f((), ())
    i, rest = w[0], w[1:]
    return scatter(rest, lambda l, r: f((i,) + l, r) + (1 if MUT == 'scat' else cross(par(i), deg(l))) * f(l, (i,) + r))

class Sym:
    """symbol with the set of word lengths on which it can be nonzero (exact for
    homogeneous literals; close lowers the length by 2, a bridge gives r1+r2-2)."""
    def __init__(self, fn, ranks):
        self.fn = lru_cache(maxsize=None)(fn); self.ranks = frozenset(ranks)
    def __call__(self, w):
        if len(w) not in self.ranks: return Fr(0)
        return self.fn(tuple(w))
def sym_sum(lst):
    rk = set()
    for s in lst: rk |= s.ranks
    return Sym(lambda w: sum((s(w) for s in lst), Fr(0)), rk)
def lit_sym(P): return Sym(lambda w: symbol_of(P, w), {len(m) for m in P})
def close_sym(k, F):
    def fn(w):
        tot = Fr(0)
        for q in range(N):
            for a in range(NA):
                for b in range(NA):
                    kv = Khalf(k, a, b, q) * (2 if MUT == 'close' else 1)
                    if kv: tot += kv * F((mode(a, q), mode(b, neg(q))) + w)
        return tot
    return Sym(fn, {r - 2 for r in F.ranks if r >= 2})
def bridge_sym(k, F, H, c):
    def fn(w):
        def bt(u, v):
            q = neg(net(u)); tot = Fr(0)
            for i in range(NA):
                for j in range(NA):
                    kv = Khalf(k, i, j, q)
                    if kv == 0: continue
                    sg = 1 if MUT == 'bsign' else cross(ATOMS[j][1], deg(u))
                    tot += 2 * kv * (sg * F((mode(i, q),) + u)) * H((mode(j, neg(q)),) + v)
            return tot
        return c * scatter(w, bt)
    return Sym(fn, {r1 + r2 - 2 for r1 in F.ranks for r2 in H.ranks if r1 >= 1 and r2 >= 1})

LIT = {}
def lit_of(b, n):
    key = (b, n)
    if key not in LIT:
        P = BULK.get(n, {}) if b else MARK.get(n, {})
        LIT[key] = lit_sym(P)
    return LIT[key]

def evaluate(D, b, maxlab):
    """dict label-set -> Sym, summing all labellings with labels in 1..maxlab,
    each node's label above every label in its subtree."""
    if D[0] == 'lit': return {frozenset(): lit_of(b, D[1])}
    if D[0] == 'close':
        sub = evaluate(D[1], b, maxlab); out = {}
        for S, f in sub.items():
            lo = max(S) if S else 0
            for k in range(lo + 1, maxlab + 1):
                out.setdefault(S | {k}, []).append(close_sym(k, f))
        return {S: sym_sum(v) for S, v in out.items()}
    s1 = evaluate(D[1], True, maxlab); s2 = evaluate(D[2], b, maxlab); out = {}
    for S1, f1 in s1.items():
        for S2, f2 in s2.items():
            if S1 & S2: continue
            U = S1 | S2; lo = max(U) if U else 0
            for k in range(lo + 1, maxlab + 1):
                out.setdefault(U | {k}, []).append(bridge_sym(k, f1, f2, fee(b)))
    return {S: sym_sum(v) for S, v in out.items()}

def history_side(mult, b, n, E):
    I = frozenset(range(1, E + 1)); parts = []
    for D in mult:
        if nodes(D) != E: continue
        ev = evaluate(D, b, E)
        if I in ev: parts.append(ev[I])
    return sym_sum(parts), sum(1 for D in mult if nodes(D) == E)

def words(maxlen, conserved):
    for L in range(0, maxlen + 1):
        for w in itertools.product(range(M), repeat=L):
            if conserved and net(w) != 0: continue
            yield w

def run():
    report = []; bad = 0; checked = 0
    for n in range(1, NMAX + 1):
        amb = ambient(n)
        for E in range(0, E_MAX + 1):
            lhs, cnt = history_side(amb, True, n, E)
            rhsP = logZ.get((n, frozenset(range(1, E + 1))), {})
            maxlen = 4 if n <= 2 else 3
            nz = 0
            for w in words(maxlen, True):
                l = lhs(w); r = symbol_of(rhsP, w); checked += 1
                if l != 0: nz += 1
                if l != r:
                    bad += 1
                    if bad < 10: print('BULK MISMATCH', n, E, w, l, r, flush=True)
            report.append(('bulk', n, E, cnt, nz)); print('done bulk', n, E, 'nonzero', nz, 'bad so far', bad, flush=True)
    for n in range(0, NMAX):
        ins = insertions(HMARK, n)
        for E in range(0, E_MAX + 1):
            lhs, cnt = history_side(ins, False, n, E)
            rhsP = Hobj.get((n, frozenset(range(1, E + 1))), {})
            maxlen = 3
            nz = 0
            for w in words(maxlen, False):
                l = lhs(w); r = symbol_of(rhsP, w); checked += 1
                if l != 0: nz += 1
                if l != r:
                    bad += 1
                    if bad < 10: print('MARK MISMATCH', n, E, w, l, r, flush=True)
            report.append(('mark', n, E, cnt, nz)); print('done mark', n, E, 'nonzero', nz, 'bad so far', bad, flush=True)
    for row in report:
        print('%-4s order %d labels %d: histories with that node count %6d, nonzero words %5d' % row)
    print('multiset sizes: ambient', [len(ambient(n)) for n in range(1, NMAX + 1)],
          'insertions', [len(insertions(HMARK, n)) for n in range(0, NMAX)])
    print('checked', checked, 'word values; mismatches', bad)
    return bad

if __name__ == '__main__':
    sys.setrecursionlimit(10000)
    b = run()
    print('RESULT', 'AGREE' if b == 0 else 'DISAGREE')
