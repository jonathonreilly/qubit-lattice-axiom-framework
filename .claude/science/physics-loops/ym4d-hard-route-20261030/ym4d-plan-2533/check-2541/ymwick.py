# ymwick.py -- check 2541, independent Wick engine (plain Python, exact rationals).
# Euclidean pure Yang-Mills, general covariant gauge.  Weight exp(-S),
#   S = int [ F^a_{mn}F^a_{mn}/4 + (d.A)^2/(2 xi) + d_m cbar^a (D_m c)^a ],
#   F^a_{mn} = d_m A^a_n - d_n A^a_m + g f^{abc} A^b_m A^c_n .
# Fourier convention phi(x) = int_p e^{ipx} phi(p):  d_m -> i p_m  (p = Fourier momentum of the leg).
# <A^a_m(p) A^b_n(-p)> = delta^{ab} [ delta_mn - X p_m p_n / p^2 ] / p^2 ,  X = 1 - xi.
# <c^a(p) cbar^b(-p)> = delta^{ab} / p^2 .
# Vertices are entered as RAW monomials of the Lagrangian (no hand symmetrisation);
# all Wick pairings are enumerated by the program, so symmetry factors are not put in by hand.
from fractions import Fraction as Fr
import itertools

# ---------------------------------------------------------------- vertices
# A term: dict(c=Fraction, ip=int power of i, legs=[type...], edges=[(pin,pin)...], col=[('f',(a,b,c))...])
# pins: ('I',k) Lorentz index of leg k ; ('M',k) Fourier momentum of leg k ; ('X',name) open operator index
# colour labels: ('C',k) colour of leg k ; ('E',n) internal dummy colour

def V3():
    # + g f^{abc} (d_m A^a_n) A^b_m A^c_n     legs: 0:A^a_n  1:A^b_m  2:A^c_n
    return [dict(c=Fr(1), ip=1, legs=['A', 'A', 'A'],
                 edges=[(('M', 0), ('I', 1)), (('I', 0), ('I', 2))],
                 col=[('f', (('C', 0), ('C', 1), ('C', 2)))])]

def V4():
    # + (g^2/4) f^{abe} f^{cde} A^a_m A^b_n A^c_m A^d_n
    return [dict(c=Fr(1, 4), ip=0, legs=['A', 'A', 'A', 'A'],
                 edges=[(('I', 0), ('I', 2)), (('I', 1), ('I', 3))],
                 col=[('f', (('C', 0), ('C', 1), ('E', 0))), ('f', (('C', 2), ('C', 3), ('E', 0)))])]

def VGH():
    # + g f^{abc} (d_m cbar^a) A^b_m c^c      legs: 0:cbar 1:A 2:c
    return [dict(c=Fr(1), ip=1, legs=['cb', 'A', 'c'],
                 edges=[(('M', 0), ('I', 1))],
                 col=[('f', (('C', 0), ('C', 1), ('C', 2)))])]

def FF0(mu, al, nu, be, c=Fr(1)):
    # F0_{mu al}(leg0) F0_{nu be}(leg1), F0_{mu al} = i (p_mu A_al - p_al A_mu); colour delta
    # returns 4 terms; mu,al,nu,be are pins
    out = []
    for (s0, m0, a0) in ((1, mu, al), (-1, al, mu)):
        for (s1, m1, a1) in ((1, nu, be), (-1, be, nu)):
            out.append(dict(c=c * s0 * s1, ip=2, legs=['A', 'A'],
                            edges=[(('M', 0), m0), (('I', 0), a0), (('M', 1), m1), (('I', 1), a1)],
                            col=[('d', (('C', 0), ('C', 1)))]))
    return out

def FF1(mu, al, nu, be, c=Fr(1)):
    # g-linear part of F_{mu al} F_{nu be}:  F0_{mu al}(leg0) f A_nu(leg1) A_be(leg2) + f A_mu(leg1) A_al(leg2) F0_{nu be}(leg0)
    out = []
    for (s0, m0, a0) in ((1, mu, al), (-1, al, mu)):
        out.append(dict(c=c * s0, ip=1, legs=['A', 'A', 'A'],
                        edges=[(('M', 0), m0), (('I', 0), a0), (('I', 1), nu), (('I', 2), be)],
                        col=[('f', (('C', 0), ('C', 1), ('C', 2)))]))
    for (s0, m0, a0) in ((1, nu, be), (-1, be, nu)):
        out.append(dict(c=c * s0, ip=1, legs=['A', 'A', 'A'],
                        edges=[(('M', 0), m0), (('I', 0), a0), (('I', 1), mu), (('I', 2), al)],
                        col=[('f', (('C', 0), ('C', 1), ('C', 2)))]))
    return out

def FF2(mu, al, nu, be, c=Fr(1)):
    # g^2 part: f^{e b c} A^b_mu A^c_al  f^{e d h} A^d_nu A^h_be
    return [dict(c=c, ip=0, legs=['A', 'A', 'A', 'A'],
                 edges=[(('I', 0), mu), (('I', 1), al), (('I', 2), nu), (('I', 3), be)],
                 col=[('f', (('E', 0), ('C', 0), ('C', 1))), ('f', (('E', 0), ('C', 2), ('C', 3)))])]

_dummy = [0]
def newdummy():
    _dummy[0] += 1
    return ('Y', _dummy[0])

def contract_internal(terms, pairs):
    # identify pin a with pin b inside each term (internal index sum): add an edge (a,b)
    out = []
    for t in terms:
        t2 = dict(t); t2['edges'] = list(t['edges']) + list(pairs)
        out.append(t2)
    return out

def OP_FF(order, mu, al, nu, be):
    return {0: FF0, 1: FF1, 2: FF2}[order](mu, al, nu, be)

def OP_T(order, name):
    # T_{mu nu} = F_{mu a} F_{nu a} - (1/4) delta_{mu nu} F_{ab} F_{ab};  open pins ('X',name+'m'), ('X',name+'n')
    mu = ('X', name + 'm'); nu = ('X', name + 'n')
    a = newdummy(); a2 = newdummy()
    part1 = contract_internal(OP_FF(order, mu, a, nu, a2), [(a, a2)])
    b1 = newdummy(); b2 = newdummy(); b3 = newdummy(); b4 = newdummy()
    part2 = contract_internal(OP_FF(order, b1, b2, b3, b4), [(b1, b3), (b2, b4), (mu, nu)])
    for t in part2:
        t['c'] = t['c'] * Fr(-1, 4)
    return part1 + part2

def OP_F2(order, name):
    b1 = newdummy(); b2 = newdummy(); b3 = newdummy(); b4 = newdummy()
    return contract_internal(OP_FF(order, b1, b2, b3, b4), [(b1, b3), (b2, b4)])

# ---------------------------------------------------------------- momenta
P = (1, 0, 0); K = (0, 1, 0); L = (0, 0, 1)
def vadd(a, b): return (a[0] + b[0], a[1] + b[1], a[2] + b[2])
def vneg(a): return (-a[0], -a[1], -a[2])
def vsub(a, b): return vadd(a, vneg(b))
ZERO = (0, 0, 0)
CANON = [K, vsub(P, K), L, vsub(P, L), vsub(K, L)]          # A, B, C, H, E
DEN_OF = {}
for i_, v_ in enumerate(CANON):
    DEN_OF[v_] = i_; DEN_OF[vneg(v_)] = i_

# invariants: P.P=1, A=K^2, B=(P-K)^2, C=L^2, H=(P-L)^2, E=(K-L)^2
# polynomial in (A,B,C,H,E): dict exps(5) -> Fraction
def padd(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + s * v
        if r[k] == 0: del r[k]
    return r
def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}
def pscale(p, s): return {k: v * s for k, v in p.items()} if s != 0 else {}
ONE = {(0, 0, 0, 0, 0): Fr(1)}
def mono(i):
    e = [0] * 5; e[i] = 1
    return {tuple(e): Fr(1)}
PA, PB, PC, PH, PE = [mono(i) for i in range(5)]
BASIS_DOT = {
    (0, 0): ONE,
    (0, 1): pscale(padd(padd(ONE, PA), PB, -1), Fr(1, 2)),
    (0, 2): pscale(padd(padd(ONE, PC), PH, -1), Fr(1, 2)),
    (1, 1): PA,
    (1, 2): pscale(padd(padd(PA, PC), PE, -1), Fr(1, 2)),
    (2, 2): PC,
}
_dotcache = {}
def dotpoly(u, v):
    key = (u, v) if u <= v else (v, u)
    if key in _dotcache: return _dotcache[key]
    r = {}
    for i in range(3):
        for j in range(3):
            cf = u[i] * v[j]
            if cf:
                b = BASIS_DOT[(i, j) if i <= j else (j, i)]
                r = padd(r, b, cf)
    _dotcache[key] = r
    return r

# ---------------------------------------------------------------- matchings
def matchings(items):
    # all perfect matchings of a list
    if not items:
        yield []
        return
    a = items[0]
    for i in range(1, len(items)):
        b = items[i]
        rest = items[1:i] + items[i + 1:]
        for m in matchings(rest):
            yield [(a, b)] + m

def perm_sign(seq):
    seq = list(seq); s = 1
    for i in range(len(seq)):
        while seq[i] != i:
            j = seq[i]
            seq[i], seq[j] = seq[j], seq[i]
            s = -s
    return s

def route(lines, nvert, inj, cands):
    # lines: list of (va, vb); momentum t flows a->b: leg at a has Fourier momentum +t, leg at b has -t
    # constraint: sum of leg momenta at vertex v = inj[v].  Assign each line an element of cands.
    n = len(lines)
    assign = [None] * n
    lines_at = [[] for _ in range(nvert)]
    for li, (a, b) in enumerate(lines):
        lines_at[a].append((li, 1)); lines_at[b].append((li, -1))
    last = [max(li for li, _ in lines_at[v]) if lines_at[v] else -1 for v in range(nvert)]
    def ok(upto):
        for v in range(nvert):
            if last[v] == upto:
                s = ZERO
                for li, sg in lines_at[v]:
                    t = assign[li]
                    s = vadd(s, t if sg == 1 else vneg(t))
                if s != inj[v]: return False
        return True
    nloops = n - nvert + 1
    def fullrank():
        # the (K,L) coefficients of the line momenta must span a space of dimension = number of loops,
        # otherwise the assignment is only a special solution of the conservation equations
        vecs = [(t[1], t[2]) for t in assign]
        nz = [v for v in vecs if v != (0, 0)]
        if not nz: rank = 0
        else:
            v0 = nz[0]
            rank = 1
            for v in nz[1:]:
                if v0[0] * v[1] - v0[1] * v[0] != 0:
                    rank = 2; break
        return rank == nloops
    def rec(i):
        if i == n: return fullrank()
        for c in cands:
            assign[i] = c
            if ok(i) and rec(i + 1): return True
        assign[i] = None
        return False
    return list(assign) if rec(0) else None

CANDS = CANON + [vneg(v) for v in CANON]

# ---------------------------------------------------------------- Lorentz contraction
def contract(edges):
    # edges: list of (a,b); a vector end is ('v', triple); anything else is an index (appearing exactly twice)
    # returns (nloops, list of (u,v) vector pairs)
    chains = {}
    loops = 0
    dots = []
    for (a, b) in edges:
        av = (a[0] == 'v'); bv = (b[0] == 'v')
        if not av and not bv and a == b:
            loops += 1
            continue
        ea = a
        if not av and a in chains:
            ea = chains.pop(a)
            if ea[0] != 'v':
                if ea == b and not bv:
                    # closing a loop
                    del chains[b]
                    loops += 1
                    continue
        eb = b
        if not bv and b in chains:
            eb = chains.pop(b)
        eav = (ea[0] == 'v'); ebv = (eb[0] == 'v')
        if eav and ebv:
            dots.append((ea[1], eb[1]))
        elif eav:
            chains[eb] = ea
        elif ebv:
            chains[ea] = eb
        else:
            chains[ea] = eb; chains[eb] = ea
    assert not chains, chains
    return loops, dots

# ---------------------------------------------------------------- colour
def colour_value(colterms, unions, ncol_classes=None):
    # colterms: list of ('f',(a,b,c)) / ('d',(a,b)); unions: list of (a,b) identifications from propagators
    # returns (kind, sign): kind 'DG' (value D_g), 'DGCA' (value D_g C_A) or 0
    parent = {}
    def find(x):
        while parent.get(x, x) != x:
            parent[x] = parent.get(parent[x], parent[x]); x = parent[x]
        return x
    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry: parent[rx] = ry
    for (a, b) in unions: union(a, b)
    fs = []
    for kind, labs in colterms:
        if kind == 'd': union(labs[0], labs[1])
    for kind, labs in colterms:
        if kind == 'f': fs.append(tuple(find(x) for x in labs))
    if len(fs) == 0:
        return ('DG', 1)
    if len(fs) == 2:
        a, b = fs
        if len(set(a)) < 3 or len(set(b)) < 3: return (0, 0)
        if set(a) != set(b): raise ValueError('open colour')
        perm = [a.index(x) for x in b]
        return ('DGCA', perm_sign(perm))
    raise ValueError('unsupported colour')
