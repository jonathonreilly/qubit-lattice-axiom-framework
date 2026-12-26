# open1.py -- check 2541. One-loop ultraviolet pole of the open-index mark O_{ab,cd} = F^e_{ab} F^e_{cd}
# with two external gluon legs (1PI, amputated), general covariant gauge, plus the gluon self-energy pole.
# Purpose: test INPUT section 4 (open two-leg lemma) and the consequence r_S(4) = 0 of INPUT (17)-(18)
# by a direct calculation that uses neither the Ward identity nor the lemma.
# Pole convention: int d^Dk/(2 pi)^D f(k)  ->  (1/(16 pi^2)) (1/eps) <f_{-4}>,  D = 4 - 2 eps,
# <f_{-4}> = average over the unit 3-sphere of the part of f homogeneous of degree -4 in k.
# Internal index circuits are evaluated at D = 4 (the residue), as in the minimal-subtraction pole.
import itertools, sys, os
from fractions import Fraction as Fr
from math import comb
import ymwick as W

NB = 9
NAMES = ['k', 'p1', 'p2', 'e1', 'e2', 'u', 'v', 'w', 'z']
def bv(i):
    t = [0] * NB; t[i] = 1; return tuple(t)
Kk, P1, P2, E1, E2, U, V, Wv, Z = [bv(i) for i in range(NB)]
def vadd(a, b): return tuple(x + y for x, y in zip(a, b))
def vneg(a): return tuple(-x for x in a)
ZERO = tuple([0] * NB)

def EXT(evec):
    return [dict(c=Fr(1), ip=0, legs=['A'], edges=[(('I', 0), ('v', evec))], col=[])]

def OP_O(order):
    a, b, c, d = ('X', 'a'), ('X', 'b'), ('X', 'c'), ('X', 'd')
    return W.OP_FF(order, a, b, c, d)
PROJ_O = [(('v', U), ('X', 'a')), (('v', V), ('X', 'b')), (('v', Wv), ('X', 'c')), (('v', Z), ('X', 'd'))]

# ---- polynomials in basic dots: key (m, kx, ext): (k^2)^m * prod_{i in kx} (k.x_i) * prod_{(i,j) in ext} (x_i.x_j)
def padd(p, q, s=1):
    for k_, v_ in q.items():
        nv = p.get(k_, 0) + s * v_
        if nv == 0: p.pop(k_, None)
        else: p[k_] = nv
    return p
def pmul(p, q, mindeg=None):
    r = {}
    for (m1, kx1, e1), v1 in p.items():
        for (m2, kx2, e2), v2 in q.items():
            m = m1 + m2; kx = tuple(sorted(kx1 + kx2))
            if mindeg is not None and 2 * m + len(kx) < mindeg: continue
            key = (m, kx, tuple(sorted(e1 + e2)))
            nv = r.get(key, 0) + v1 * v2
            if nv == 0: r.pop(key, None)
            else: r[key] = nv
    return r
_dc = {}
def dotpoly(a, b):
    key = (a, b) if a <= b else (b, a)
    if key in _dc: return _dc[key]
    r = {}
    for i in range(NB):
        if not a[i]: continue
        for j in range(NB):
            if not b[j]: continue
            cf = Fr(a[i] * b[j])
            if i == 0 and j == 0: k_ = (1, (), ())
            elif i == 0: k_ = (0, (j,), ())
            elif j == 0: k_ = (0, (i,), ())
            else: k_ = (0, (), ((i, j) if i <= j else (j, i),))
            r[k_] = r.get(k_, 0) + cf
    _dc[key] = {k_: v_ for k_, v_ in r.items() if v_ != 0}
    return _dc[key]

LMAX = 4
_denc = {}
def den_series(q, n):
    """1/((k+q)^2)^n expanded for large k, terms lowering the degree by at most LMAX."""
    key = (q, n)
    if key in _denc: return _denc[key]
    qk = dotpoly(Kk, q)                       # k.q
    y1 = {k_: 2 * v_ for k_, v_ in qk.items()}     # 2 k.q   (degree +1, to be divided by k^2)
    y2 = dotpoly(q, q)                        # q^2
    res = {}
    for j in range(0, LMAX + 1):
        cj = (-1) ** j * comb(n + j - 1, j)
        # (2k.q + q^2)^j / (k^2)^(n+j)
        for i in range(0, j + 1):          # i factors 2k.q, j-i factors q^2: lowering = i + 2(j-i)
            if i + 2 * (j - i) > LMAX: continue
            term = {(-(n + j), (), ()): Fr(cj * comb(j, i))}
            for _ in range(i): term = pmul(term, y1)
            for _ in range(j - i): term = pmul(term, y2)
            padd(res, term)
    _denc[key] = res
    return res

def pairings(lst):
    if not lst:
        yield []
        return
    a = lst[0]
    for i in range(1, len(lst)):
        for rest in pairings(lst[1:i] + lst[i + 1:]):
            yield [(a, lst[i])] + rest

def uv_pole(poly):
    """poly in (m,kx,ext) -> dict ext -> coefficient of 1/eps (units 1/(16 pi^2))."""
    out = {}
    for (m, kx, ext), cf in poly.items():
        n = len(kx)
        if 2 * m + n != -4 or n % 2: continue
        norm = 1
        for j in range(4, n + 3, 2): norm *= j          # 4*6*...*(n+2)
        for pr in pairings(list(kx)):
            key = tuple(sorted(ext + tuple((a, b) if a <= b else (b, a) for a, b in pr)))
            out[key] = out.get(key, 0) + cf / norm
    return {k_: v_ for k_, v_ in out.items() if v_ != 0}

def route1(lines, nvert, inj, fixed):
    """one-loop routing; fixed: dict line index -> momentum (external lines)."""
    cands = []
    for s in (1, -1):
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                t = [0] * NB; t[0] = s; t[1] = a; t[2] = b
                cands.append(tuple(t))
    n = len(lines)
    assign = [fixed.get(i) for i in range(n)]
    lines_at = [[] for _ in range(nvert)]
    for li, (a, b) in enumerate(lines):
        lines_at[a].append((li, 1)); lines_at[b].append((li, -1))
    free = [i for i in range(n) if i not in fixed]
    def ok():
        for v in range(nvert):
            if all(assign[li] is not None for li, _ in lines_at[v]):
                s = ZERO
                for li, sg in lines_at[v]:
                    s = vadd(s, assign[li] if sg == 1 else vneg(assign[li]))
                if s != inj[v]: return False
        return True
    def rec(j):
        if j == len(free): return ok()
        for c in cands:
            assign[free[j]] = c
            if ok() and rec(j + 1): return True
        assign[free[j]] = None
        return False
    return list(assign) if rec(0) else None

def process1(vertices, ext_ids, inj, prefactor, proj_edges, general, acc, stats, one_pi=True):
    nv = len(vertices)
    legtypes = [W_legs(v) for v in vertices]
    Alegs = [(v, k) for v in range(nv) for k, t in enumerate(legtypes[v]) if t == 'A']
    clegs = [(v, k) for v in range(nv) for k, t in enumerate(legtypes[v]) if t == 'c']
    cblegs = [(v, k) for v in range(nv) for k, t in enumerate(legtypes[v]) if t == 'cb']
    ferm_order = [(v, k) for v in range(nv) for k, t in enumerate(legtypes[v]) if t in ('c', 'cb')]
    ghost_matchings = [list(zip(clegs, perm)) for perm in itertools.permutations(cblegs)]
    for am in W.matchings(Alegs):
        if any(a[0] == b[0] for a, b in am): continue
        if any(a[0] in ext_ids and b[0] in ext_ids for a, b in am): continue
        for gm in ghost_matchings:
            if any(a[0] == b[0] for a, b in gm): continue
            lines = [(a, b, 'A') for a, b in am] + [(a, b, 'g') for a, b in gm]
            def connected(skip=None):
                comp = list(range(nv))
                def find(x):
                    while comp[x] != x: x = comp[x]
                    return x
                for i, (a, b, _) in enumerate(lines):
                    if i == skip: continue
                    ra, rb = find(a[0]), find(b[0])
                    if ra != rb: comp[ra] = rb
                return len(set(find(x) for x in range(nv))) == 1
            if not connected(): continue
            internal = [i for i, (a, b, _) in enumerate(lines) if a[0] not in ext_ids and b[0] not in ext_ids]
            if one_pi and any(not connected(skip=i) for i in internal): continue
            fixed = {}
            for i, (a, b, _) in enumerate(lines):
                if a[0] in ext_ids: fixed[i] = inj[a[0]]
                elif b[0] in ext_ids: fixed[i] = vneg(inj[b[0]])
            r = route1([(a[0], b[0]) for a, b, _ in lines], nv, inj, fixed)
            if r is None: raise RuntimeError('no routing')
            stats['matchings'] = stats.get('matchings', 0) + 1
            mom = {}
            for (a, b, _), t in zip(lines, r):
                mom[a] = t; mom[b] = vneg(t)
            fsign = 1
            if ferm_order:
                target = []
                for c_, cb_ in gm: target += [c_, cb_]
                fsign = W.perm_sign([ferm_order.index(x) for x in target])
            def qof(t):
                # line momentum +-(k+q): return q (in terms of p1,p2), sign-normalised so that k has coefficient +1
                if t[0] < 0: t = vneg(t)
                assert t[0] == 1
                q = list(t); q[0] = 0
                return tuple(q)
            base_den = {}
            for i in internal:
                q = qof(r[i]); base_den[q] = base_den.get(q, 0) + 1
            unions = [(('C',) + a, ('C',) + b) for a, b, _ in lines]
            unions.append((('C', ext_ids[0], 0), ('C', ext_ids[1], 0)))      # external colours contracted with delta, divided by D_g
            Aint = [(lines[i][0], lines[i][1], r[i]) for i in internal if lines[i][2] == 'A']
            Aext = [(lines[i][0], lines[i][1]) for i in range(len(lines)) if i not in internal]
            choices = list(itertools.product((0, 1), repeat=len(Aint))) if general else [tuple([0] * len(Aint))]
            prop_sets = []
            for ch in choices:
                edges = [(('I',) + a, ('I',) + b) for a, b in Aext]
                den = dict(base_den); nx = 0
                for (a, b, t), c in zip(Aint, ch):
                    ia = ('I',) + a; ib = ('I',) + b
                    if c == 0: edges.append((ia, ib))
                    else:
                        edges.append((('v', t), ia)); edges.append((('v', t), ib))
                        q = qof(t); den[q] = den[q] + 1; nx += 1
                prop_sets.append((edges, tuple(sorted(den.items())), nx, (-1) ** nx))
            for combo in itertools.product(*vertices):
                coef = Fr(prefactor) * fsign
                ip = 0; vedges = []; col = []
                for v, term in enumerate(combo):
                    coef *= term['c']; ip += term['ip']
                    for (x, y) in term['edges']:
                        ends = []
                        for pin in (x, y):
                            if pin[0] == 'I': ends.append(('I', v, pin[1]))
                            elif pin[0] == 'M': ends.append(('v', mom[(v, pin[1])]))
                            else: ends.append(pin)
                        vedges.append((ends[0], ends[1]))
                    for kind, labs in term['col']:
                        col.append((kind, tuple((('C', v, l[1]) if l[0] == 'C' else ('E', v, l[1])) for l in labs)))
                ckind, csign = W.colour_value(col, unions)
                if ckind == 0: continue
                stats['colour'] = ckind
                assert ip % 2 == 0
                coef *= csign * (-1) ** (ip // 2)
                for pedges, den, nx, psign in prop_sets:
                    loops, dots = W.contract(vedges + pedges + proj_edges)
                    key = (den, nx, tuple(sorted((a, b) if a <= b else (b, a) for a, b in dots)))
                    acc[key] = acc.get(key, 0) + coef * psign * (4 ** loops)
                    stats['terms'] = stats.get('terms', 0) + 1

def W_legs(terms):
    lt = terms[0]['legs']
    for t in terms: assert t['legs'] == lt
    return lt

def pole_of(acc):
    """returns dict nx -> (dict extkey -> coeff)"""
    out = {}
    for (den, nx, dots), cf in acc.items():
        if cf == 0: continue
        num = {(0, (), ()): Fr(cf)}
        for (a, b) in dots: num = pmul(num, dotpoly(a, b))
        ser = {(0, (), ()): Fr(1)}
        for q, n in den: ser = pmul(ser, den_series(q, n))
        # need degree -4 of num*ser
        prod = {}
        bydeg = {}
        for k_, v_ in ser.items():
            bydeg.setdefault(2 * k_[0] + len(k_[1]), {})[k_] = v_
        for (m, kx, e), v_ in num.items():
            d = 2 * m + len(kx)
            part = bydeg.get(-4 - d)
            if part: padd(prod, pmul({(m, kx, e): v_}, part))
        padd(out.setdefault(nx, {}), uv_pole(prod))
    return out

def show(poly, maxn=None):
    def nm(pr): return '(%s.%s)' % (NAMES[pr[0]], NAMES[pr[1]])
    items = sorted(poly.items())
    s = ' '.join('%+s*%s' % (v_, ''.join(nm(p) for p in k_)) for k_, v_ in items[:maxn])
    return s + (' ... (%d terms)' % len(items) if maxn and len(items) > maxn else '')

if __name__ == '__main__':
    assert os.nice(0) > 0
    general = True
    st = {}
    # ---------------- self-energy: external legs with momenta p1 and p2 = -p1; write everything with p1
    # use ext momenta p1 and -p1
    inj = [P1, vneg(P1), ZERO, ZERO]
    acc = {}
    process1([EXT(E1), EXT(E2), W.V3(), W.V3()], [0, 1], inj, Fr(1, 2), [], general, acc, st)
    process1([EXT(E1), EXT(E2), W.VGH(), W.VGH()], [0, 1], inj, Fr(1, 2), [], general, acc, st)
    se = pole_of(acc)
    print('self-energy pole, amputated <A A> at order g^2, units g^2 C_A/(16 pi^2 eps):')
    for nx in sorted(se): print('   X^%d : %s' % (nx, show(se[nx])))
