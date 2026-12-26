# (Cc) for i=1, j=2 in the interacting d=3 model of network.c, with 50 digits instead of double precision.
import random, itertools
from decimal import Decimal as D, getcontext
getcontext().prec = 50
J = 2; N = J+1
def ratio(a, b):
    def I(nu):
        t = D(1)
        for i in range(1, nu+1): t = t*b/2/i
        s = D(0)
        for k in range(1, 60): s += t; t = t*b*b/4/(k*(k+nu))
        return s
    return I(a+1)/I(1)
def inv4(a, b, c, d):
    if (a+b+c+d) % 2: return 0
    lo = max(abs(a-b), abs(c-d)); hi = min(a+b, c+d)
    return (hi-lo)//2+1 if hi >= lo else 0
def tmat(b1, b2, N0, L):
    u1 = [ratio(a, b1)**N0 for a in range(N)]; u2 = [(ratio(a, b2)**N0).sqrt() for a in range(N)]
    site = {}
    for c in range(N):
        for d in range(N):
            site[c, d] = [[inv4(a, b, c, d)*u1[b]*u2[c]*u2[d] for b in range(N)] for a in range(N)]
    st = list(itertools.product(range(N), repeat=L)); T = []
    for C in st:
        row = []
        for E in st:
            X = site[C[0], E[0]]
            for x in range(1, L):
                Y = site[C[x], E[x]]
                X = [[sum(X[i][k]*Y[k][j] for k in range(N)) for j in range(N)] for i in range(N)]
            row.append(sum(X[i][i] for i in range(N)))
        T.append(row)
    return T
def mul(A, B):
    n = len(A); Bt = list(zip(*B)); return [[sum(map(D.__mul__, r, c)) for c in Bt] for r in A]
def data(T, Mmax):
    # traces of T^M and the top eigenvalue (power iteration with Rayleigh quotient)
    n = len(T); v = [D(1)]+[D('0.01')]*(n-1); lam = D(0)
    for _ in range(400):
        w = [sum(map(D.__mul__, r, v)) for r in T]; l2 = sum(map(D.__mul__, v, w))/sum(x*x for x in v)
        s = max(w); v = [x/s for x in w]
        if abs(l2-lam) < D('1e-48')*l2: break
        lam = l2
    Z = [None]; P = T
    for M in range(1, Mmax+1):
        Z.append(sum(P[i][i] for i in range(n)))
        if M < Mmax: P = mul(P, T)
    return Z, l2
def log1p(x): return (1+x).ln() if abs(x) > D('1e-20') else x-x*x/2+x**3/3
def check(b1, b2, N0, L, Mmax):
    A = data(tmat(b1, b2, N0, L), Mmax); B = data(tmat(b1, b2, N0, 2*L), Mmax); worst = None; bad = cnt = 0; small = None
    for N2 in range(1, min(5, Mmax)):
        d = 2*A[0][N2].ln()-B[0][N2].ln(); SE = B[0][N2]/B[1]**N2-1; SN = A[0][N2]/A[1]**N2-1
        for Np in range(N2, Mmax+1):
            lhs = 2*A[0][Np].ln()-B[0][Np].ln(); rhs = D(Np)/N2*(d+SE)+2*SN; cnt += 1
            x = (rhs-lhs)/lhs
            if x < D('-1e-30'): bad += 1
            if worst is None or x < worst: worst = x; small = (N2, Np, lhs)
    return cnt, bad, worst, small
rnd = random.Random(3)
print("the flagged case, b=(0.116,0.067), N0=4, N1=2:", "tests %d violations %d min (rhs-lhs)/lhs %.2e at N2,N2'=%s,%s lhs=%.2e" % ((lambda r: (r[0], r[1], r[2], r[3][0], r[3][1], r[3][2]))(check(D('0.116'), D('0.067'), 4, 2, 18))))
tot = bad = 0; w = None
for _ in range(40):
    b1 = D(repr(round(10**rnd.uniform(-1.7, 0.08), 4))); b2 = D(repr(round(10**rnd.uniform(-1.7, 0.08), 4)))
    r = check(b1, b2, rnd.randint(1, 4), 1, 24); tot += r[0]; bad += r[1]; w = r[2] if w is None else min(w, r[2])
print("random couplings, N1=1: tests %d violations %d min (rhs-lhs)/lhs %.2e" % (tot, bad, w))
