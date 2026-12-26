#!/usr/bin/env python3
"""Exact rational tests of A's inequalities on small binary spin laws
(row 2557 check).  Guide / exact finite test only, never a proof step.

Laws: strictly positive.  A cell is one site.  Two cell sets are
"separated" when no interaction term contains a site of each.
  ring(N):    nearest-neighbour pair weights, random and NOT translation
              invariant (no shift invariance is used anywhere in A).
  torus(a,b): weights on every 2x2 block ("plaquette"), so that cells at
              Chebyshev distance <= 1 interact, as for Wilson cells.
  anylaw:     random positive weights on all states (no range at all); used
              only for the statements that need nesting alone, (25)-(33).

Criteria fixed before the runs: every listed inequality holds exactly
(Fraction arithmetic) in every instance; identities hold with equality.
Each test carries a negative control (a deliberately wrong variant) that
must be violated somewhere; otherwise the test is reported as vacuous.

usage: spin_exact.py MODE [seed]     MODE in 28 28t 34 37 43 all
"""
import sys, random
from fractions import Fraction as Fr

MODE = sys.argv[1] if len(sys.argv) > 1 else "all"
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 2557)


class Law:
    def __init__(self, nsites, w):
        self.n = nsites
        self.S = 1 << nsites
        self.w = w
        self.Z = sum(w)
        self._groups = {}

    def groups(self, D):
        g = self._groups.get(D)
        if g is None:
            keep = (self.S - 1) & ~D
            den = {}
            key = [0] * self.S
            w = self.w
            for s in range(self.S):
                k = s & keep
                key[s] = k
                den[k] = den.get(k, 0) + w[s]
            g = (key, den)
            if len(self._groups) < 400:
                self._groups[D] = g
        return g

    def P(self, D, h):
        """E[h | sites outside D]; h is a list of component lists."""
        if D == 0:
            return h
        key, den = self.groups(D)
        out = []
        w = self.w
        for comp in h:
            num = {}
            for s in range(self.S):
                k = key[s]
                num[k] = num.get(k, 0) + w[s] * comp[s]
            q = {k: Fr(num[k]) / den[k] for k in num}
            out.append([q[key[s]] for s in range(self.S)])
        return out

    def ip(self, f, g):
        t = 0
        w = self.w
        for a, b in zip(f, g):
            for s in range(self.S):
                t += w[s] * a[s] * b[s]
        return Fr(t) / self.Z

    def sub(self, f, g):
        return [[a[s] - b[s] for s in range(self.S)] for a, b in zip(f, g)]

    def nrm2(self, f):
        return self.ip(f, f)

    def R(self, D, h):
        return self.sub(h, self.P(D, h))

    def V(self, D, h):
        return self.nrm2(self.R(D, h))

    def center(self, h):
        out = []
        for comp in h:
            m = Fr(sum(self.w[s] * comp[s] for s in range(self.S))) / self.Z
            out.append([c - m for c in comp])
        return out


def ring_law(N, lo=1, hi=6):
    W = [[[random.randint(lo, hi) for _ in range(2)] for _ in range(2)] for _ in range(N)]
    w = []
    for s in range(1 << N):
        t = 1
        for i in range(N):
            t *= W[i][(s >> i) & 1][(s >> ((i + 1) % N)) & 1]
        w.append(t)
    return Law(N, w)


def torus_law(a, b, lo=1, hi=4):
    N = a * b
    site = lambda x, y: (x % a) * b + (y % b)
    tabs = {(x, y): [random.randint(lo, hi) for _ in range(16)] for x in range(a) for y in range(b)}
    w = []
    for s in range(1 << N):
        t = 1
        for x in range(a):
            for y in range(b):
                bits = ((s >> site(x, y)) & 1) | (((s >> site(x + 1, y)) & 1) << 1) | \
                       (((s >> site(x, y + 1)) & 1) << 2) | (((s >> site(x + 1, y + 1)) & 1) << 3)
                t *= tabs[(x, y)][bits]
        w.append(t)
    return Law(N, w)


def any_law(N, lo=1, hi=9):
    return Law(N, [random.randint(lo, hi) for _ in range(1 << N)])


def rand_fn(law, support_sites, ncomp=1, body=None):
    """Random centred function of the sites in support_sites; if body is given,
    a sum of random terms each depending on at most `body` of them."""
    out = []
    for _ in range(ncomp):
        comp = [Fr(0)] * law.S
        if body is None:
            tab = {}
            m = sum(1 << i for i in support_sites)
            for s in range(law.S):
                k = s & m
                if k not in tab:
                    tab[k] = Fr(random.randint(-5, 5))
                comp[s] = tab[k]
        else:
            terms = []
            for _t in range(max(3, 2 * len(support_sites))):
                sub = random.sample(support_sites, min(body, len(support_sites)))
                terms.append((sum(1 << i for i in sub), {}))
            for s in range(law.S):
                v = 0
                for m, tab in terms:
                    k = s & m
                    if k not in tab:
                        tab[k] = random.randint(-4, 4)
                    v += tab[k]
                comp[s] = Fr(v)
        out.append(comp)
    return law.center(out)


def mask(sites):
    m = 0
    for i in sites:
        m |= 1 << i
    return m


def interval(start, length, m):
    return [(start + i) % m for i in range(length)]


def children_1d(start, n, l, m):
    if n == m:
        return interval(start, l, m), interval(start + m // 2, l, m)
    return interval(start, l, m), interval(start + n - l, l, m)

# ----------------------------------------------------------------------
# Test 28 (ring): (25), the one-child identity, monotone potentials, (28).
# Only nesting is used, so an arbitrary law is admissible.
# ----------------------------------------------------------------------

def test28_ring(N, shapes, trials, lawkind):
    fails = checks = negfail = 0
    slack = []
    for tr in range(trials):
        law = ring_law(N) if lawkind == "ring" else any_law(N)
        supp = sorted(random.sample(range(N), random.randint(1, 4)))
        h = rand_fn(law, supp, ncomp=random.choice([1, 2]))
        anchors = list(supp)                 # every box touching supp contains an anchor
        L = {}

        def LD(sites):
            k = mask(sites)
            if k not in L:
                L[k] = law.V(k, h)
            return L[k]
        T = [sum(Fr(1, n) * sum(LD(interval(x, n, N)) for x in range(N) if p in interval(x, n, N))
                 for p in anchors) for (n, l) in shapes]
        for si, (n, l) in enumerate(shapes[:-1]):
            assert shapes[si + 1][0] == l
            cplus = csum = tot = Fr(0)
            for x in range(N):
                D = interval(x, n, N)
                A, B = children_1d(x, n, l, N)
                assert set(A) | set(B) == set(D)
                PD = law.P(mask(D), h)
                U = law.sub(law.P(mask(B), h), PD)
                V = law.sub(law.P(mask(A), h), PD)
                c = law.ip(U, V)
                eA = LD(D) - LD(A)
                eB = LD(D) - LD(B)
                assert eA == law.nrm2(V) and eB == law.nrm2(U)      # nesting identity
                assert eA >= 0 and eB >= 0
                assert max(c, 0) <= (eA + eB) / 2                    # (25)
                tA = any(i in A for i in supp)
                tB = any(i in B for i in supp)
                if not tB:
                    assert c == eA                                   # one-child identity
                if not tA:
                    assert c == eB
                if not tA and not tB:
                    assert LD(D) == 0
                cplus += max(c, 0)
                csum += c
                tot += LD(D)
            lhs = cplus / n                                          # B_s = n in one dimension
            rhs = 3 * (T[si] - T[si + 1])
            checks += 1
            if not (T[si] >= T[si + 1]):
                fails += 1
                print("T not monotone", N, shapes, si)
            if not (lhs <= rhs):
                fails += 1
                print("(28) FAILS", N, shapes, si, float(lhs), float(rhs))
            if rhs > 0:
                slack.append(float(lhs / rhs))
            if lhs > Fr(1, 2) * (T[si] - T[si + 1]):                 # control: constant 1/2
                negfail += 1
            if tot > 0:
                assert 0 <= max(csum, 0) / tot <= 1
    return checks, fails, (max(slack) if slack else None), negfail


def test28_torus(trials):
    """4x4 torus, shapes (4,4)->(3,4)->(3,3)->(2,3)->(2,2); point anchors,
    one-coordinate anchors (layers), and a mixed list of layers of both axes."""
    a = b = 4
    site = lambda x, y: (x % a) * b + (y % b)
    shapes = [((4, 4), 0, 3), ((3, 4), 1, 3), ((3, 3), 0, 2), ((2, 3), 1, 2), ((2, 2), None, None)]
    fails = checks = neg = 0
    worst = 0.0
    for tr in range(trials):
        law = torus_law(a, b)
        suppxy = random.sample([(x, y) for x in range(a) for y in range(b)], random.randint(1, 3))
        supp = [site(x, y) for x, y in suppxy]
        h = rand_fn(law, supp, ncomp=1)
        L = {}

        def box(ox, oy, tx, ty):
            return [site(ox + i, oy + j) for i in range(tx) for j in range(ty)]

        def LD(sites):
            k = mask(sites)
            if k not in L:
                L[k] = law.V(k, h)
            return L[k]
        # scores per level, independent of the anchors
        cplus = []
        childinfo = []
        for si in range(len(shapes) - 1):
            (tx, ty), axis, l = shapes[si]
            cp = Fr(0)
            info = []
            for ox in range(a):
                for oy in range(b):
                    D = box(ox, oy, tx, ty)
                    n = (tx, ty)[axis]
                    if axis == 0:
                        Ao, Bo = ((ox, oy), (ox + a // 2, oy)) if n == a else ((ox, oy), (ox + n - l, oy))
                        shpc = (l, ty)
                    else:
                        Ao, Bo = ((ox, oy), (ox, oy + b // 2)) if n == b else ((ox, oy), (ox, oy + n - l))
                        shpc = (tx, l)
                    A = box(Ao[0], Ao[1], *shpc)
                    B = box(Bo[0], Bo[1], *shpc)
                    assert set(A) | set(B) == set(D)
                    PD = law.P(mask(D), h)
                    U = law.sub(law.P(mask(B), h), PD)
                    V = law.sub(law.P(mask(A), h), PD)
                    c = law.ip(U, V)
                    cp += max(c, 0)
                    info.append((Ao, Bo, shpc, any(i in A for i in supp), any(i in B for i in supp)))
            cplus.append(cp)
            childinfo.append(info)
        for anchor_kind in ("point", "layer0", "mixed"):
            if anchor_kind == "point":
                anchors = [((0, 1), (x, y)) for x, y in suppxy]
            elif anchor_kind == "layer0":
                anchors = [((0,), (x, None)) for x, y in suppxy]
            else:
                anchors = [((0,), (x, None)) if i % 2 == 0 else ((1,), (None, y))
                           for i, (x, y) in enumerate(suppxy)]

            def meets(ox, oy, tx, ty, anc):
                I, idx = anc
                okx = (0 not in I) or ((idx[0] - ox) % a < tx)
                oky = (1 not in I) or ((idx[1] - oy) % b < ty)
                return okx and oky

            def nrm(anc, tx, ty):
                r = 1
                for i in anc[0]:
                    r *= (tx, ty)[i]
                return r

            def Tpot(tx, ty):
                return sum(Fr(1, nrm(anc, tx, ty)) *
                           sum(LD(box(ox, oy, tx, ty)) for ox in range(a) for oy in range(b)
                               if meets(ox, oy, tx, ty, anc)) for anc in anchors)
            Ts = [Tpot(*sh[0]) for sh in shapes]
            for si in range(len(shapes) - 1):
                (tx, ty), axis, l = shapes[si]
                covered = True
                for (Ao, Bo, shpc, tA, tB) in childinfo[si]:
                    for (Co, tC) in ((Ao, tA), (Bo, tB)):
                        if tC and not any(meets(Co[0], Co[1], shpc[0], shpc[1], anc) for anc in anchors):
                            covered = False
                Bs = max(nrm(anc, tx, ty) for anc in anchors)
                lhs = cplus[si] / Bs
                rhs = 3 * (Ts[si] - Ts[si + 1])
                checks += 1
                if not Ts[si] >= Ts[si + 1]:
                    fails += 1
                    print("torus: T not monotone", anchor_kind, si)
                assert covered
                if not lhs <= rhs:
                    fails += 1
                    print("torus (28) FAILS", anchor_kind, si, float(lhs), float(rhs))
                if rhs > 0:
                    worst = max(worst, float(lhs / rhs))
                if lhs > Fr(1, 2) * (Ts[si] - Ts[si + 1]):
                    neg += 1
    return checks, fails, worst, neg

# ----------------------------------------------------------------------
# Test 34 (ring, nearest-neighbour law).
# ----------------------------------------------------------------------

def test34(N, n, l, trials):
    g = n - l
    fails = checks = negviol = 0
    worst = 0.0
    for tr in range(trials):
        law = ring_law(N)
        h = rand_fn(law, random.sample(range(N), random.randint(2, 5)), ncomp=1)
        for x in range(N):
            D = interval(x, n, N)
            A = interval(x, l, N)
            B = interval(x + g, l, N)
            lamL = (x + g - 1) % N        # layer of A\B next to B
            lamR = (x + l) % N            # layer of B\A next to A
            Dm = mask(D)
            PD = law.P(Dm, h)
            U = law.sub(law.P(mask(B), h), PD)
            V = law.sub(law.P(mask(A), h), PD)
            c = law.ip(U, V)
            dL = law.nrm2(law.sub(law.P(Dm & ~(1 << lamL), h), PD))
            dR = law.nrm2(law.sub(law.P(Dm & ~(1 << lamR), h), PD))
            checks += 1
            if not c * c <= dL * dR:
                fails += 1
                print("(34) FAILS", N, n, l, x)
            if dL * dR > 0:
                worst = max(worst, float(c * c / (dL * dR)))
            if g >= 2:                    # control: layers one step further from the guard
                lamL2 = (x + g - 2) % N
                lamR2 = (x + l + 1) % N
                dL2 = law.nrm2(law.sub(law.P(Dm & ~(1 << lamL2), h), PD))
                dR2 = law.nrm2(law.sub(law.P(Dm & ~(1 << lamR2), h), PD))
                if c * c > dL2 * dR2:
                    negviol += 1
    return checks, fails, worst, negviol

# ----------------------------------------------------------------------
# Tests 35/37/38/43 on a ring.  Dimension one: a cube of side 2^k-1 has two
# children separated by its central site; one direction.
# Starts are kept unwrapped; sites are reduced mod N only when a set is formed.
# ----------------------------------------------------------------------

def cube(start, k, N):
    return interval(start, (1 << k) - 1, N)


def kids(start, k):
    if k <= 1:
        return []
    half = (1 << (k - 1)) - 1
    return [(start, k - 1), (start + half + 1, k - 1)]


def test35_37(N, k, trials, tmin=2):
    fails = checks = neg = 0
    worst37 = 0.0
    side = (1 << k) - 1
    big = (1 << (k + 1)) - 1
    for tr in range(trials):
        law = ring_law(N)
        h = rand_fn(law, random.sample(range(N), random.randint(2, 5)), ncomp=1)
        Vc = {}

        def V(sites):
            m = mask(sites)
            if m not in Vc:
                Vc[m] = law.V(m, h) if m else Fr(0)
            return Vc[m]
        # (35) in one dimension: Gamma(Q) = V_C1 + V_C2 - V_UQ = ||R_C1 R_C2 h||^2 = G(Q)
        for kk in range(2, k + 1):
            for x in range(N):
                (s1, k1), (s2, k2) = kids(x, kk)
                C1 = cube(s1, k1, N)
                C2 = cube(s2, k2, N)
                Gam = V(C1) + V(C2) - V(C1 + C2)
                G = law.nrm2(law.R(mask(C1), law.R(mask(C2), h)))
                G2 = law.nrm2(law.R(mask(C2), law.R(mask(C1), h)))
                checks += 1
                if Gam != G or G2 != G or Gam < 0:
                    fails += 1
                    print("(35) identity or commutation FAILS")
        # (37): D of length t at offset off in T; lam a site of D
        for t in range(tmin, side + 1):
            for off in range(0, side - t + 1):
                x0 = random.randrange(N)
                d0 = x0 + off                                  # unwrapped start of D
                D = interval(d0, t, N)
                Dm = mask(D)
                PD = law.P(Dm, h)
                for lam_i in range(t):
                    lam_u = d0 + lam_i                          # unwrapped layer
                    dD = law.nrm2(law.sub(law.P(Dm & ~(1 << (lam_u % N)), h), PD))
                    inside = []
                    outL = []
                    outR = []
                    refined = []
                    stack = [(x0, k)]
                    while stack:
                        s, kk = stack.pop()
                        sd = (1 << kk) - 1
                        lo, hi = s - d0, s - d0 + sd - 1       # relative to D, unwrapped
                        if 0 <= lo and hi < t and not (s <= lam_u <= s + sd - 1):
                            inside.append((s, kk))
                            continue
                        if hi <= -2:
                            outL.append((s, kk))
                            continue
                        if lo >= t + 1:
                            outR.append((s, kk))
                            continue
                        refined.append((s, kk))
                        stack.extend(kids(s, kk))
                    Isites = [q for (s, kk) in inside for q in cube(s, kk, N)]
                    OL = [q for (s, kk) in outL for q in cube(s, kk, N)]
                    OR = [q for (s, kk) in outR for q in cube(s, kk, N)]
                    Om = mask(OL + OR)
                    mixed = law.nrm2(law.R(Dm, law.R(Om, h))) if Om else Fr(0)
                    first = V(cube(x0, k, N)) - V(Isites + OL + OR)
                    sumA = Fr(0)
                    for (s, kk) in refined:
                        UQ = [q for (cs, ck) in kids(s, kk) for q in cube(cs, ck, N)]
                        sumA += V(cube(s, kk, N)) - V(UQ)
                    checks += 1
                    if not dD <= first + mixed:
                        fails += 1
                        print("(37) line 1 FAILS", t, off, lam_i)
                    if not first <= sumA:
                        fails += 1
                        print("(37) line 2 FAILS", t, off, lam_i)
                    if first + mixed > 0:
                        worst37 = max(worst37, float(dD / (first + mixed)))
                    if dD > first:                              # control: drop the mixed term
                        neg += 1
                    # face bounds, when the cube of side 2^(k+1)-1 does not wrap
                    if Om and N >= big + 2:
                        tot = Fr(0)
                        for (Of, centre, sgn) in ((OL, d0 - 1, -1), (OR, d0 + t, +1)):
                            if not Of:
                                continue
                            low = [(centre - i) % N for i in range(1, side + 1)]
                            high = [(centre + i) % N for i in range(1, side + 1)]
                            slabD, slabO = (high, low) if sgn < 0 else (low, high)
                            assert set(D) <= set(slabD) and set(Of) <= set(slabO)
                            piece = law.nrm2(law.R(Dm, law.R(mask(Of), h)))
                            Gf = law.nrm2(law.R(mask(slabD), law.R(mask(slabO), h)))
                            if not piece <= Gf:
                                fails += 1
                                print("(38) slab bound FAILS")
                            tot += piece
                        if not mixed <= tot:
                            fails += 1
                            print("face sum bound FAILS")
    return checks, fails, worst37, neg


def test43(N, K, p, trials):
    fails = checks = neg = 0
    worst = 0.0
    for tr in range(trials):
        law = ring_law(N)
        g = rand_fn(law, list(range(N)), ncomp=1, body=p)
        lhs_tot = MK = Fr(0)
        for x in range(N):
            tot = Fr(0)
            stack = [(x, K)]
            while stack:
                s, kk = stack.pop()
                ch = kids(s, kk)
                if ch:
                    C1 = cube(ch[0][0], ch[0][1], N)
                    C2 = cube(ch[1][0], ch[1][1], N)
                    tot += law.nrm2(law.R(mask(C1), law.R(mask(C2), g)))
                    stack.extend(ch)
            Vroot = law.V(mask(cube(x, K, N)), g)
            checks += 1
            if not tot <= (p - 1) * Vroot:
                fails += 1
                print("(43) per root FAILS", p, float(tot), float(Vroot))
            if Vroot > 0:
                worst = max(worst, float(tot / Vroot))
            if p >= 2 and tot > (p - 2) * Vroot:
                neg += 1
            lhs_tot += tot
            MK += Vroot
        if not lhs_tot <= (p - 1) * MK:
            fails += 1
    return checks, fails, worst, neg


if MODE in ("all", "28"):
    for N, shapes, lk in ((10, [(10, 7), (7, 5), (5, 3), (3, 2), (2, 1)], "any"),
                          (12, [(12, 8), (8, 5), (5, 3), (3, 2), (2, 1)], "ring"),
                          (12, [(12, 9), (9, 6), (6, 4), (4, 3), (3, 2)], "any")):
        r = test28_ring(N, shapes, 3, lk)
        print("TEST 28 ring N=%d %s law: checks %d, failures %d, largest lhs/rhs %s, control (constant 1/2) violated %d times"
              % (N, lk, r[0], r[1], r[2], r[3]), flush=True)
if MODE in ("all", "28t"):
    r = test28_torus(2)
    print("TEST 28 torus 4x4: checks %d, failures %d, largest lhs/rhs %.4f, control (constant 1/2) violated %d times" % r, flush=True)
if MODE in ("all", "34"):
    for (N, n, l) in ((12, 8, 5), (12, 9, 6), (11, 7, 4)):
        r = test34(N, n, l, 3)
        print("TEST 34 ring N=%d n=%d l=%d: checks %d, failures %d, largest c^2/(dL dR) %.4f, wrong-layer control violated %d times"
              % (N, n, l, r[0], r[1], r[2], r[3]), flush=True)
if MODE in ("all", "37"):
    r = test35_37(12, 3, 2, tmin=3)
    print("TEST 35/37 ring N=12 k=3: checks %d, failures %d, largest d/(first+mixed) %.4f, control without mixed term violated %d times" % r, flush=True)
    r = test35_37(11, 2, 4, tmin=1)
    print("TEST 35/37/38 ring N=11 k=2: checks %d, failures %d, largest d/(first+mixed) %.4f, control without mixed term violated %d times" % r, flush=True)
if MODE in ("all", "43"):
    for p in (1, 2, 3):
        r = test43(12, 3, p, 3)
        print("TEST 43 ring N=12 K=3 p=%d: checks %d, failures %d, largest tree sum / V_root %.4f, control with p-2 violated %d times"
              % (p, r[0], r[1], r[2], r[3]), flush=True)
