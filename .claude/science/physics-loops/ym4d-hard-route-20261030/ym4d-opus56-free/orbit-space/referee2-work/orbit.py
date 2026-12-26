# Referee test of the complement bound in Theorem 8 (a):  orbit part of -Delta >= 3/16 on functions with mean 0 on the orbits.
# Orbit of the 4-cycle at holonomy angle theta: G/K, G = SU(2)^4, K = U(1).  The induced metric is <xi, N xi>, N = covariant Laplacian.
# On K-invariant vectors of the representation (j1,j2,j3,j4):   -Delta_orbit = sum (N^+)_{ab} T_a T_b   (T hermitian generators; G unimodular).
import math, itertools, cmath
pi = math.pi

def spin(j2):       # j = j2/2 : matrices T1,T2,T3 as dict-free lists (complex)
    d = j2 + 1
    j = j2 / 2
    m = [j - k for k in range(d)]
    Tp = [[0j] * d for _ in range(d)]
    for k in range(d - 1):
        Tp[k][k + 1] = math.sqrt(j * (j + 1) - m[k + 1] * (m[k + 1] + 1)) + 0j
    T3 = [[(m[k] if k == l else 0) + 0j for l in range(d)] for k in range(d)]
    T1 = [[(Tp[k][l] + Tp[l][k].conjugate()) / 2 for l in range(d)] for k in range(d)]
    T2 = [[(Tp[k][l] - Tp[l][k].conjugate()) / 2j for l in range(d)] for k in range(d)]
    return T1, T2, T3, m

def eigH(A):        # hermitian -> real symmetric 2n, cyclic Jacobi, returns sorted eigenvalues (each doubled)
    n = len(A)
    R = [[A[i][k].real for k in range(n)] + [-A[i][k].imag for k in range(n)] for i in range(n)] + \
        [[A[i][k].imag for k in range(n)] + [A[i][k].real for k in range(n)] for i in range(n)]
    n2 = 2 * n
    for sweep in range(50):
        off = sum(R[i][k] ** 2 for i in range(n2) for k in range(i + 1, n2))
        if off < 1e-22:
            break
        for p in range(n2 - 1):
            for q in range(p + 1, n2):
                x = R[p][q]
                if abs(x) < 1e-15:
                    continue
                th = (R[q][q] - R[p][p]) / (2 * x)
                t = (1 if th >= 0 else -1) / (abs(th) + math.sqrt(th * th + 1))
                c = 1 / math.sqrt(t * t + 1)
                s = t * c
                P, Q = R[p], R[q]
                R[p] = [c * a - s * b for a, b in zip(P, Q)]
                R[q] = [s * a + c * b for a, b in zip(P, Q)]
                for r in R:
                    a, b = r[p], r[q]
                    r[p], r[q] = c * a - s * b, s * a + c * b
    return sorted(R[i][i] for i in range(n2))

def greens(theta):
    # links 1->2, 2->3, 3->4, 4->1 ; the holonomy exp(2 theta T_3) sits on link 4 (gauge). Eigenmodes of the twisted cycle.
    # parallel (T3) part: untwisted cycle, pseudo-inverse; perpendicular part: twist 2 theta, momenta (2 theta + 2 pi k)/4 after spreading the twist
    par = [[sum(cmath.exp(1j * 2 * pi * k * (v - w) / 4) / (2 - 2 * math.cos(2 * pi * k / 4)) for k in (1, 2, 3)).real / 4 for w in range(4)] for v in range(4)]
    per = [[sum(cmath.exp(1j * (2 * theta + 2 * pi * k) / 4 * (v - w)) / (2 - 2 * math.cos((2 * theta + 2 * pi * k) / 4)) for k in range(4)) / 4 for w in range(4)] for v in range(4)]
    # N max eigenvalue check
    lam = max([2 - 2 * math.cos((2 * theta + 2 * pi * k) / 4) for k in range(4)] + [4.0])
    return par, per, lam

def lowest(js, theta):
    sp = [spin(j) for j in js]
    dims = [j + 1 for j in js]
    basis = [t for t in itertools.product(*[range(d) for d in dims]) if abs(sum(sp[v][3][t[v]] for v in range(4))) < 1e-9]
    if not basis:
        return None
    ix = {b: i for i, b in enumerate(basis)}
    par, per, lam = greens(theta)
    n = len(basis)
    H = [[0j] * n for _ in range(n)]

    def act(state, v, a):     # T_a at vertex v on a product state -> list of (coef, state)
        out = []
        M = sp[v][a]
        for k in range(dims[v]):
            c = M[k][state[v]]
            if c != 0:
                s = list(state)
                s[v] = k
                out.append((c, tuple(s)))
        return out
    for b in basis:
        for v in range(4):
            for w in range(4):
                terms = [(par[v][w], 2, 2)]
                re, im = per[v][w].real, per[v][w].imag
                terms += [(re, 0, 0), (re, 1, 1), (-im, 0, 1), (im, 1, 0)]
                for c0, a, bb in terms:
                    if c0 == 0:
                        continue
                    for c1, s1 in act(b, w, bb):
                        for c2, s2 in act(s1, v, a):
                            # individual terms may leave T3_total = 0; they cancel in the sum
                            if s2 in ix:
                                H[ix[s2]][ix[b]] += c0 * c1 * c2
    herm = max(abs(H[i][k] - H[k][i].conjugate()) for i in range(n) for k in range(n))
    ev = eigH(H)
    return ev[0], herm, lam

best = (1e9, None, None)
print("lowest orbit eigenvalue for small representations (2j at the four corners), theta/pi = 0.02 .. 0.98; bound of the text 3/16 = 0.1875")
for js in [(1, 1, 0, 0), (1, 0, 1, 0), (2, 0, 0, 0), (1, 1, 1, 1), (2, 1, 1, 0), (2, 1, 0, 1), (1, 2, 0, 1), (2, 2, 0, 0), (2, 0, 2, 0), (2, 2, 2, 2), (3, 1, 0, 0), (2, 1, 2, 1), (3, 1, 1, 1), (4, 0, 0, 0)]:
    r = []
    for x in (0.02, 0.1, 0.25, 0.5, 0.75, 0.9, 0.98):
        e, herm, lam = lowest(js, x * pi)
        r.append(e)
        assert herm < 1e-9 and lam <= 4 + 1e-12
        if e < best[0]:
            best = (e, js, x)
    print("  2j =", js, " ".join("%.4f" % e for e in r))
print("smallest:", best)
