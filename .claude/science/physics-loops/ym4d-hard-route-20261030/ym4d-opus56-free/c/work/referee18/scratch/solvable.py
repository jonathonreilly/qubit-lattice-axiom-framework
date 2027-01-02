# SU(2), only beta_01=a and beta_23=b non-zero (d=4); d=3: only beta_01=a, side n3:=1, b=0.
# log Z = n2 n3 l_a(n0 n1) + n0 n1 l_b(n2 n3); twist: r_j -> (-1)^{2j} r_j once per transverse point.
import random
from decimal import Decimal as D, getcontext
getcontext().prec = 50
getcontext().Emin = -10**17; getcontext().Emax = 10**17
ONE = D(1)
def log1p(x):
    if abs(x) < D('1e-12'):
        return x - x*x/2 + x**3/3 - x**4/4 + x**5/5
    return (ONE+x).ln()
def expm1(x):
    if abs(x) < D('1e-12'):
        return x + x*x/2 + x**3/6 + x**4/24
    return x.exp()-1
def ratios(beta, J=14):
    if beta == 0: return []
    b = D(beta)/2
    I = []
    for nu in range(1, J+1):
        t = b**nu
        for i in range(1, nu+1): t /= i
        s = D(0); k = 0
        while t > D('1e-60')*(s+D('1e-300')):
            s += t; k += 1; t = t*b*b/(k*(k+nu))
        I.append(s)
    return [x/I[0] for x in I[1:]]            # r_{1/2}, r_1, ...
class Model:
    def __init__(s, a, b):
        s.ra = ratios(a); s.rb = ratios(b); s.c = {}
    def sa(s, A, tw=False):
        key = (0, A, tw)
        if key not in s.c:
            s.c[key] = sum(((-1)**(j+1) if tw else 1)*r**A for j, r in enumerate(s.ra)) if s.ra else D(0)
        return s.c[key]
    def sb(s, A):
        key = (1, A)
        if key not in s.c: s.c[key] = sum(r**A for r in s.rb) if s.rb else D(0)
        return s.c[key]
    def dd(s, f, A):                           # 2 l(A) - l(2A) = log[(1+s)^2/(1+s2)]
        x, y = f(A), f(2*A)
        return log1p((2*x + x*x - y)/(1+y))
    def d(s, i, n):
        if i < 2: return n[2]*n[3]*s.dd(s.sa, n[0]*n[1])
        return n[0]*n[1]*s.dd(s.sb, n[2]*n[3])
    def S(s, i, n):
        if i < 2: return expm1(n[2]*n[3]*log1p(s.sa(n[0]*n[1])))
        return expm1(n[0]*n[1]*log1p(s.sb(n[2]*n[3])))
    def g(s, n):
        x, y = s.sa(n[0]*n[1]), s.sa(n[0]*n[1], True)
        return n[2]*n[3]*log1p((x-y)/(1+y))
    def o(s, n): return -expm1(-s.g(n))/2
def run(dim, seed, trials):
    rnd = random.Random(seed)
    dirs = range(4) if dim == 4 else range(3)
    worst = {}; ctrl = {}; eq = []
    def ck(name, lhs, rhs, info, tab=worst):
        r = float(lhs/rhs) if rhs > 0 else (0.0 if lhs <= 0 else float('inf'))
        t = tab.setdefault(name, [0, 0, -1.0, None]); t[0] += 1
        if lhs > rhs:
            ex = lhs/rhs-1 if rhs > 0 else D('Infinity')
            if ex > D('1e-40'): t[1] += 1
            elif tab is worst: eq.append((name, ex))
        if r > t[2]: t[2] = r; t[3] = info
    used = 0
    while used < trials:
        a = 10**rnd.uniform(-3, 0.5); b = 10**rnd.uniform(-3, 0.5) if dim == 4 else 0
        n = [rnd.randint(1, 3) for _ in range(4)]
        if dim == 3: n[3] = 1
        M = Model(a, b)
        def box(i, f):                         # side n_i, f*n_j elsewhere
            return [n[j] if (j == i or j >= dim) else f*n[j] for j in range(4)]
        eps = max(M.d(i, box(i, 2)) for i in dirs)
        if eps > D('0.01'): continue
        used += 1
        q = 50*eps; Q = lambda p: q**(2**p)
        k, m = rnd.randint(1, 4), rnd.randint(1, 4); P = k+m
        def B(p, pp): return [2**k*n[0], 2**m*n[1], 2**p*n[2], (2**pp*n[3] if dim == 4 else 1)]
        info = (round(a,4), round(float(b),4), tuple(n[:dim]), k, m)
        X = Q(P-1); lo, hi = min(k, m), max(k, m)
        def y(p): return max(M.d(2, B(p, p+1)), M.d(3, B(p+1, p))) if dim == 4 else M.d(2, B(p, p))
        # C.3 (b), with the roles of 0,1 exchanged when k > m
        for p in range(hi-1, P+3):
            c = D('.02') if p == hi-1 else D('.001') if p == hi else D('3e-6')
            ck("C.3(b)", y(p), c*Q(p), info+(p,))
        # C.3 (c)
        if m >= max(1, k-1):
            for p in range(m+1, P+3):
                c = D('.0041') if m >= k else D('.0201')
                ck("C.3(c)", M.d(1, B(p, p)), c*4**(p-m-1)*Q(m), info+(p,))
        for p in range(hi, P+2): ck("C.4", M.o(B(p, p)), D('.01')*X, info+(p,))
        if k == m: ck("(Ce)", M.o(B(P+2, P+2)), D('.036')*X, info)
        for p in range(1, P+3):
            G = lambda s, t: M.g(B(s, t))
            if y(p-1) <= D('.01'):
                if dim == 4:
                    ck("(Cg)", G(p+1, p+1), 9*G(p, p)+D('5.006')*y(p-1), info+(p,))
                    ck("(Cg) with 9->3.9", G(p+1, p+1), D('3.9')*G(p, p)+D('5.006')*y(p-1), info+(p,), ctrl)
                else:
                    ck("(Cg)", G(p+1, p+1), 3*G(p, p)+y(p-1), info+(p,))
                    ck("(Cg) with 3->1.9", G(p+1, p+1), D('1.9')*G(p, p)+y(p-1), info+(p,), ctrl)
        # (Ch), (Cc) for arbitrary integer sides
        for _ in range(6):
            N = [rnd.randint(1, 9) for _ in range(4)]
            if dim == 3: N[3] = 1
            i = rnd.choice([2, 3]) if dim == 4 else 2
            M1 = N[i]; M2 = rnd.randint(2*M1, 9*M1)
            N2 = N[:]; N2[i] = 2*M1; N3 = N[:]; N3[i] = M2
            f = D(M2)/M1 - 1
            ck("(Ch)", M.g(N3), f*(M.g(N2)+log1p(M.S(i, N))), info+(tuple(N), i, M2))
            ck("(Ch) with half the factor", M.g(N3), f/2*(M.g(N2)+log1p(M.S(i, N))), info+(tuple(N), i, M2), ctrl)
            i, j = rnd.sample(list(dirs), 2)
            N1 = N[:]; N1[j] = rnd.randint(N[j], 9*N[j]); EN = N[:]; EN[i] *= 2
            ck("(Cc)", M.d(i, N1), D(N1[j])/N[j]*(M.d(i, N)+M.S(j, EN))+2*M.S(j, N), info+(tuple(N), i, j, N1[j]))
        # (Ci): all integer sides >= 2 M_i ; and >= M_i (by-product)
        Mi = [2**P*n[2], 2**P*n[3]]
        for _ in range(6):
            s2 = rnd.randint(2*Mi[0], 9*Mi[0]); s3 = rnd.randint(2*Mi[1], 9*Mi[1]) if dim == 4 else 1
            f = D(s2)/Mi[0]*(D(s3)/Mi[1] if dim == 4 else 1)
            bx = [2**k*n[0], 2**m*n[1], s2, s3]
            ck("(Ci)", M.g(bx), D('.023')*X*f, info+(s2, s3))
            ck("(Ci) with exponent 2 sigma A", M.g(bx), D('.023')*X*X*f, info+(s2, s3, '%.1e' % eps), ctrl)
            s2 = rnd.randint(Mi[0], 2*Mi[0]); s3 = rnd.randint(Mi[1], 2*Mi[1]) if dim == 4 else 1
            f = D(s2)/Mi[0]*(D(s3)/Mi[1] if dim == 4 else 1)
            ck("(Ci) for M_i<=M_i'<=2M_i", M.g([2**k*n[0], 2**m*n[1], s2, s3]), D('.023')*X*f, info+(s2, s3))
    print("d=%d, %d parameter sets with eps(n)<=1/100" % (dim, used))
    for nm, t in worst.items(): print("  %-28s tests %6d  violations %5d  max lhs/rhs %.3e  at %s" % (nm, t[0], t[1], t[2], t[3]))
    if eq: print("  equalities up to rounding: %d, largest relative excess %.1e, names %s" % (len(eq), max(e for _, e in eq), sorted(set(x for x, _ in eq))))
    for nm, t in ctrl.items(): print("  CONTROL %-28s tests %6d  violations %5d  max lhs/rhs %.3e" % (nm, t[0], t[1], t[2]))
if __name__ == "__main__":
    # check of the formulas: Z^{tw} against the two-dimensional sum for one small case
    run(4, 1, 1500); run(3, 2, 1500)
