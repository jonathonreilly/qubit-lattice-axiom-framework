#!/usr/bin/env python3
"""refC: finite-dimensional tests of (D1), (D2), (D3) and of the operator inequality in Lemma 2."""
import random, cmath, math
random.seed(12)
def mat(n, m, s=1.0): return [[complex(random.gauss(0, s), random.gauss(0, s)) for _ in range(m)] for _ in range(n)]
def mul(A, B):
    Bt = list(zip(*B)); return [[sum(a*b for a, b in zip(r, c)) for c in Bt] for r in A]
def adj(A): return [[A[i][j].conjugate() for i in range(len(A))] for j in range(len(A[0]))]
def add(A, B, c=1): return [[a+c*b for a, b in zip(r, s)] for r, s in zip(A, B)]
def scal(A, c): return [[c*a for a in r] for r in A]
def eye(n): return [[1.0+0j if i == j else 0j for j in range(n)] for i in range(n)]
def inv(A):
    n = len(A); M = [list(map(complex, A[i]))+eye(n)[i] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        d = M[i][i]; M[i] = [x/d for x in M[i]]
        for k in range(n):
            if k != i:
                f = M[k][i]; M[k] = [x-f*y for x, y in zip(M[k], M[i])]
    return [r[n:] for r in M]
def vec(A, v): return [sum(a*b for a, b in zip(r, v)) for r in A]
def ip(u, v): return sum(a.conjugate()*b for a, b in zip(u, v))
def nrm(v): return math.sqrt(sum(abs(a)**2 for a in v))
def kron(A, B): return [[a*b for a in ra for b in rb] for ra in A for rb in B]
def bump(n, a):
    ts = [a*(-1+2*(k+0.5)/n) for k in range(n)]; w = [math.exp(-1/(a*a-t*t)) for t in ts]; s = sum(w)
    return ts, [x/s for x in w]
def build(F, E, tau, a, nq=16):
    n = len(E); ts, w = bump(nq, a); Lam = scal(eye(n), tau); Ft = []
    for t, wt in zip(ts, w):
        U = [cmath.exp(1j*t*e) for e in E]; row = []
        for G in F:
            H = [[U[i]*G[i][j]*U[j].conjugate() for j in range(n)] for i in range(n)]
            row.append(H); Lam = add(Lam, scal(mul(adj(H), H), wt))
        Ft.append(row)
    return ts, w, Ft, Lam, inv(Lam)
def opnorm(A, it=300):
    v = [complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in A[0]]
    M = mul(adj(A), A); l = 0
    for _ in range(it):
        v = vec(M, v); l = nrm(v); v = [x/l for x in v] if l > 0 else v
        if l == 0: return 0.0
    return math.sqrt(l)
m1 = m2 = 0.0
for trial in range(300):
    n = random.choice([2, 3, 5, 6]); nF = random.choice([1, 2, 3]); tau = 10**random.uniform(-3, 2); a = random.uniform(.05, 1.5)
    E = [0.0]+[random.expovariate(.5) for _ in range(n-1)]
    F = [mat(n, n, 10**random.uniform(-1, 1)) for _ in range(nF)]
    ts, w, Ft, Lam, B = build(F, E, tau, a)
    u = [[complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(n)] for _ in range(nF)]
    s = [0j]*n
    for G, ul in zip(F, u): s = [x+y for x, y in zip(s, vec(adj(G), ul))]
    g = [sum(wt*cmath.exp(1j*t*E[i]) for t, wt in zip(ts, w))*s[i] for i in range(n)]
    lhs = nrm([tau*x for x in vec(B, g)]); rhs = math.sqrt(tau)/2*math.sqrt(sum(nrm(x)**2 for x in u)); m1 = max(m1, lhs/rhs)
    Om = [1.0+0j]+[0j]*(n-1)
    dOm = 1-tau*ip(Om, vec(B, Om)).real; m2 = max(m2, dOm/(sum(nrm(vec(G, Om))**2 for G in F)/tau))
print("(D1) max of ||(1-D)g|| / ((sqrt(tau)/2)(sum||u||^2)^(1/2)) over 300 random cases: %.6f  (must be <= 1)" % m1)
print("(D2) max of <Om,D Om> / ((1/tau) sum||F Om||^2): %.6f  (must be <= 1)" % m2)
# (D3): F = f x 1, F' = 1 x f' with H = h x 1 + 1 x h' -> D, D' commute
mx = 0
for trial in range(20):
    e1 = [0.0]+[random.expovariate(1) for _ in range(2)]; e2 = [0.0]+[random.expovariate(1)]
    E = [x+y for x in e1 for y in e2]
    F = [kron(mat(3, 3), eye(2)) for _ in range(2)]; G = [kron(eye(3), mat(2, 2)) for _ in range(2)]
    B = build(F, E, .1, .7)[4]; C = build(G, E, .3, .4)[4]
    mx = max(mx, opnorm(add(mul(B, C), mul(C, B), -1), 60))
print("(D3) max ||[B,B']|| for commuting columns: %.2e" % mx)
# Lemma 2: G>=0, A_k commuting sites 0<=A<=1, B_k=i[G,A_k] commuting across sites => sum <B_k>^2 <= 4 b <G>
def herm(n, s=1.0):
    M = mat(n, n, s); return scal(add(M, adj(M)), .5)
def eigmin(M):
    # smallest eigenvalue by power iteration on c - M
    n = len(M); c = sum(abs(x) for r in M for x in r); N = add(scal(eye(n), c), M, -1)
    v = [complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(n)]
    for _ in range(4000):
        v = vec(N, v); l = nrm(v); v = [x/l for x in v]
    return ip(v, vec(M, v)).real, v
worst = 0; worst2 = 0
for trial in range(60):
    d = random.choice([2, 3]); K = 3 if d == 2 else 2; n = d**K
    def site(M, k):
        R = [[1.0+0j]]
        for q in range(K): R = kron(R, M if q == k else eye(d))
        return R
    G = [[0j]*n for _ in range(n)]
    for k in range(K): G = add(G, site(herm(d, 1.0), k))
    As = []
    for k in range(K):
        M = mat(d, d); P = mul(M, inv(add(mul(adj(M), M), scal(eye(d), random.uniform(.01, 2))))); P = mul(P, adj(M)); As.append(site(P, k))
    lo, v0 = eigmin(G); G = add(G, scal(eye(n), -lo+1e-9))
    Bs = [scal(add(mul(G, A), mul(A, G), -1), 1j) for A in As]; b = max(opnorm(B) for B in Bs)
    for r in range(20):
        eps = 10**random.uniform(-3, 1)
        v = [x+eps*complex(random.gauss(0, 1), random.gauss(0, 1)) for x in v0]; l = nrm(v); v = [x/l for x in v]
        q = sum(ip(v, vec(B, v)).real**2 for B in Bs)/(4*b*ip(v, vec(G, v)).real); worst = max(worst, q)
print("(L2) max of sum<B_k>^2/(4 b <G>) over 1200 random states: %.4f  (must be <= 1)" % worst)
