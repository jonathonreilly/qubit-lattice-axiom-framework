# gen_wick.py -- writes lean/Wick2541.lean (or a test subset) from lean/wick_template.lean.
# Replicates the Lean enumeration order of matchings, computes with my Python Wick engine the literal
# polynomial of every chunk of matchings (Feynman gauge, full contraction, scale 256), and emits one
# kernel theorem per chunk.  The literals are untrusted hints: the kernel recomputes each chunk.
import sys, itertools, json
from fractions import Fraction as Fr
import ymwick as W, tt2
from ymwick import P, K, L, vneg, CANDS, DEN_OF

PEDGES = tt2.PROJ['full'][1]

def pairs_of(vertices):
    nv = len(vertices)
    legtypes = [tt2.legs_of(v) for v in vertices]
    Alegs = [(v, k) for v in range(nv) for k, t in enumerate(legtypes[v]) if t == 'A']
    clegs = [(v, k) for v in range(nv) for k, t in enumerate(legtypes[v]) if t == 'c']
    cblegs = [(v, k) for v in range(nv) for k, t in enumerate(legtypes[v]) if t == 'cb']
    ams = [am for am in W.matchings(Alegs) if not any(a[0] == b[0] for a, b in am)]
    gms = [list(zip(clegs, perm)) for perm in itertools.permutations(cblegs)]
    gms = [gm for gm in gms if not any(a[0] == b[0] for a, b in gm)]
    return [(am, gm) for am in ams for gm in gms], legtypes

def one_matching(vertices, legtypes, inj, prefactor, am, gm):
    """contribution of one (am, gm) to the unscaled integrand: dict key -> Fraction (None if disconnected)"""
    nv = len(vertices)
    ferm_order = [(v, k) for v in range(nv) for k, t in enumerate(legtypes[v]) if t in ('c', 'cb')]
    lines = [(a, b, 'A') for a, b in am] + [(a, b, 'g') for a, b in gm]
    comp = list(range(nv))
    def find(x):
        while comp[x] != x: x = comp[x]
        return x
    for a, b, _ in lines:
        ra, rb = find(a[0]), find(b[0])
        if ra != rb: comp[ra] = rb
    if len(set(find(x) for x in range(nv))) != 1: return None
    r = W.route([(a[0], b[0]) for a, b, _ in lines], nv, inj, CANDS + [P, vneg(P)])
    assert r is not None
    mom = {}
    for (a, b, _), t in zip(lines, r):
        mom[a] = t; mom[b] = vneg(t)
    fsign = 1
    if ferm_order:
        target = []
        for c_, cb_ in gm: target += [c_, cb_]
        fsign = W.perm_sign([ferm_order.index(x) for x in target])
    den = [0] * 5
    for (_, _, _), t in zip(lines, r):
        if t in DEN_OF: den[DEN_OF[t]] -= 1
    unions = [(('C',) + a, ('C',) + b) for a, b, _ in lines]
    pedges = [(('I',) + a, ('I',) + b) for (a, b, ty) in lines if ty == 'A']
    acc = {}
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
        assert ip % 2 == 0
        coef *= csign * (-1) ** (ip // 2)
        loops, dots = W.contract(vedges + pedges + PEDGES)
        dk = []; sg = 1
        for (u, w) in dots:
            if u < vneg(u): u = vneg(u); sg = -sg
            if w < vneg(w): w = vneg(w); sg = -sg
            dk.append((u, w) if u <= w else (w, u))
        key = (tuple(den), loops, 0, tuple(sorted(dk)))
        acc[key] = acc.get(key, 0) + coef * sg
    return acc

def lit_entries(acc):
    out = {}
    for ex, cd in tt2.to_poly(acc).items():
        for (nD, nX), cf in cd.items():
            v = cf * 256
            assert v.denominator == 1 and nX == 0
            key = tuple(-e for e in ex) + (nD,)
            out[key] = out.get(key, 0) + int(v)
    return {k: v for k, v in out.items() if v != 0}

def lean_lit(name, d):
    items = sorted(d.items())
    rows = ['(%d,%d,%d,%d,%d,%d,%d)' % (k + (v,)) for k, v in items]
    s = 'def %s : List LEntry := [' % name
    if rows:
        s += '\n' + ',\n'.join('  ' + ', '.join(rows[i:i + 5]) for i in range(0, len(rows), 5))
    return s + ']\n'

inj = lambda n: [P, vneg(P)] + [W.ZERO] * (n - 2)
CLASSES = [
    # name, lean class, lean inj, nf, mult, python vertices (callable), prefactor, loop order
    ('free', 'clsFree', 'inj2', 0, 4, lambda: [W.OP_T(0, '1'), W.OP_T(0, '2')], 1, 1),
    ('v3v3', 'clsV3V3', 'inj4', 2, 1, lambda: [W.OP_T(0, '1'), W.OP_T(0, '2'), W.V3(), W.V3()], Fr(1, 2), 2),
    ('v4', 'clsV4', 'inj3', 2, -1, lambda: [W.OP_T(0, '1'), W.OP_T(0, '2'), W.V4()], -1, 2),
    ('gh', 'clsGH', 'inj4', 2, 1, lambda: [W.OP_T(0, '1'), W.OP_T(0, '2'), W.VGH(), W.VGH()], Fr(1, 2), 2),
    ('t1a', 'clsT1a', 'inj3', 2, -4, lambda: [W.OP_T(1, '1'), W.OP_T(0, '2'), W.V3()], -1, 2),
    ('t1b', 'clsT1b', 'inj3', 2, -4, lambda: [W.OP_T(0, '1'), W.OP_T(1, '2'), W.V3()], -1, 2),
    ('t1t1', 'clsT1T1', 'inj2', 2, 8, lambda: [W.OP_T(1, '1'), W.OP_T(1, '2')], 1, 2),
]

def build(select, chunk, outname, limit=None):
    out = []
    summary = {}
    total = {1: {}, 2: {}}
    two_loop_names = []
    for (nm, cls, injn, nf, mult, mk, pref, order) in CLASSES:
        if select and nm not in select: continue
        vertices = mk()
        pairs, legtypes = pairs_of(vertices)
        n = len(pairs)
        accs = [one_matching(vertices, legtypes, inj(len(vertices)), pref, am, gm) for am, gm in pairs]
        nconn = sum(1 for a in accs if a is not None)
        summary[nm] = (n, nconn)
        out.append('/-! ### class %s : %d matchings (%d connected) -/\n' % (nm, n, nconn))
        out.append('theorem count_%s : (pairsOf %s).length = %d := by decide +kernel\n#print axioms count_%s\n' % (nm, cls, n, nm))
        hi_all = n if limit is None else min(n, limit)
        for lo in range(0, hi_all, chunk):
            hi = min(lo + chunk, hi_all)
            acc = {}
            for a in accs[lo:hi]:
                if a is None: continue
                for k, v in a.items(): acc[k] = acc.get(k, 0) + v
            lit = lit_entries(acc)
            for k, v in lit.items(): total[order][k] = total[order].get(k, 0) + v
            tn = '%s_%d_%d' % (nm, lo, hi)
            out.append(lean_lit('lit_' + tn, lit))
            out.append('theorem %s : same (classVal %s %s %d (%d) %d %d) (litEval lit_%s) = true := by decide +kernel\n#print axioms %s\n'
                       % (tn, cls, injn, nf, mult, lo, hi, tn, tn))
            if order == 2: two_loop_names.append('lit_' + tn)
    return out, summary, total, two_loop_names

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'test':
        select = sys.argv[2].split(','); chunk = int(sys.argv[3]); limit = int(sys.argv[4]) if len(sys.argv) > 4 else None
        out, summary, total, names = build(select, chunk, None, limit)
        tpl = open('lean/wick_template.lean').read()
        open('lean/wick_test.lean', 'w').write(tpl.replace('--DATA--', '\n'.join(out)))
        print(summary)
    elif mode == 'full':
        chunk = int(sys.argv[2])
        out, summary, total, names = build(None, chunk, None, None)
        # grouped tables: the same text block as in Pole2541.lean
        def grouped(tot):
            gdict = {}
            for k, v in tot.items():
                gdict.setdefault(k[:5], [0, 0, 0, 0])[k[5]] += v
            return {k: v for k, v in gdict.items() if any(v)}
        def lean_list(name, d):
            items = sorted(d.items())
            rows = ['(%d,%d,%d,%d,%d,%d,%d,%d,%d)' % (k + tuple(v)) for k, v in items]
            s = 'def %s : List Entry := [\n' % name
            s += ',\n'.join('  ' + ', '.join(rows[i:i + 4]) for i in range(0, len(rows), 4))
            return s + ']\n'
        block = lean_list('lit1', grouped(total[1])) + '\n' + lean_list('lit2', grouped(total[2]))
        ref = json.load(open('lit_grouped.json'))
        assert sorted([list(k), v] for k, v in grouped(total[1]).items()) == ref['lit1']
        assert sorted([list(k), v] for k, v in grouped(total[2]).items()) == ref['lit2']
        out.append('/-! ### assembly -/\n')
        out.append(block)
        out.append('/-- one loop: the free class is the grouped table lit1 -/\ntheorem assemble1 : same (litEval lit_free_0_2) (litEval (ungroup lit1)) = true := by decide +kernel\n#print axioms assemble1\n')
        out.append('/-- two loops: the sum of all chunks of all order-g^2 classes is the grouped table lit2 -/\ntheorem assemble2 :\n    same (sumRes [' + ',\n      '.join('litEval ' + n for n in names) + '])\n      (litEval (ungroup lit2)) = true := by decide +kernel\n#print axioms assemble2\n')
        tpl = open('lean/wick_template.lean').read()
        open('lean/Wick2541.lean', 'w').write(tpl.replace('--DATA--', '\n'.join(out)))
        print(summary, 'chunks', len(names) + 1)
