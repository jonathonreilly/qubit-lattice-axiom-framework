# ym4d-crux-fable/exact_checks.py  (row 2127).  Run: python3 -I exact_checks.py
# Exact arithmetic only (integers, fractions).  Criteria C0, C1 and the Lemma W instances.
from fractions import Fraction as Fr
from itertools import permutations, product
import sys

# ---------- quaternions over Fractions: (w,x,y,z) ----------
def qmul(p, q):
    a1,b1,c1,d1 = p; a2,b2,c2,d2 = q
    return (a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2,
            a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2)
def qconj(p): return (p[0],-p[1],-p[2],-p[3])
E = [tuple(Fr(int(i==j)) for j in range(4)) for i in range(4)]

# ---------- sphere moments on S^3 by the monomial formula ----------
def dfact(n):  # (n)!! for odd n >= -1
    r = 1
    while n > 1: r *= n; n -= 2
    return r
def sphere_moment(alpha):  # E prod x_i^alpha_i, uniform on S^3
    if any(a % 2 for a in alpha): return Fr(0)
    n = sum(alpha); num = 1
    for a in alpha: num *= dfact(a-1)
    den = 1
    for j in range(n//2): den *= (4+2*j)
    return Fr(num, den)
def moment_tensor(n):  # dict index tuple -> E x_{a1}..x_{an}
    T = {}
    for idx in product(range(4), repeat=n):
        al = [idx.count(i) for i in range(4)]
        m = sphere_moment(al)
        if m: T[idx] = m
    return T

# ---------- tiny tensor network: tensor = (legs tuple, dict idx->value) ----------
def contract(t1, t2):
    l1, d1 = t1; l2, d2 = t2
    shared = [l for l in l1 if l in l2]
    p1 = [l1.index(l) for l in shared]; p2 = [l2.index(l) for l in shared]
    r1 = [i for i,l in enumerate(l1) if l not in shared]
    r2 = [i for i,l in enumerate(l2) if l not in shared]
    by = {}
    for i2, v2 in d2.items():
        by.setdefault(tuple(i2[p] for p in p2), []).append((tuple(i2[p] for p in r2), v2))
    out = {}
    for i1, v1 in d1.items():
        k = tuple(i1[p] for p in p1)
        if k in by:
            a = tuple(i1[p] for p in r1)
            for b, v2 in by[k]:
                out[a+b] = out.get(a+b, 0) + v1*v2
    out = {k:v for k,v in out.items() if v != 0}
    return (tuple(l1[i] for i in r1)+tuple(l2[i] for i in r2), out)
def contract_all(ts):
    ts = list(ts)
    while len(ts) > 1:
        # pick the pair sharing most legs
        best = None
        for i in range(len(ts)):
            for j in range(i+1, len(ts)):
                s = len(set(ts[i][0]) & set(ts[j][0]))
                if s and (best is None or s > best[0]): best = (s, i, j)
        if best is None: best = (0, 0, 1)
        _, i, j = best
        t = contract(ts[i], ts[j])
        ts = [x for k,x in enumerate(ts) if k not in (i,j)] + [t]
    legs, d = ts[0]
    assert legs == ()
    return d.get((), Fr(0))

ok = True
def check(name, got, want):
    global ok
    good = (got == want)
    ok = ok and good
    print(('PASS ' if good else 'FAIL ') + name + ': got ' + str(got) + ', want ' + str(want))

# ---------- C0 (i): moments ----------
check('C0 second moment of one S^3 coordinate', sphere_moment([2,0,0,0]), Fr(1,4))
check('C0 tenth moment', sphere_moment([10,0,0,0]), Fr(21,512))
# the same two by the integration-by-parts recurrence M_2j/M_(2j-2) = (2j-1)/(2j+2)
m = Fr(1); rec = {}
for j in range(1,6):
    m *= Fr(2*j-1, 2*j+2); rec[2*j] = m
check('C0 recurrence second moment', rec[2], Fr(1,4))
check('C0 recurrence tenth moment', rec[10], Fr(21,512))

# ---------- C0 (ii): one fundamental cube boundary ----------
# plaquette at site s in plane (mu,nu): U(s,mu) U(s+mu,nu) U(s+nu,mu)^-1 U(s,nu)^-1 ; chi_1 = 2 Re
faceT = {}
for a,b,c,d in product(range(4), repeat=4):
    v = qmul(qmul(E[a],E[b]), qmul(qconj(E[c]), qconj(E[d])))[0]
    if v: faceT[(a,b,c,d)] = 2*v
def add(s, mu):
    t = list(s); t[mu] += 1; return tuple(t)
def cube_faces(dirs):
    faces = []
    for i in range(3):
        for j in range(i+1,3):
            mu, nu = dirs[i], dirs[j]; k = dirs[3-i-j]
            for off in (0,1):
                s = [0,0,0,0]; s[k] = off; s = tuple(s)
                faces.append(((s,mu),(add(s,mu),nu),(add(s,nu),mu),(s,nu)))
    return faces
def surface_integral(faces):
    cnt = {}
    for f in faces:
        for l in f: cnt[l] = cnt.get(l,0)+1
    ts = []
    for n,f in enumerate(faces):
        ts.append((tuple((l,n) for l in f), dict(faceT)))
    for l,c in cnt.items():
        legs = tuple((l,n) for n,f in enumerate(faces) if l in f)
        ts.append((legs, moment_tensor(c)))
    return contract_all(ts)
cube = cube_faces((0,1,2))
Ic = surface_integral(cube)
check('C0 Haar integral of six fundamental characters on a cube boundary', Ic, Fr(1,16))
print('     so the cube activity is b_1^6/16 = (2 r_1)^6/16 = 4 r_1^6')
# two cubes sharing a face, shared face removed: ten-face shell, sphere: 2^chi / 2^F ... value 2^(2-10)*2^? check 2^chi*2^-F*... = 4/1024*... use direct
shell = [f for f in cube_faces((0,1,2)) if not all(l[0][2]==1 or (l[0][2]==0 and l[1]==2) for l in f)]
# build shell explicitly: cube at z in [0,1] and cube at z in [1,2], drop the two copies of the face z=1
def shift(f, mu):
    return tuple((add(l[0],mu), l[1]) for l in f)
c1 = cube_faces((0,1,2)); c2 = [shift(f,2) for f in c1]
common = [f for f in c1 if f in c2]
shell = [f for f in c1 if f not in common] + [f for f in c2 if f not in common]
assert len(common) == 1 and len(shell) == 10
check('ten-face shell (sphere): integral 2^chi/2^F = 4/2^10', surface_integral(shell), Fr(4, 2**10))

# ---------- C0 (iii): cycle norms and three adjoint characters ----------
def cycle_norm(j):
    ts = []
    two_delta = {(a,a): Fr(2) for a in range(4)}
    for i in range(j):
        ts.append(((('v',i,'r'), ('v',(i+1)%j,'l')), dict(two_delta)))
        ts.append(((('v',i,'l'), ('v',i,'r')), moment_tensor(2)))
    return contract_all(ts)
check('C0 cycle norm J_4', cycle_norm(4), Fr(1,4))
check('C0 cycle norm J_6', cycle_norm(6), Fr(1,16))
# chi_2 = 4u^2 - 1 ; Int chi_2^3 = 64 M6 - 48 M4 + 12 M2 - 1
M2, M4, M6 = sphere_moment([2,0,0,0]), sphere_moment([4,0,0,0]), sphere_moment([6,0,0,0])
check('C0 three adjoint characters at one point', 64*M6 - 48*M4 + 12*M2 - 1, Fr(1))

if not ok:
    print('C0 FAILED: stop'); sys.exit(1)

# ---------- C1: K_{3,3}, all labels adjoint ----------
def sgn(p):
    s = 1
    for i in range(3):
        for j in range(i+1,3):
            if p[i] > p[j]: s = -s
    return s
P3 = list(permutations(range(3)))
# signed permutation rotation: (perm, signs) with det +1 ; R[a][b] = signs[a] if b == perm[a]
ROT = []
for p in P3:
    for s in product((1,-1), repeat=3):
        if sgn(p)*s[0]*s[1]*s[2] == 1: ROT.append((p,s))
assert len(ROT) == 24
IDR = ((0,1,2),(1,1,1))
def Fval(R):  # R[v][w] in ROT.  F = sum_a prod_v eps(a_v.) prod_w eps(b_.w) prod R[a_vw,b_vw]
    tot = 0
    for r0 in P3:
        for r1 in P3:
            for r2 in P3:
                rows = (r0,r1,r2); val = sgn(r0)*sgn(r1)*sgn(r2)
                for w in range(3):
                    col = []
                    for v in range(3):
                        p,s = R[v][w]; a = rows[v][w]
                        col.append(p[a]); val *= s[a]
                    if len(set(col)) < 3: val = 0; break
                    val *= sgn(col)
                tot += val
    return tot
flat = Fval([[IDR]*3]*3)
# normalisation of the epsilon formula on a known value: two vertices, three parallel adjoint edges:
# Int chi_2^3 = <eps,eps>^2/36 = 1
epsnorm = sum(sgn(p)**2 for p in P3)
check('C0 epsilon formula on three parallel adjoint edges', Fr(epsnorm*epsnorm, 36), Fr(1))
# deterministic search for a twisted configuration
import random
rng = random.Random(2127)
best = (0, None)
for trial in range(60):
    R = [[rng.choice(ROT) for w in range(3)] for v in range(3)]
    cur = abs(Fval(R)); improved = True
    while improved:
        improved = False
        for v in range(3):
            for w in range(3):
                keep = R[v][w]
                for cand in ROT:
                    R[v][w] = cand; f = abs(Fval(R))
                    if f > cur: cur = f; keep = cand; improved = True
                R[v][w] = keep
    if cur > best[0]: best = (cur, [row[:] for row in R])
Ftw = Fval(best[1])
print('C1 K_(3,3) adjoint: F(flat) =', flat, '; F(twisted) =', Ftw)
print('   twisted rotations (perm, signs) per edge:', best[1])
I_flat = Fr(flat*flat, 6**6); I_tw = Fr(Ftw*Ftw, 6**6)   # B_e = A_e^{-1}
print('C1 exact integrals: flat', I_flat, ' twisted (B = A^-1)', I_tw)
print('C1 verdict:', 'statement FALSE at graph level for adjoint labels' if abs(I_tw) > I_flat else 'no violation found')

# ---------- Lemma W instances: fundamental strands, flat exterior maximises ----------
def qnormed(t, n): return tuple(Fr(x, n) for x in t)
UQ = [qnormed((1,2,2,4),5), qnormed((2,3,6,0),7), qnormed((1,4,8,0),9), qnormed((2,4,5,6),9),
      qnormed((0,3,4,0),5), qnormed((6,2,3,0),7), qnormed((4,4,7,0),9), qnormed((1,0,0,0),1),
      qnormed((2,-1,4,-2),5), qnormed((-3,6,0,2),7)]
for q in UQ: assert sum(x*x for x in q) == 1
def rotmat(a, b):  # x -> a x b^-1, 4x4 rational orthogonal
    M = {}
    for j in range(4):
        col = qmul(qmul(a, E[j]), qconj(b))
        for i in range(4):
            if col[i]: M[(i,j)] = 2*col[i]      # factor 2: chi_1 = 2 <x, R y>
    return M
def strand_integral(edges, rots):  # edges: list of (v, w) strands ; rots: list of matrices dict
    deg = {}
    ts = []
    for n,(v,w) in enumerate(edges):
        ts.append(((('s',n,'v'),('s',n,'w')), rots[n]))
        deg.setdefault(('V',v), []).append(('s',n,'v')); deg.setdefault(('W',w), []).append(('s',n,'w'))
    for key, legs in deg.items():
        ts.append((tuple(legs), moment_tensor(len(legs))))
    return contract_all(ts)
ID = rotmat(E[0], E[0])
tests = {
 'K_(2,2) with every edge doubled': [(v,w) for v in range(2) for w in range(2) for _ in range(2)],
 'K_(2,4)': [(v,w) for v in range(2) for w in range(4)],
 'six-cycle with one chord pair doubled': [(0,0),(1,0),(1,1),(2,1),(2,2),(0,2),(0,1),(0,1)],
}
for name, edges in tests.items():
    fl = strand_integral(edges, [ID]*len(edges))
    worst = Fr(0)
    for t in range(6):
        rots = [rotmat(UQ[(3*n+t) % len(UQ)], UQ[(7*n+2*t+1) % len(UQ)]) for n in range(len(edges))]
        tw = strand_integral(edges, rots)
        worst = max(worst, abs(tw))
        if abs(tw) > fl: ok = False
    print(('PASS ' if worst <= fl else 'FAIL ') + 'Lemma W instance, ' + name + ': flat', fl, ', largest |twisted| of 6:', worst)
print('ALL EXACT CHECKS PASSED' if ok else 'SOME CHECK FAILED')
