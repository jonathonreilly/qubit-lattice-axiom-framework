"""Independent link-level checks for row 2160 (SU(2) = Sp(1) pairing tensors).

Path A: build epsilon pairing tensors numerically, Gram matrix G, check
G^2=(j+1)! G, |G_{pi,sigma}| = 2^{c(pi,sigma)} (cycle count computed separately),
B G^+ B^T equals the projector onto SU(2)-invariants (computed as the common
nullspace of the su(2) generators, a different derivation).
Path B: combinatorial sums over (pi,sigma): sum 2^c, one-cycle probability,
subset preservation probability.
"""
import itertools, math
from fractions import Fraction as F
import sympy as sp

def pairings(slots):
    slots = list(slots)
    if not slots:
        yield []
        return
    a = slots[0]
    for i in range(1, len(slots)):
        b = slots[i]
        rest = slots[1:i] + slots[i+1:]
        for p in pairings(rest):
            yield [(a, b)] + p

def cycles(pi, sg, n):
    adj = {i: [] for i in range(n)}
    for a, b in pi + sg:
        adj[a].append(b); adj[b].append(a)
    seen = set(); c = 0
    for s in range(n):
        if s in seen: continue
        c += 1; st = [s]
        while st:
            x = st.pop()
            if x in seen: continue
            seen.add(x); st.extend(adj[x])
    return c

eps = sp.Matrix([[0, 1], [-1, 0]])

def pair_vec(pi, n):
    v = []
    for idx in itertools.product(range(2), repeat=n):
        val = 1
        for a, b in pi:
            val *= eps[idx[a], idx[b]]
        v.append(val)
    return sp.Matrix(v)

def invariant_projector(n):
    # su(2) generators acting on (C^2)^{\otimes n}; invariants = common kernel
    X = sp.Matrix([[0, 1], [0, 0]]); Y = sp.Matrix([[0, 0], [1, 0]]); H = sp.Matrix([[1, 0], [0, -1]])
    I2 = sp.eye(2)
    def act(M):
        tot = sp.zeros(2**n, 2**n)
        for k in range(n):
            T = sp.Matrix([[1]])
            for m in range(n):
                T = sp.kronecker_product(T, M if m == k else I2)
            tot += T
        return tot
    big = act(X).col_join(act(Y)).col_join(act(H))
    ns = big.nullspace()
    Q = sp.Matrix.hstack(*ns)
    return Q * (Q.T * Q).inv() * Q.T

def _main():
  pass
for j in ((1, 2, 3) if __name__ == "__main__" else ()):
    n = 2 * j
    P = list(pairings(range(n)))
    assert len(P) == math.prod(range(1, n, 2))
    B = sp.Matrix.hstack(*[pair_vec(p, n) for p in P])
    G = B.T * B
    fj = math.factorial(j + 1)
    assert G * G == fj * G, j
    for a, pa in enumerate(P):
        for b, pb in enumerate(P):
            assert abs(G[a, b]) == 2 ** cycles(pa, pb, n), (j, a, b)
    Gp = G / fj**2
    # Moore-Penrose check
    assert G * Gp * G == G and Gp * G * Gp == Gp
    Pinv = invariant_projector(n)
    assert B * Gp * B.T == Pinv, j
    absum = sum(abs(x) for x in Gp)
    Cj = F(math.comb(2*j, j), (j+1)**2)
    tot2c = sum(2**cycles(pa, pb, n) for pa in P for pb in P)
    one = sum(2**cycles(pa, pb, n) for pa in P for pb in P if cycles(pa, pb, n) == 1)
    print(f"j={j}: G^2=(j+1)!G ok, |G|=2^c ok, BG^+B^T = invariant projector ok; "
          f"sum|G^+|={absum} C(j)={Cj} ; sum 2^c={tot2c} (2j)!={math.factorial(n)} ; "
          f"P(one cycle)={F(one, tot2c)} rank={Pinv.rank()} Catalan/(j+1)={F(math.comb(2*j,j),(j+1))}")
    assert F(absum.p, absum.q) == Cj and tot2c == math.factorial(n) and F(one, tot2c) == F(1, j)
    # subset preservation probability for every subset
    for h2 in range(0, n + 1):
        for S in itertools.combinations(range(n), h2):
            S = set(S)
            pres = sum(2**cycles(pa, pb, n) for pa in P for pb in P
                       if all((a in S) == (b in S) for a, b in pa + pb))
            want = F(1, math.comb(n, h2)) if h2 % 2 == 0 else F(0)
            assert F(pres, tot2c) == want, (j, S)
    print(f"  subset preservation = binom(2j,2h)^-1 (0 if odd) for all subsets ok")

# j=4,5 pure combinatorics (no tensors)
for j in ((4, 5) if __name__ == "__main__" else ()):
    n = 2 * j
    P = list(pairings(range(n)))
    pa0 = P[0]
    # sum over sigma for fixed pi gives z(z+2)...(z+2j-2) at z=2
    poly = {}
    for pb in P:
        c = cycles(pa0, pb, n); poly[c] = poly.get(c, 0) + 1
    z = sp.symbols('z')
    assert sp.expand(sum(v * z**k for k, v in poly.items()) - sp.prod([z + 2*i for i in range(j)])) == 0
    print(f"j={j}: cycle polynomial for fixed pi = z(z+2)...(z+2j-2) ok")
