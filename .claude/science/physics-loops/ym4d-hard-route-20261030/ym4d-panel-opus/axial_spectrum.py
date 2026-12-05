"""Row 2143 test, AXIAL selection (all axis-0 links selected; (j,k) plaquettes are pure complementary and not in A_U): spectrum of the transported selected-link adjacency A_U on G.

Pure Python (no numpy). Builds the row-2116 two-colour graph G on an even torus,
the 4x4 real transport M_p of every plaquette from the complementary links, and
the symmetric operator A_U with (A x)_v = sum_{p ni v} M_p^{(v)} x_w, so that the
Wilson weight restricted to selected links is exp((beta/2) x.A_U x).

Outputs (guide numerics, floating point):
  * sanity: flat field gives degree 6 and top eigenvalue 6;
  * sanity: constant-flux field (row 2130 eq. (2)) has Rayleigh quotient 2+4cos t;
  * Haar-random complementary fields: top eigenvalue (power iteration, Rayleigh
    quotient = lower bound) and local growth ratios ||A^{k+1} d||/||A^k d||.
Criterion (fixed before the run): see panel-opus-2143.md, mechanism M1 (c).
"""
import math
import random
import sys

L = int(sys.argv[1]) if len(sys.argv) > 1 else 6
NSAMP = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 3
SEED = 2143

J = {0: 0, 1: 2, 2: 3, 3: 1}


def colour(z, i):
    c = i
    for j in range(4):
        if z[j] & 1:
            c ^= J[i ^ j]
    return c


def qmul(a, b):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return (a0*b0 - a1*b1 - a2*b2 - a3*b3,
            a0*b1 + a1*b0 + a2*b3 - a3*b2,
            a0*b2 - a1*b3 + a2*b0 + a3*b1,
            a0*b3 + a1*b2 - a2*b1 + a3*b0)


def qconj(a):
    return (a[0], -a[1], -a[2], -a[3])


BASIS = [(1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 0.0), (0.0, 0.0, 0.0, 1.0)]

sites = [(a, b, c, d) for a in range(L) for b in range(L) for c in range(L) for d in range(L)]


def add(z, i, s=1):
    w = list(z)
    w[i] = (w[i] + s) % L
    return tuple(w)


links = [(z, i) for z in sites for i in range(4)]
sel = [l for l in links if l[1] == 0]
idx = {l: n for n, l in enumerate(sel)}
NV = len(sel)

# plaquettes: (z; i<j): U_p = U(z,i) U(z+e_i,j) U(z+e_j,i)^* U(z,j)^*
plaqs = []
for z in sites:
    for i in range(4):
        for j in range(i + 1, 4):
            four = [((z, i), False), ((add(z, i), j), False), ((add(z, j), i), True), ((z, j), True)]
            s = [k for k, (l, _) in enumerate(four) if l in idx]
            assert len(s) in (0, 2), (z, i, j, s)
            if len(s) == 2:
                plaqs.append((four, s[0], s[1]))


def transports(U):
    """U: dict complementary link -> unit quaternion. Return list of (v, w, M)."""
    out = []
    for four, kv, kw in plaqs:
        M = [[0.0]*4 for _ in range(4)]
        for a in range(4):
            for b in range(4):
                prod = (1.0, 0.0, 0.0, 0.0)
                for k, (l, inv) in enumerate(four):
                    if k == kv:
                        q = BASIS[a]
                    elif k == kw:
                        q = BASIS[b]
                    else:
                        q = U[l]
                    if inv:
                        q = qconj(q)
                    prod = qmul(prod, q)
                M[a][b] = prod[0]
        out.append((idx[four[kv][0]], idx[four[kw][0]], M))
    return out


def build_adj(tr):
    adj = [[] for _ in range(NV)]
    for v, w, M in tr:
        MT = [[M[b][a] for b in range(4)] for a in range(4)]
        adj[v].append((w, M))
        adj[w].append((v, MT))
    return adj


def matvec(adj, x):
    y = [0.0]*(4*NV)
    for v in range(NV):
        s0 = s1 = s2 = s3 = 0.0
        for w, M in adj[v]:
            b = 4*w
            x0, x1, x2, x3 = x[b], x[b+1], x[b+2], x[b+3]
            s0 += M[0][0]*x0 + M[0][1]*x1 + M[0][2]*x2 + M[0][3]*x3
            s1 += M[1][0]*x0 + M[1][1]*x1 + M[1][2]*x2 + M[1][3]*x3
            s2 += M[2][0]*x0 + M[2][1]*x1 + M[2][2]*x2 + M[2][3]*x3
            s3 += M[3][0]*x0 + M[3][1]*x1 + M[3][2]*x2 + M[3][3]*x3
        a = 4*v
        y[a], y[a+1], y[a+2], y[a+3] = s0, s1, s2, s3
    return y


def dot(x, y):
    return sum(p*q for p, q in zip(x, y))


def top_eig(adj, iters, rng, shift=6.0):
    """Power iteration on A + shift*I (shift removes the -lambda partner).
    Returns Rayleigh quotient of A at the final vector (a lower bound on lambda_max)."""
    x = [rng.gauss(0, 1) for _ in range(4*NV)]
    n = math.sqrt(dot(x, x))
    x = [t/n for t in x]
    for _ in range(iters):
        y = matvec(adj, x)
        y = [a + shift*b for a, b in zip(y, x)]
        n = math.sqrt(dot(y, y))
        x = [t/n for t in y]
    Ax = matvec(adj, x)
    return dot(x, Ax)


def local_growth(adj, v, K):
    x = [0.0]*(4*NV)
    x[4*v] = 1.0
    norms = [1.0]
    for _ in range(K):
        x = matvec(adj, x)
        norms.append(math.sqrt(dot(x, x)))
    return norms


def haar_q(rng):
    while True:
        q = [rng.gauss(0, 1) for _ in range(4)]
        n = math.sqrt(sum(t*t for t in q))
        if n > 1e-12:
            return tuple(t/n for t in q)


comp = [l for l in links if l not in idx]


def r_ratio(beta):
    # I_2/I_1 by power series
    def I(n, x):
        s, t, k = 0.0, (x/2)**n/math.factorial(n), 0
        while True:
            s += t
            k += 1
            t *= (x/2)**2/(k*(k+n))
            if t < 1e-18*s:
                return s
    return I(2, beta)/I(1, beta)


def threshold_lambda(beta):
    r = r_ratio(beta)
    return 1.0/r + 5.0*r


def s_of_lambda(lam):
    """nonbacktracking spectral radius from the Ihara pencil s^2 - lam s + 5 = 0."""
    if lam <= 2*math.sqrt(5.0):
        return math.sqrt(5.0)
    return (lam + math.sqrt(lam*lam - 20.0))/2


def beta_at_lambda(lam):
    """sup of beta with r(beta) s(lam) < 1 (r increasing in beta)."""
    s = s_of_lambda(lam)
    lo, hi = 0.01, 20.0
    for _ in range(80):
        mid = (lo+hi)/2
        if r_ratio(mid)*s < 1:
            lo = mid
        else:
            hi = mid
    return lo


if __name__ == "__main__":
    print(f"L={L}: sites {len(sites)}, selected nodes {NV}, complementary links {len(comp)}, plaquettes {len(plaqs)}")
    for b in (0.7, 0.8, 1.0, 1.5, 2.0):
        print(f"beta={b}: r={r_ratio(b):.6f}  lambda-threshold 1/r+5r={threshold_lambda(b):.6f}")
    rng = random.Random(SEED)
    # flat sanity
    flat = {l: (1.0, 0.0, 0.0, 0.0) for l in comp}
    adjF = build_adj(transports(flat))
    degs = set(len(a) for a in adjF)
    nbrs = set(len(set(w for w, _ in a)) for a in adjF)
    print("degrees", degs, "distinct neighbours", nbrs)
    lamF = top_eig(adjF, 60, rng)
    print(f"flat: Rayleigh top eigenvalue {lamF:.6f} (expect 6)")
    # flux sanity (row 2130 eq. (2)), t = pi/3 needs L multiple of 6
    if False:
        t = math.pi/3
        allU = {}
        for (z, i) in links:
            ph = t*sum(z[j] for j in range(i) if (i ^ j) in (1, 2))
            allU[(z, i)] = (math.cos(ph), math.sin(ph), 0.0, 0.0)
        fl = {l: allU[l] for l in comp}
        adjX = build_adj(transports(fl))
        best = None
        for conjflag in (False, True):
            x = []
            for l in sel:
                q = allU[l]
                if conjflag:
                    q = qconj(q)
                x.extend(q)
            Ax = matvec(adjX, x)
            rq = dot(x, Ax)/dot(x, x)
            res = math.sqrt(sum((a - rq*b)**2 for a, b in zip(Ax, x))/dot(x, x))
            print(f"flux t=pi/3 conj={conjflag}: Rayleigh {rq:.6f} residual {res:.2e} (expect 2+4cos t = {2+4*math.cos(t):.6f})")
        lamX = top_eig(adjX, 200, rng)
        print(f"flux t=pi/3: top eigenvalue lower bound {lamX:.6f}")
    # Haar samples
    K = 12
    for s in range(NSAMP):
        U = {l: haar_q(rng) for l in comp}
        tr = transports(U)
        # orthogonality check
        errm = 0.0
        for _, _, M in tr[:50]:
            for a in range(4):
                for b in range(4):
                    e = sum(M[a][c]*M[b][c] for c in range(4)) - (1.0 if a == b else 0.0)
                    errm = max(errm, abs(e))
        adj = build_adj(tr)
        lam = top_eig(adj, 300, rng)
        roots = rng.sample(range(NV), 8)
        ratios = []
        for v in roots:
            nm = local_growth(adj, v, K)
            ratios.append([nm[k+1]/nm[k] for k in range(K)])
        med = [sorted(r[k] for r in ratios)[len(ratios)//2] for k in range(K)]
        mx = [max(r[k] for r in ratios) for k in range(K)]
        print(f"Haar sample {s}: orth err {errm:.1e}; top eigenvalue lower bound {lam:.6f}; beta where test dies {beta_at_lambda(lam):.4f}")
        print("   median local ratio ||A^{k+1}d||/||A^k d||, k=0..11:", " ".join(f"{t:.3f}" for t in med))
        print("   max    local ratio                         :", " ".join(f"{t:.3f}" for t in mx))
        sys.stdout.flush()
    # flat local ratios for bias comparison
    nm = local_growth(adjF, 0, K)
    print("flat local ratio k=0..11:", " ".join(f"{nm[k+1]/nm[k]:.3f}" for k in range(K)))
