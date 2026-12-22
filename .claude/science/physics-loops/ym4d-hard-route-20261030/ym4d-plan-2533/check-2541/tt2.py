# tt2.py -- check 2541. Bare <T T> and <F^2 F^2> in D dimensions, one and two loops, general covariant gauge.
# Usage: python3 tt2.py [feynman|general] [projection ...]
import sys, time, resource, os
from fractions import Fraction as Fr
import ymwick as W
from ymwick import P, K, L, vneg, CANDS, DEN_OF
import twoloop_int as TI

def legs_of(terms):
    lt = terms[0]['legs']
    for t in terms: assert t['legs'] == lt
    return lt

def process(vertices, inj, prefactor, proj_edges, general, acc, stats, tag=None, acc_tag=None, split=None):
    """vertices: list of term lists. Adds to acc: key (dens5, nD, nX, dots) -> Fraction."""
    nv = len(vertices)
    legtypes = [legs_of(v) for v in vertices]
    Alegs = [(v, k) for v in range(nv) for k, t in enumerate(legtypes[v]) if t == 'A']
    clegs = [(v, k) for v in range(nv) for k, t in enumerate(legtypes[v]) if t == 'c']
    cblegs = [(v, k) for v in range(nv) for k, t in enumerate(legtypes[v]) if t == 'cb']
    ferm_order = [(v, k) for v in range(nv) for k, t in enumerate(legtypes[v]) if t in ('c', 'cb')]
    import itertools
    ghost_matchings = [list(zip(clegs, perm)) for perm in itertools.permutations(cblegs)]
    for am in W.matchings(Alegs):
        if any(a[0] == b[0] for a, b in am): continue
        for gm in ghost_matchings:
            if any(a[0] == b[0] for a, b in gm): continue
            lines = [(a, b, 'A') for a, b in am] + [(a, b, 'g') for a, b in gm]
            # connectivity
            comp = list(range(nv))
            def find(x):
                while comp[x] != x: x = comp[x]
                return x
            for a, b, _ in lines:
                ra, rb = find(a[0]), find(b[0])
                if ra != rb: comp[ra] = rb
            if len(set(find(x) for x in range(nv))) != 1: continue
            r = W.route([(a[0], b[0]) for a, b, _ in lines], nv, inj, CANDS + [P, vneg(P)])   # a line may carry exactly P (reducible graphs; P^2 = 1)
            if r is None: raise RuntimeError('no canonical routing')
            stats['matchings'] = stats.get('matchings', 0) + 1
            if split is not None:
                nbb = sum(1 for a_, b_, _ in lines if a_[0] >= 2 and b_[0] >= 2)
                acc_tag = split.setdefault('bulk-bulk lines %d' % nbb, {})
            mom = {}
            for (a, b, _), t in zip(lines, r):
                mom[a] = t; mom[b] = vneg(t)
            # fermion sign: target order c,cb per pair
            fsign = 1
            if ferm_order:
                target = []
                for c_, cb_ in gm: target += [c_, cb_]
                fsign = W.perm_sign([ferm_order.index(x) for x in target])
            base_den = [0] * 5
            for (_, _, _), t in zip(lines, r):
                if t in DEN_OF: base_den[DEN_OF[t]] -= 1
            unions = [(('C',) + a, ('C',) + b) for a, b, _ in lines]
            Alines = [(a, b, t) for (a, b, ty), t in zip(lines, r) if ty == 'A']
            nA = len(Alines)
            # propagator choices
            if general:
                choices = list(itertools.product((0, 1), repeat=nA))
            else:
                choices = [tuple([0] * nA)]
            prop_sets = []
            for ch in choices:
                edges = []; den = list(base_den); nx = 0
                for (a, b, t), c in zip(Alines, ch):
                    ia = ('I',) + a; ib = ('I',) + b
                    if c == 0:
                        edges.append((ia, ib))
                    else:
                        edges.append((('v', t), ia)); edges.append((('v', t), ib))
                        if t in DEN_OF: den[DEN_OF[t]] -= 1
                        nx += 1
                prop_sets.append((edges, tuple(den), nx, (-1) ** nx))
            for combo in itertools.product(*vertices):
                coef = Fr(prefactor) * fsign
                ip = 0
                vedges = []
                col = []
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
                    dk = []
                    sg = 1
                    for (u, w) in dots:
                        # canonical sign
                        if u < vneg(u): u = vneg(u); sg = -sg
                        if w < vneg(w): w = vneg(w); sg = -sg
                        dk.append((u, w) if u <= w else (w, u))
                    key = (den, loops, nx, tuple(sorted(dk)))
                    acc[key] = acc.get(key, 0) + coef * psign * sg
                    if acc_tag is not None:
                        acc_tag[key] = acc_tag.get(key, 0) + coef * psign * sg
                    stats['terms'] = stats.get('terms', 0) + 1

def to_poly(acc):
    """acc -> dict exps5 -> dict (nD, nX) -> Fraction"""
    out = {}
    for (den, loops, nx, dk), cf in acc.items():
        if cf == 0: continue
        p = {tuple(den): Fr(1)}
        for (u, w) in dk:
            p = W.pmul(p, W.dotpoly(u, w))
        for ex, v in p.items():
            d = out.setdefault(ex, {})
            d[(loops, nx)] = d.get((loops, nx), 0) + cf * v
    for ex in list(out):
        out[ex] = {k: v for k, v in out[ex].items() if v != 0}
        if not out[ex]: del out[ex]
    return out

def integrate2(poly):
    """two-loop: returns dict nX -> (Sp, Sn)"""
    res = {}
    dpow = {0: TI.S.const(1)}
    for ex, cd in poly.items():
        val = TI.F(*[-e for e in ex])
        if val[0].iszero() and val[1].iszero(): continue
        for (nD, nX), cf in cd.items():
            if nD not in dpow:
                s = TI.S.const(1)
                for _ in range(nD): s = s * TI.DSER
                dpow[nD] = s
            f = dpow[nD] * cf
            sp, sn = res.get(nX, (TI.ZERO_S, TI.ZERO_S))
            res[nX] = (sp + f * val[0], sn + f * val[1])
    return res

def integrate1(poly):
    """one-loop: polynomial in A,B only (K loop); returns dict nX -> series (G-scheme)"""
    res = {}
    for ex, cd in poly.items():
        assert ex[2] == 0 and ex[3] == 0 and ex[4] == 0, ex
        g, sig = TI.G(-ex[0], 0, -ex[1], 0)
        if g.iszero(): continue
        for (nD, nX), cf in cd.items():
            s = TI.S.const(cf)
            for _ in range(nD): s = s * TI.DSER
            res[nX] = res.get(nX, TI.ZERO_S) + s * g
    return res

PROJ = {
    # name: (operator kind, projection edges between open pins)
    'full':   ('T', [(('X', '1m'), ('X', '2m')), (('X', '1n'), ('X', '2n'))]),
    'trace':  ('T', [(('X', '1m'), ('X', '1n')), (('X', '2m'), ('X', '2n'))]),
    'q1':     ('T', [(('v', P), ('X', '1m')), (('v', P), ('X', '2m')), (('X', '1n'), ('X', '2n'))]),
    'q2':     ('T', [(('v', P), ('X', '1m')), (('v', P), ('X', '1n')), (('X', '2m'), ('X', '2n'))]),
    'q4':     ('T', [(('v', P), ('X', '1m')), (('v', P), ('X', '1n')), (('v', P), ('X', '2m')), (('v', P), ('X', '2n'))]),
    'f2':     ('F2', []),
}

def run(projname, general, keep=None):
    kind, pedges = PROJ[projname]
    OP = W.OP_T if kind == 'T' else W.OP_F2
    inj2 = lambda n: [P, vneg(P)] + [W.ZERO] * (n - 2)
    stats = {}
    # one loop
    acc0 = {}
    process([OP(0, '1'), OP(0, '2')], inj2(2), 1, pedges, general, acc0, stats)
    poly0 = to_poly(acc0)
    r0 = integrate1(poly0)
    # two loops, order g^2
    acc = {}
    tags = {}
    def T(name):
        tags[name] = {}
        return tags[name]
    process([OP(0, '1'), OP(0, '2'), W.V3(), W.V3()], inj2(4), Fr(1, 2), pedges, general, acc, stats, acc_tag=T('V3V3'))
    process([OP(0, '1'), OP(0, '2'), W.V4()], inj2(3), -1, pedges, general, acc, stats, acc_tag=T('V4'))
    process([OP(0, '1'), OP(0, '2'), W.VGH(), W.VGH()], inj2(4), Fr(1, 2), pedges, general, acc, stats, acc_tag=T('ghost'))
    process([OP(1, '1'), OP(0, '2'), W.V3()], inj2(3), -1, pedges, general, acc, stats, acc_tag=T('T1V3'))
    process([OP(0, '1'), OP(1, '2'), W.V3()], inj2(3), -1, pedges, general, acc, stats, acc_tag=T('T1V3'))
    process([OP(1, '1'), OP(1, '2')], inj2(2), 1, pedges, general, acc, stats, acc_tag=T('T1T1'))
    poly = to_poly(acc)
    r2 = integrate2(poly)
    if keep is not None:
        keep['poly0'] = poly0; keep['poly2'] = poly; keep['tags'] = {k: to_poly(v) for k, v in tags.items()}
    return r0, r2, stats, poly0, poly

def report(name, r0, r2):
    print('== projection %s' % name)
    for nx in sorted(r0):
        print('  one-loop  X^%d : %s' % (nx, r0[nx].show(-2, 1)))
    for nx in sorted(r2):
        sp, sn = r2[nx]
        tot = sp + sn
        lo = min(sp.norm().v if not sp.iszero() else 0, sn.norm().v if not sn.iszero() else 0, -4)
        print('  two-loop  X^%d : %s' % (nx, tot.show(-4, 0)))
        zl = ['e^%d: %s' % (k - 3, -6 * sn.coef(k - 6)) for k in range(0, 4)]
        print('             zeta3 terms (from -6 z3 e^3 * nested): %s ; lowest orders p:%d n:%d' % (
            '  '.join('e^%d: %s' % (k, -6 * sn.coef(k - 3)) for k in range(-4, 1)),
            sp.norm().v if not sp.iszero() else 99, sn.norm().v if not sn.iszero() else 99))

if __name__ == '__main__':
    assert os.nice(0) > 0, 'run under nice'
    mode = sys.argv[1] if len(sys.argv) > 1 else 'feynman'
    names = sys.argv[2:] or ['full']
    general = (mode == 'general')
    for nm in names:
        t0 = time.time()
        r0, r2, stats, poly0, poly = run(nm, general)
        report(nm, r0, r2)
        print('   stats', stats, 'monomials', len(poly), 'time %.1fs' % (time.time() - t0))
    print('peak RSS bytes', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
