"""End-to-end check of the individual CPS map modulus formula on a small complex.

Three plaquettes p_0,p_1,p_2 share one link e0 = (v0 even -> v1 odd); each has
private vertices v2f (even), v3f (odd) and private links a_f: v2f->v1,
b_f: v2f->v3f, d_f: v0->v3f (all oriented even -> odd).  Each face carries two
Taylor copies: U_f = g_e0 inv(g_a) g_b inv(g_d), inv g = eps^-1 g^T eps.
So j(e0)=3, private links j=1.

For every map (pi,sigma at e0; private links have one pairing) the weight is
evaluated by explicit numeric tensor contraction (einsum over all indices) times
the Weingarten entry G^+_{pi,sigma}.  Checked:
  (a) signed sum over maps = Haar integral prod_f E[tr U_f^2] = 1;
  (b) |weight| = prod_e 2^{c_e}/((j_e+1)!)^2 * prod_v 2^{l_v}, with l_v counted
      as cycles of the vertex graph (corner wiring + endpoint matchings);
  (c) total modulus vs the formula's total.
"""
import itertools, math, string
from fractions import Fraction as F
import numpy as np
import sympy as sp
from link import pairings, cycles, pair_vec

eps = np.array([[0, 1], [-1, 0]], dtype=float)
epsinv = np.linalg.inv(eps)

NF, NC = 3, 2
copies = [(f, c) for f in range(NF) for c in range(NC)]
# link occurrences: per link, list of copies (order fixes slot numbers)
links = ['e0'] + [f'{t}{f}' for f in range(NF) for t in 'abd']
occ = {L: [] for L in links}
for (f, c) in copies:
    for L in ('e0', f'a{f}', f'b{f}', f'd{f}'):
        occ[L].append((f, c))
slot = {L: {cp: k for k, cp in enumerate(occ[L])} for L in links}

# index labels for each copy: i0,i1,x1,y1,i2,i3,x3,y3
letters = string.ascii_letters
lab = {}
it = iter(letters)
for cp in copies:
    for nm in ('i0', 'i1', 'x1', 'y1', 'i2', 'i3', 'x3', 'y3'):
        lab[(cp, nm)] = next(it)

# for each link occurrence: (row index label, col index label)
def rc(L, cp):
    f, c = cp
    if L == 'e0':
        return lab[(cp, 'i0')], lab[(cp, 'i1')]
    if L == f'a{f}':
        return lab[(cp, 'y1')], lab[(cp, 'x1')]
    if L == f'b{f}':
        return lab[(cp, 'i2')], lab[(cp, 'i3')]
    if L == f'd{f}':
        return lab[(cp, 'y3')], lab[(cp, 'x3')]

fixed_terms = []  # eps / epsinv tensors from inverses
for cp in copies:
    fixed_terms.append((epsinv, lab[(cp, 'i1')] + lab[(cp, 'x1')]))
    fixed_terms.append((eps, lab[(cp, 'y1')] + lab[(cp, 'i2')]))
    fixed_terms.append((epsinv, lab[(cp, 'i3')] + lab[(cp, 'x3')]))
    fixed_terms.append((eps, lab[(cp, 'y3')] + lab[(cp, 'i0')]))

def contract(match):
    terms = list(fixed_terms)
    for L, (pi, sg) in match.items():
        for (a, b) in pi:
            terms.append((eps, rc(L, occ[L][a])[0] + rc(L, occ[L][b])[0]))
        for (a, b) in sg:
            terms.append((eps, rc(L, occ[L][a])[1] + rc(L, occ[L][b])[1]))
    spec = ','.join(t[1] for t in terms) + '->'
    return np.einsum(spec, *[t[0] for t in terms], optimize='greedy')

Gp = {}
for j in (1, 3):
    P = list(pairings(range(2 * j)))
    B = sp.Matrix.hstack(*[pair_vec(p, 2 * j) for p in P])
    G = B.T * B
    Gp[j] = (P, G / math.factorial(j + 1) ** 2)

# vertex graph: node = (link, end, copy). corner wiring per copy at each vertex.
# ends: 'r' = row (start vertex), 'c' = col (end vertex)
def vertex_of(L, end, f):
    if L == 'e0': return 'v0' if end == 'r' else 'v1'
    t = L[0]
    return {('a', 'r'): f'v2{f}', ('a', 'c'): 'v1', ('b', 'r'): f'v2{f}', ('b', 'c'): f'v3{f}',
            ('d', 'r'): 'v0', ('d', 'c'): f'v3{f}'}[(t, end)]

corners = []  # pairs of (L,end) meeting at a corner of face f
def face_corners(f):
    return [(('e0', 'c'), (f'a{f}', 'c')),   # v1
            ((f'a{f}', 'r'), (f'b{f}', 'r')),  # v2f
            ((f'b{f}', 'c'), (f'd{f}', 'c')),  # v3f
            ((f'd{f}', 'r'), ('e0', 'r'))]     # v0

def loops(match):
    adj = {}
    def add(u, w):
        adj.setdefault(u, []).append(w); adj.setdefault(w, []).append(u)
    for cp in copies:
        for (L1, e1), (L2, e2) in face_corners(cp[0]):
            add((L1, e1, cp), (L2, e2, cp))
    for L, (pi, sg) in match.items():
        for (a, b) in pi: add((L, 'r', occ[L][a]), (L, 'r', occ[L][b]))
        for (a, b) in sg: add((L, 'c', occ[L][a]), (L, 'c', occ[L][b]))
    per_v = {}
    seen = set()
    for s in adj:
        if s in seen: continue
        st = [s]; vv = vertex_of(s[0], s[1], s[2][0])
        while st:
            x = st.pop()
            if x in seen: continue
            seen.add(x); st.extend(adj[x])
            assert vertex_of(x[0], x[1], x[2][0]) == vv
        per_v[vv] = per_v.get(vv, 0) + 1
    return sum(per_v.values())

P1, Gp1 = Gp[1]; P3, Gp3 = Gp[3]
signed = F(0); absval = F(0); formula_tot = F(0); nmaps = 0; lvals = set()
for a, pi in enumerate(P3):
    for b, sg in enumerate(P3):
        match = {'e0': (pi, sg)}
        W = F(int(Gp3[a, b].p), int(Gp3[a, b].q))
        for L in links[1:]:
            match[L] = (P1[0], P1[0])
            W *= F(int(Gp1[0, 0].p), int(Gp1[0, 0].q))
        val = contract(match)
        iv = int(round(val)); assert abs(val - iv) < 1e-9
        w = W * iv
        signed += w; absval += abs(w)
        ell = loops(match); lvals.add(ell)
        form = F(2 ** cycles(pi, sg, 6), math.factorial(4) ** 2) * F(2, 4) ** 9 * 2 ** ell
        assert abs(w) == form, (a, b, w, form)
        formula_tot += form; nmaps += 1
print(f"maps={nmaps}; signed sum={signed} (Haar value 1); abs sum={absval}; formula total={formula_tot}; "
      f"total vertex-loop counts seen={sorted(lvals)}")
assert signed == 1
