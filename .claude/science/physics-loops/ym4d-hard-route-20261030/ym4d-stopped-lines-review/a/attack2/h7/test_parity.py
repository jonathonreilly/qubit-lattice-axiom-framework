# Test P (task H7): exact rational check of the power count behind Lemma 4 of TWO_CUTOFFS.
# SU(2), d = 4.  A smooth coarse potential near the anchor o = 0, seen on the fine lattice, s = 1/L:
#   U_mu(link with midpoint m) = exp( s c_mu + s^2 d_mu,nu m_nu + s^3 q_mu,nu,rho m_nu m_rho + s^4 k_mu,nu,rho,sig m m m )
# (su(2) = purely imaginary quaternions, all coefficients random small integers, exact fractions).
# E = sum_k c_k prod_j (1/2 tr loop_kj), a random gauge invariant local function, with coefficients c_k chosen so that
#   E(1) = 0   and   the affine Hessian  sum_k c_k sum_j Area_kj (x) Area_kj  = 0  (21 linear conditions).
# Claim to test: orders s^0..s^4 of E vanish, order s^5 does not, and E + E o theta (theta = x -> -x about the anchor)
# has order s^5 = 0 exactly and order s^6 != 0.  Control: a reflection of ONE axis does not kill order s^5.
import random, sys
from fractions import Fraction as Fr
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
NMAX = 7; D = 4
def qmul(a, b):
    return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
            a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
Z = (Fr(0),)*4
def smul(A, B):                     # truncated series of quaternions
    out = [[Fr(0)]*4 for _ in range(NMAX+1)]
    for i, a in enumerate(A):
        if not any(a): continue
        for j in range(NMAX+1-i):
            b = B[j]
            if not any(b): continue
            p = qmul(a, b)
            for k in range(4): out[i+j][k] += p[k]
    return [tuple(x) for x in out]
ONE = [(Fr(1), Fr(0), Fr(0), Fr(0))] + [Z]*NMAX
def sexp(u):
    res = ONE; term = ONE
    for n in range(1, NMAX+1):
        term = [tuple(x/n for x in t) for t in smul(term, u)]
        res = [tuple(x+y for x, y in zip(a, b)) for a, b in zip(res, term)]
    return res
def conj(A): return [(a[0], -a[1], -a[2], -a[3]) for a in A]
R = lambda: [Fr(random.randint(-3, 3)) for _ in range(3)]
c = [R() for _ in range(D)]
d = [[R() for _ in range(D)] for _ in range(D)]
q = [[[R() for _ in range(D)] for _ in range(D)] for _ in range(D)]
k3 = [[[[R() for _ in range(D)] for _ in range(D)] for _ in range(D)] for _ in range(D)]
def field(mu, m):                   # Lie algebra valued series at midpoint m
    v1 = c[mu]
    v2 = [sum(d[mu][n][a]*m[n] for n in range(D)) for a in range(3)]
    v3 = [sum(q[mu][n][r][a]*m[n]*m[r] for n in range(D) for r in range(D)) for a in range(3)]
    v4 = [sum(k3[mu][n][r][t][a]*m[n]*m[r]*m[t] for n in range(D) for r in range(D) for t in range(D)) for a in range(3)]
    ser = [Z]*(NMAX+1)
    for o, v in ((1, v1), (2, v2), (3, v3), (4, v4)): ser[o] = (Fr(0),)+tuple(v)
    return ser
cache = {}
def link(x, mu, mode):
    """link variable U(x -> x+mu) of the transformed field. mode: 'id', 'inv' (x->-x), 'ref' (x_0 -> -x_0)."""
    key = (x, mu, mode)
    if key in cache: return cache[key]
    if mode == 'id':
        m = [Fr(x[n]) + (Fr(1, 2) if n == mu else 0) for n in range(D)]
        r = sexp(field(mu, m))
    elif mode == 'inv':             # image link runs from -x to -x-mu : inverse of the link (-x-mu, mu)
        y = tuple(-x[n] - (1 if n == mu else 0) for n in range(D))
        r = conj(link(y, mu, 'id'))
    else:
        if mu == 0:
            y = tuple((-x[0]-1) if n == 0 else x[n] for n in range(D)); r = conj(link(y, mu, 'id'))
        else:
            y = tuple(-x[0] if n == 0 else x[n] for n in range(D)); r = link(y, mu, 'id')
    cache[key] = r
    return r
def random_loop(size):
    # random closed walk: a random list of steps plus their inverses in random order, start near the anchor
    st = [random.choice([(m, s) for m in range(D) for s in (1, -1)]) for _ in range(size)]
    back = [(m, -s) for m, s in st]; w = st+back; random.shuffle(w)
    x = tuple(random.randint(-1, 1) for _ in range(D))
    return x, w
def area(loop):                     # signed areas, ordered pairs mu<nu, exact (closed walk): 1/2 oint x_mu dx_nu - x_nu dx_mu
    x, w = loop; x = [Fr(a) for a in x]; A = {}
    for (m, s) in w:
        for n in range(D):
            if n != m:
                # segment dx_m = s at constant x_n : contributes to pair (n,m) +1/2 x_n s, to (m,n) -1/2 x_n s
                p, sg = ((n, m), 1) if n < m else ((m, n), -1)
                A[p] = A.get(p, Fr(0)) + Fr(sg, 2)*x[n]*s
        x[m] += s
    return [A.get((i, j), Fr(0)) for i in range(D) for j in range(i+1, D)]
def wloop(loop, mode):
    x, w = loop; P = ONE
    for (m, s) in w:
        if s == 1:
            P = smul(P, link(x, m, mode)); x = tuple(x[n]+(1 if n == m else 0) for n in range(D))
        else:
            x = tuple(x[n]-(1 if n == m else 0) for n in range(D)); P = smul(P, conj(link(x, m, mode)))
    return [a[0] for a in P]        # 1/2 tr = real part
def pmul(a, b):
    o = [Fr(0)]*(NMAX+1)
    for i in range(NMAX+1):
        for j in range(NMAX+1-i): o[i+j] += a[i]*b[j]
    return o
terms = []
while len(terms) < 30:
    ls = [random_loop(random.choice([2, 3, 4, 5])) for _ in range(random.choice([1, 1, 2]))]
    if all(any(area(l)) for l in ls): terms.append(ls)
rows = []                           # conditions on c_k
rows.append([Fr(1)]*len(terms))
for i in range(6):
    for j in range(i, 6):
        rows.append([sum(area(l)[i]*area(l)[j] for l in ls) for ls in terms])
# null space by exact elimination
M = [r[:] for r in rows]; n = len(terms); piv = []; r0 = 0
for col in range(n):
    p = next((i for i in range(r0, len(M)) if M[i][col] != 0), None)
    if p is None: continue
    M[r0], M[p] = M[p], M[r0]; pv = M[r0][col]; M[r0] = [x/pv for x in M[r0]]
    for i in range(len(M)):
        if i != r0 and M[i][col] != 0:
            f = M[i][col]; M[i] = [a-f*b for a, b in zip(M[i], M[r0])]
    piv.append(col); r0 += 1
free = [j for j in range(n) if j not in piv]
coef = [Fr(0)]*n
for j in free: coef[j] = Fr(random.randint(-2, 2) or 1)
for i, col in enumerate(piv): coef[col] = -sum(M[i][j]*coef[j] for j in free)
assert all(sum(r[k]*coef[k] for k in range(n)) == 0 for r in rows) and any(coef)
print("terms", n, "conditions of rank", len(piv), "free", len(free))
def E(mode, cf=coef):
    tot = [Fr(0)]*(NMAX+1)
    for ck, ls in zip(cf, terms):
        if ck == 0: continue
        v = [Fr(1)]+[Fr(0)]*NMAX
        for l in ls: v = pmul(v, wloop(l, mode))
        tot = [a+ck*b for a, b in zip(tot, v)]
    return tot
e = E('id'); ei = E('inv'); er = E('ref')
f = lambda v: "  ".join("%.6g" % float(x) for x in v)
print("order            0 .. 7")
print("E              :", f(e))
print("E o inversion  :", f(ei))
print("E + E o inv    :", f([a+b for a, b in zip(e, ei)]))
print("E + E o refl_0 :", f([a+b for a, b in zip(e, er)]))
ok = all(x == 0 for x in e[:5]) and e[5] != 0 and e[5]+ei[5] == 0 and e[6]+ei[6] != 0
print("exact: orders 0-4 vanish:", all(x == 0 for x in e[:5]), "| order 5 nonzero:", e[5] != 0,
      "| order 5 of the average exactly 0:", e[5]+ei[5] == 0, "| order 6 of the average nonzero:", e[6]+ei[6] != 0)
# without the Hessian condition, only E(1) = 0: order 4 must appear (shows the test can fail)
cf2 = [Fr(random.randint(-3, 3)) for _ in terms]; cf2[0] -= sum(cf2)
e2 = E('id', cf2)
print("control, only E(1)=0:", f(e2))
print("PASS" if ok else "FAIL")
