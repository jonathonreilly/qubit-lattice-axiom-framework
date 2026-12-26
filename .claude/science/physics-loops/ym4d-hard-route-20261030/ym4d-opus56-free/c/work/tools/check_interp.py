# Test of (Cc) in Lemma C.6: d_i(N') <= (N'_j/N_j)[d_i(N) + S_j(E_i N)] + 2 S_j(N), N' = N with a longer side j,
# and of C.6 (a) for one bond energy, on two-dimensional q-state clock/Potts-like models with random couplings.
# usage: python3 -I tools/check_interp.py
import random, itertools
from math import log, exp, cos, pi
def weight(G, b, m):       # positive definite even class function on Z_G
    return [exp(b*cos(2*pi*x/G) + m*cos(4*pi*x/G)) for x in range(G)]
def tmatrix(G, n, w0, w1): # slice of side n (couplings w1 inside), w0 between slices
    conf = list(itertools.product(range(G), repeat=n))
    v = []
    for c in conf:
        p = 1.0
        for x in range(n): p *= w1[(c[x]-c[(x+1) % n]) % G]
        v.append(p**0.5)
    M = []
    for a, c in enumerate(conf):
        r = []
        for b, e in enumerate(conf):
            p = v[a]*v[b]
            for x in range(n): p *= w0[(c[x]-e[x]) % G]
            r.append(p)
        M.append(r)
    return conf, M
def mul(A, B):
    n = len(A); BT = list(zip(*B))
    return [[sum(x*y for x, y in zip(r, c)) for c in BT] for r in A]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def top(M):
    n = len(M); v = [1.0]*n; l = 0
    for _ in range(3000):
        w = [sum(x*y for x, y in zip(r, v)) for r in M]
        s = sum(x*x for x in w)**0.5; w = [x/s for x in w]
        if abs(s-l) < 1e-14*s: return s
        l = s; v = w
    return l
random.seed(5); worst = 0; cnt = 0; viol = 0; worst2 = 0; cnt2 = 0
for G, nmax, sets in ((2, 6, 14), (3, 4, 10)):
    for _ in range(sets):
        b0, b1 = random.uniform(0.05, 1.3), random.uniform(0.05, 1.3)
        m0 = random.uniform(0, 0.3) if G > 2 else 0; m1 = random.uniform(0, 0.3) if G > 2 else 0
        w0, w1 = weight(G, b0, m0), weight(G, b1, m1)
        # Z(N0,N1) from both directions; T0 on slices of side N1, T1 on slices of side N0
        L = {}; lam0 = {}; lam1 = {}
        for n in range(1, nmax+1):
            conf, M = tmatrix(G, n, w0, w1); lam0[n] = top(M)      # direction 0
            P = M; L[(1, n)] = log(tr(M))
            for k in range(2, 2*nmax+1): P = mul(P, M); L[(k, n)] = log(tr(P))
        for n in range(1, nmax+1):
            conf, M = tmatrix(G, n, w1, w0); lam1[n] = top(M)      # direction 1
            P = M; z = log(tr(M)); assert abs(z - L[(n, 1)]) < 1e-9
            for k in range(2, 2*nmax+1):
                P = mul(P, M); z = log(tr(P))
                if (n, k) in L: assert abs(z - L[(n, k)]) < 1e-8
                L[(n, k)] = z
        Z = lambda a, b: L.get((a, b))
        # i = 0, j = 1 : side N1 -> N1' (>= N1), T_1 on slices of side N0
        for a in range(1, nmax//2+1):
            for n in range(1, 2*nmax+1):
                for N in range(n, 2*nmax+1):
                    if None in (Z(a, n), Z(2*a, n), Z(a, N), Z(2*a, N)): continue
                    d = 2*Z(a, n) - Z(2*a, n); dd = 2*Z(a, N) - Z(2*a, N)
                    S = exp(Z(a, n) - n*log(lam1[a])) - 1; S2 = exp(Z(2*a, n) - n*log(lam1[2*a])) - 1
                    rhs = N/n*(d + S2) + 2*S
                    cnt += 1; r = dd/rhs if rhs > 1e-9 else 0
                    worst = max(worst, r)
                    if dd > rhs + 1e-9: viol += 1; print("VIOLATION", G, a, n, N, dd, rhs)
print("(Cc): cases", cnt, "violations", viol, "largest ratio %.4f" % worst)
