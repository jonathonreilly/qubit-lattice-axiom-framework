# Referee test: exact diagonalisation of  h = sum(-(s/2)d^2 - s/2) - j sum phi phi  (s = 1) on small lattices.
# Tries to falsify: (8.1) infrared bounds, delta^2 <= s/chi_M, G_free <= G_per, (8.2), GHS concavity of -E'(h), step 2 sum rule.
import math, sys
pi = math.pi

def phimat(N):
    return [[(-8 * n * m / (pi * (n * n - m * m) ** 2) if (n + m) % 2 else 0.0) for m in range(1, N + 1)] for n in range(1, N + 1)]

class Sys:
    def __init__(self, S, bonds, N):
        self.S, self.bonds, self.N = S, bonds, N
        self.dim = N ** S
        self.phi = phimat(N)
        self.diag = [0.0] * self.dim
        for idx in range(self.dim):
            x, e = idx, 0.0
            for _ in range(S):
                n = x % N + 1
                x //= N
                e += 0.5 * (n * n - 1)
            self.diag[idx] = e

    def ap(self, v, i):               # phi_i v
        N, st = self.N, self.N ** i
        w = [0.0] * self.dim
        big = N * st
        for lo in range(0, self.dim, big):
            seg = [v[lo + m * st: lo + (m + 1) * st] for m in range(N)]
            for n in range(N):
                row = self.phi[n]
                acc = [0.0] * st
                for m in range(N):
                    c = row[m]
                    if c:
                        acc = [a + c * b for a, b in zip(acc, seg[m])]
                w[lo + n * st: lo + (n + 1) * st] = acc
        return w

    def H(self, v, j, h=0.0):
        w = [d * x for d, x in zip(self.diag, v)]
        # sum over bonds: group by first site
        by = {}
        for (a, b) in self.bonds:
            by.setdefault(a, []).append(b)
        for a, bs in by.items():
            acc = [0.0] * self.dim
            for b in bs:
                acc = [p + q for p, q in zip(acc, self.ap(v, b))]
            z = self.ap(acc, a)
            w = [p - j * q for p, q in zip(w, z)]
        if h:
            for i in range(self.S):
                z = self.ap(v, i)
                w = [p - h * q for p, q in zip(w, z)]
        return w

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def tridiag_eig(al, be):
    # Jacobi on the small tridiagonal matrix: eigenvalues and first components
    n = len(al)
    A = [[0.0] * n for _ in range(n)]
    for i in range(n):
        A[i][i] = al[i]
        if i + 1 < n:
            A[i][i + 1] = A[i + 1][i] = be[i]
    V = [[1.0 if i == k else 0.0 for k in range(n)] for i in range(n)]
    for sweep in range(40):
        off = sum(A[p][q] ** 2 for p in range(n) for q in range(p + 1, n))
        if off < 1e-26:
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                x = A[p][q]
                if abs(x) < 1e-18:
                    continue
                th = (A[q][q] - A[p][p]) / (2 * x)
                t = (1 if th >= 0 else -1) / (abs(th) + math.sqrt(th * th + 1))
                c = 1 / math.sqrt(t * t + 1)
                s = t * c
                Ap, Aq = A[p], A[q]
                for k in range(n):
                    a, b = Ap[k], Aq[k]
                    Ap[k], Aq[k] = c * a - s * b, s * a + c * b
                for k in range(n):
                    r = A[k]
                    a, b = r[p], r[q]
                    r[p], r[q] = c * a - s * b, s * a + c * b
                for k in range(n):
                    r = V[k]
                    a, b = r[p], r[q]
                    r[p], r[q] = c * a - s * b, s * a + c * b
    return [A[i][i] for i in range(n)], V

def lanczos(sy, v0, j, h, m, want_vec=False):
    nrm = math.sqrt(dot(v0, v0))
    q = [x / nrm for x in v0]
    Q = [q]
    al, be = [], []
    for k in range(m):
        w = sy.H(Q[k], j, h)
        a = dot(w, Q[k])
        al.append(a)
        for u in Q:
            c = dot(w, u)
            w = [x - c * y for x, y in zip(w, u)]
        for u in Q:
            c = dot(w, u)
            w = [x - c * y for x, y in zip(w, u)]
        b = math.sqrt(dot(w, w))
        if b < 1e-9 or k == m - 1:
            break
        be.append(b)
        Q.append([x / b for x in w])
    ev, V = tridiag_eig(al, be)
    if want_vec:
        i0 = min(range(len(ev)), key=lambda i: ev[i])
        vec = [0.0] * sy.dim
        for k in range(len(al)):
            c = V[k][i0]
            vec = [x + c * y for x, y in zip(vec, Q[k])]
        n2 = math.sqrt(dot(vec, vec))
        return ev[i0], [x / n2 for x in vec]
    return ev, [nrm * nrm * V[0][i] ** 2 for i in range(len(ev))]

def ground(sy, j, h=0.0, m=40):
    v0 = [math.exp(-1.3 * d) for d in sy.diag]
    if h:
        z = v0
        for i in range(sy.S):
            y = sy.ap(v0, i)
            z = [a + 0.5 * b for a, b in zip(z, y)]
        v0 = z
    return lanczos(sy, v0, j, h, m, True)

def comb(sy, Om, f):
    w = [0.0] * sy.dim
    for i, c in enumerate(f):
        if c:
            z = sy.ap(Om, i)
            w = [a + c * b for a, b in zip(w, z)]
    return w

def meas(sy, Om, E, f, j, m=26):
    ev, wt = lanczos(sy, comb(sy, Om, f), j, 0.0, m)
    return [(e - E, w) for e, w in zip(ev, wt)]

if __name__ == "__main__":
    N = 5
    ring = Sys(4, [(0, 1), (1, 2), (2, 3), (0, 3)], N)
    chain = Sys(4, [(0, 1), (1, 2), (2, 3)], N)
    print("D=1, ring M=4 (periodic) and chain of 4 (free), %d levels per site, s=1" % N)
    modes = {0: [[0.5] * 4], 1: [[2 ** -0.5, 0, -2 ** -0.5, 0]], 2: [[0.5, -0.5, 0.5, -0.5]]}
    for j in (0.2, 0.6, 1.0, 1.6, 2.4):
        E, Om = ground(ring, j)
        Ef, Of = ground(chain, j)
        line = []
        for k in (0, 1, 2):
            rho = meas(ring, Om, E, modes[k][0], j)
            S = sum(w for e, w in rho)
            m1 = sum(e * w for e, w in rho)
            inv = sum(2 * w / e for e, w in rho)
            low = min(e for e, w in rho if w > 1e-10)
            if k == 0:
                line.append("k=0: int E drho=%.4f (0.5)  S=%.4f  chi_M=%.4f  delta=%.4f <= (s/chi)^(1/2)=%.4f %s" % (m1, S, inv, low, inv ** -0.5, "ok" if low <= inv ** -0.5 + 1e-9 else "VIOLATED"))
            else:
                eps = 2 * (1 - math.cos(pi * k / 2))
                b1, b2 = 0.5 * (1 / (j * eps)) ** 0.5, 1 / (j * eps)
                hs = max(sum(w * math.exp(-t * e) for e, w in rho) * 2 * math.e * t * j * eps for t in (0.1, 0.3, 1.0, 3.0))
                line.append("k=%d: 2intE^-1=%.4f<=%.4f S=%.4f<=%.4f, max_t ratio to 1/(2e t j eps)=%.3f %s" % (k, inv, b2, S, b1, hs, "ok" if inv <= b2 and S <= b1 and hs <= 1 else "VIOLATED"))
        print(" j=%.1f " % j + "\n        ".join(line))
        # comparison free <= periodic for all pairs and some times
        worst = 1e9
        for a in range(4):
            for b in range(a, 4):
                for t in (0.0, 0.7, 2.0):
                    def G(sy, O, E0):
                        fp = [0.0] * 4
                        fm = [0.0] * 4
                        fp[a] += 1
                        fp[b] += 1
                        fm[a] += 1
                        fm[b] -= 1
                        r = sum(w * math.exp(-t * e) for e, w in meas(sy, O, E0, fp, j, 18))
                        if a != b:
                            r -= sum(w * math.exp(-t * e) for e, w in meas(sy, O, E0, fm, j, 18))
                        return r / 4
                    worst = min(worst, G(ring, Om, E) - G(chain, Of, Ef))
        print("        min over pairs/times of G_per - G_free = %.3e (must be >= 0)" % worst)
        sys.stdout.flush()
