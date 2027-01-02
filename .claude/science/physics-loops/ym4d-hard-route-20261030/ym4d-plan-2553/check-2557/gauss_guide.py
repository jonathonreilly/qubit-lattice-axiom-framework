#!/usr/bin/env python3
"""Floating-point GUIDE (never a proof step) for A's tree estimate in two
dimensions, on a second data path: Gaussian laws with a random, not
translation invariant, precision matrix of Chebyshev range one, and centred
quadratic observables h_A = x^T A x - E.  For such h

    P_D h_A = h_{Pi_D^T A Pi_D},   <h_A, h_B> = 2 tr(A S B S),

where Pi_D x = E[x | x outside D] and S is the covariance.  Quadratic forms
are sums of two-cell terms, so they lie in A's space L_2 of (42) and the
mixed terms G do not vanish.

Direction and failure condition, fixed before the run: each inequality
below must hold up to a relative tolerance 1e-8; a single violation above
the tolerance counts as a failure of the corresponding claim of A in
dimension two (the proofs in A are dimension-free; only constants change:
2^2 children, C_1 = 16, five planes, four faces, two directions).
Each test has a control that must be violated somewhere.

usage: gauss_guide.py [seed [mass [rep]]]
"""
import sys
import numpy as np

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 2557
MASS = float(sys.argv[2]) if len(sys.argv) > 2 else 0.6
REP = int(sys.argv[3]) if len(sys.argv) > 3 else 1
rng = np.random.default_rng(seed)
TOL = 1e-8


class G:
    def __init__(self, Lx, Ly, mass=0.6):
        self.Lx, self.Ly = Lx, Ly
        self.N = N = Lx * Ly
        rows = []
        for x in range(Lx):
            for y in range(Ly):
                r = np.zeros(N)
                for dx in (0, 1):
                    for dy in (0, 1):
                        r[self.site(x + dx, y + dy)] = rng.normal()
                rows.append(r)
        Bm = np.array(rows)
        self.Q = Bm.T @ Bm + mass * np.diag(rng.uniform(0.5, 1.5, N))
        self.S = np.linalg.inv(self.Q)
        self._pi = {}

    def site(self, x, y):
        return (x % self.Lx) * self.Ly + (y % self.Ly)

    def box(self, ox, oy, tx, ty):
        return frozenset(self.site(ox + i, oy + j) for i in range(tx) for j in range(ty))

    def Pi(self, D):
        D = frozenset(D)
        if not D:
            return None
        M = self._pi.get(D)
        if M is None:
            d = sorted(D)
            o = [i for i in range(self.N) if i not in D]
            M = np.eye(self.N)
            M[np.ix_(d, d)] = 0.0
            M[np.ix_(d, o)] = -np.linalg.solve(self.Q[np.ix_(d, d)], self.Q[np.ix_(d, o)])
            if len(self._pi) < 3000:
                self._pi[D] = M
        return M

    def P(self, D, A):
        M = self.Pi(D)
        return A if M is None else M.T @ A @ M

    def R(self, D, A):
        return A - self.P(D, A)

    def ip(self, A, B):
        return 2.0 * np.trace(A @ self.S @ B @ self.S)

    def n2(self, A):
        return self.ip(A, A)

    def V(self, D, A):
        return self.n2(self.R(D, A))

    def randA(self, sites, dens=1.0):
        sites = sorted(sites)
        A = np.zeros((self.N, self.N))
        k = len(sites)
        Bk = rng.normal(size=(k, k)) * (rng.uniform(size=(k, k)) < dens)
        A[np.ix_(sites, sites)] = Bk + Bk.T
        return A


def cheb_sep(g, E, F):
    for a in E:
        ax, ay = divmod(a, g.Ly)
        for b in F:
            bx, by = divmod(b, g.Ly)
            dx = min((ax - bx) % g.Lx, (bx - ax) % g.Lx)
            dy = min((ay - by) % g.Ly, (by - ay) % g.Ly)
            if max(dx, dy) <= 1:
                return False
    return True


report = []


def rec(name, checks, fails, worst, neg):
    report.append((name, checks, fails, worst, neg))
    print("%-44s checks %5d  failures %d  largest lhs/rhs %.6f  control violated %d times"
          % (name, checks, fails, worst, neg), flush=True)

# ------------------------------------------------------------------ model sanity
g = G(18, 18, mass=MASS)
N = g.N
shell = [g.site(x, y) for x in range(4, 14) for y in range(4, 14)
         if max(abs(x - 8.5), abs(y - 8.5)) > 3]          # a hollow square "shell"
A0 = g.randA(shell, dens=0.5)

ch = fl = 0
worst = 0.0
neg = 0
for _ in range(40 * REP):
    E = g.box(rng.integers(18), rng.integers(18), rng.integers(1, 4), rng.integers(1, 4))
    ex, ey = divmod(min(E), 18)
    F = g.box(ex + rng.integers(-4, 5), ey + rng.integers(-4, 5), rng.integers(1, 4), rng.integers(1, 4))
    if E & F:
        continue
    lhs = g.P(E, g.P(F, A0))
    rhs = g.P(E | F, A0)
    err = np.abs(lhs - rhs).max() / (np.abs(rhs).max() + 1e-300)
    if cheb_sep(g, E, F):
        ch += 1
        worst = max(worst, err)
        if err > 1e-7:
            fl += 1
    else:
        if err > 1e-7:
            neg += 1
rec("separation gives P_E P_F = P_(E u F)", ch, fl, worst, neg)

# ------------------------------------------------------------------ (34) in 2D
ch = fl = neg = 0
worst = 0.0
for _ in range(40 * REP):
    n = int(rng.integers(6, 10))
    l = int(rng.integers((n + 1) // 2 + 1, n - 1))
    gp = n - l
    ty = int(rng.integers(2, 8))
    ox, oy = int(rng.integers(18)), int(rng.integers(18))
    D = g.box(ox, oy, n, ty)
    Abox = g.box(ox, oy, l, ty)
    Bbox = g.box(ox + gp, oy, l, ty)
    lamL = g.box(ox + gp - 1, oy, 1, ty)
    lamR = g.box(ox + l, oy, 1, ty)
    PD = g.P(D, A0)
    U = g.P(Bbox, A0) - PD
    Vv = g.P(Abox, A0) - PD
    c = g.ip(U, Vv)
    dL = g.n2(g.P(D - lamL, A0) - PD)
    dR = g.n2(g.P(D - lamR, A0) - PD)
    ch += 1
    if c * c > dL * dR * (1 + TOL) + 1e-18:
        fl += 1
    if dL * dR > 0:
        worst = max(worst, c * c / (dL * dR))
    if gp >= 2:
        lamL2 = g.box(ox + gp - 2, oy, 1, ty)
        lamR2 = g.box(ox + l + 1, oy, 1, ty)
        dL2 = g.n2(g.P(D - lamL2, A0) - PD)
        dR2 = g.n2(g.P(D - lamR2, A0) - PD)
        if c * c > dL2 * dR2 * (1 + 1e-6):
            neg += 1
rec("(34) slice bound, 2D rectangles", ch, fl, worst, neg)

# ------------------------------------------------------------------ (35) in 2D


def kids(ox, oy, k):
    if k <= 1:
        return []
    half = (1 << (k - 1)) - 1
    return [(ox + dx, oy + dy, k - 1) for dx in (0, half + 1) for dy in (0, half + 1)]


def cube(ox, oy, k):
    s = (1 << k) - 1
    return g.box(ox, oy, s, s)


def slabs(ox, oy, k, i):
    s = (1 << k) - 1
    half = (1 << (k - 1)) - 1
    if i == 0:
        return g.box(ox, oy, half, s), g.box(ox + half + 1, oy, half, s)
    return g.box(ox, oy, s, half), g.box(ox, oy + half + 1, s, half)


def Gi(ox, oy, k, i, A):
    lo, hi = slabs(ox, oy, k, i)
    if not lo:
        return 0.0
    return g.n2(g.R(lo, g.R(hi, A)))


ch = fl = neg = 0
worst = 0.0
for k in (2, 3):
    for _ in range(12 * REP):
        ox, oy = int(rng.integers(18)), int(rng.integers(18))
        cs = kids(ox, oy, k)
        UQ = frozenset().union(*[cube(*c) for c in cs])
        Gam = sum(g.V(cube(*c), A0) for c in cs) - g.V(UQ, A0)
        Gs = sum(Gi(ox, oy, k, i, A0) for i in (0, 1))
        ch += 1
        if Gam < -1e-9 * max(1.0, abs(Gam)) or Gam > 16 * Gs * (1 + TOL) + 1e-12:
            fl += 1
        if Gs > 0:
            worst = max(worst, Gam / (16 * Gs))
        if Gam > 0.5 * Gs:      # control: constant 1/2 in place of C_1 = 16
            neg += 1
rec("(35) 0 <= Gamma <= C_1 sum_i G_i, 2D", ch, fl, worst, neg)

# ------------------------------------------------------------------ (37), (38) in 2D


def refine(x0, y0, k, d0x, d0y, tx, ty, lam_axis, lam_pos):
    """Stopping rule of A section 4.3 in unwrapped coordinates."""
    inside, outside, refined = [], [], []
    stack = [(x0, y0, k)]
    while stack:
        ox, oy, kk = stack.pop()
        s = (1 << kk) - 1
        lo = (ox - d0x, oy - d0y)
        hi = (ox - d0x + s - 1, oy - d0y + s - 1)
        t = (tx, ty)
        in_all = all(0 <= lo[i] and hi[i] < t[i] for i in (0, 1))
        node_lo = (ox, oy)[lam_axis]
        hits_lam = node_lo <= lam_pos <= node_lo + s - 1
        if in_all and not hits_lam:
            inside.append((ox, oy, kk))
            continue
        face = None
        for i in (0, 1):
            if hi[i] <= -2:
                face = (i, -1)
                break
            if lo[i] >= t[i] + 1:
                face = (i, +1)
                break
        if face is not None:
            outside.append((ox, oy, kk, face))
            continue
        refined.append((ox, oy, kk))
        stack.extend(kids(ox, oy, kk))
    return inside, outside, refined


ch = fl = neg = 0
worst = 0.0
ch38 = fl38 = 0
worst38 = 0.0
k = 3
side = 7
for trial in range(14 * REP):
    tx, ty = int(rng.integers(3, 6)), int(rng.integers(3, 6))
    offx, offy = int(rng.integers(0, side - tx + 1)), int(rng.integers(0, side - ty + 1))
    x0, y0 = int(rng.integers(18)), int(rng.integers(18))
    d0x, d0y = x0 + offx, y0 + offy
    lam_i = int(rng.integers(0, tx))
    D = g.box(d0x, d0y, tx, ty)
    lam = g.box(d0x + lam_i, d0y, 1, ty)
    PD = g.P(D, A0)
    dD = g.n2(g.P(D - lam, A0) - PD)
    inside, outside, refined = refine(x0, y0, k, d0x, d0y, tx, ty, 0, d0x + lam_i)
    I = frozenset().union(*[cube(a, b, c) for (a, b, c) in inside]) if inside else frozenset()
    O = frozenset().union(*[cube(a, b, c) for (a, b, c, f) in outside]) if outside else frozenset()
    assert not (I & O) and cheb_sep(g, O, D) and (not I or cheb_sep(g, I, O))
    mixed = g.n2(g.R(D, g.R(O, A0))) if O else 0.0
    first = g.V(cube(x0, y0, k), A0) - g.V(I | O, A0)
    sumA = 0.0
    for (a, b, c) in refined:
        cs = kids(a, b, c)
        UQ = frozenset().union(*[cube(*q) for q in cs]) if cs else frozenset()
        sumA += g.V(cube(a, b, c), A0) - (g.V(UQ, A0) if UQ else 0.0)
    ch += 1
    scale = max(first + mixed, 1e-300)
    if dD > (first + mixed) * (1 + TOL) + 1e-12 or first > sumA * (1 + TOL) + 1e-12:
        fl += 1
        print("  (37) violation:", dD, first, mixed, sumA)
    worst = max(worst, dD / scale)
    if dD > first * (1 + 1e-6):
        neg += 1
    # faces
    if O:
        tot = 0.0
        for face in ((0, -1), (0, 1), (1, -1), (1, 1)):
            Of = [cube(a, b, c) for (a, b, c, f) in outside if f == face]
            if not Of:
                continue
            Of = frozenset().union(*Of)
            i, sgn = face
            big = (1 << (k + 1)) - 1                      # 15, half length 7 = side
            if i == 0:
                centre = d0x - 1 if sgn < 0 else d0x + tx
                lo = g.box(centre - side, y0, side, big)
                hi = g.box(centre + 1, y0, side, big)
            else:
                centre = d0y - 1 if sgn < 0 else d0y + ty
                lo = g.box(x0, centre - side, big, side)
                hi = g.box(x0, centre + 1, big, side)
            slabD, slabO = (hi, lo) if sgn < 0 else (lo, hi)
            assert D <= slabD and Of <= slabO, "slab containment"
            piece = g.n2(g.R(D, g.R(Of, A0)))
            Gf = g.n2(g.R(slabD, g.R(slabO, A0)))
            ch38 += 1
            if piece > Gf * (1 + TOL) + 1e-12:
                fl38 += 1
            if Gf > 0:
                worst38 = max(worst38, piece / Gf)
            tot += piece
        ch38 += 1
        if mixed > tot * (1 + TOL) + 1e-12:
            fl38 += 1
rec("(37) both lines, 2D, k=3", ch, fl, worst, neg)
rec("(38) face and slab bounds, 2D", ch38, fl38, worst38, -1)

# ------------------------------------------------------------------ (43), p = 2, 2D
ch = fl = neg = 0
worst = 0.0
Afull = g.randA(range(N), dens=0.02)     # arbitrary pairs, any distance
for K in (2, 3):
    for _ in range(6 * REP):
        x0, y0 = int(rng.integers(18)), int(rng.integers(18))
        Vroot = g.V(cube(x0, y0, K), Afull)
        for i in (0, 1):
            tot = 0.0
            stack = [(x0, y0, K)]
            while stack:
                ox, oy, kk = stack.pop()
                if kk >= 2:
                    tot += Gi(ox, oy, kk, i, Afull)
                    stack.extend(kids(ox, oy, kk))
            ch += 1
            if tot > (2 - 1) * Vroot * (1 + TOL) + 1e-12:
                fl += 1
            worst = max(worst, tot / Vroot)
            if tot > 0.02 * Vroot:
                neg += 1
rec("(43) p=2: tree sum of G_i <= V_root, 2D", ch, fl, worst, neg)

print()
print("SUMMARY seed", seed, "mass", MASS, "rep", REP, ": total failures", sum(r[2] for r in report))
