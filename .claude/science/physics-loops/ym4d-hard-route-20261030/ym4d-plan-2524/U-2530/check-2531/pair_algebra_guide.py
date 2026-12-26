#!/usr/bin/env python3
"""GUIDE only (not a proof step): exact-integer mirror of the Lean file Check2531.lean.

Checks INPUT eq. (2) at the level of ordered pairs, from the release's own tables:
  Q   : Landau.bare      (QA = i q c, QK = -M A, Qc* = -i q.K, Qc = 0)
  J/b : City.L0          (AA: M ; cK, Kc: i P q)   first endpoint momentum q
  D/l : Landau.laplace   (AK, KA: +delta ; cc*, c*c: -1)
Identity 1: (J Q)(phi_a(q) phi_b(-q)) = (dl/ds) * Dhat^{ab}, with dl/ds = -b P^2
Identity 2: (Delta Q)(phi_a(q) phi_b(-q)) = 0
Identity 3: Q^2 = 0
Index: 0..n-1 = A_mu, n = c, n+1..2n = K_mu, 2n+1 = c*.   n = dimension.
"""
import itertools, sys

def run(n, grid):
    N = 2*n + 2
    cI = n; sI = 2*n + 1
    isA = lambda a: a < n
    isK = lambda a: n < a <= 2*n
    odd = lambda a: a == cI or isK(a)
    bad = 0; cnt = 0
    for q in itertools.product(grid, repeat=n):
        P = sum(x*x for x in q)
        M = lambda i, j, q=q, P=P: (P if i == j else 0) - q[i]*q[j]
        def T(q, a, k):
            Pq = sum(x*x for x in q)
            if isA(a):
                return complex(0, q[a]) if k == cI else 0
            if a == cI:
                return 0
            if isK(a):
                i = a - n - 1
                return -((Pq if i == k else 0) - q[i]*q[k]) if isA(k) else 0
            return complex(0, -q[k-n-1]) if isK(k) else 0
        def Jh(q, a, b):
            Pq = sum(x*x for x in q)
            if isA(a) and isA(b):
                return (Pq if a == b else 0) - q[a]*q[b]
            if a == cI and isK(b):
                return complex(0, Pq*q[b-n-1])
            if isK(a) and b == cI:
                return complex(0, Pq*q[a-n-1])
            return 0
        def Dh(q, a, b):
            if isA(a) and b == a + n + 1: return 1
            if isA(b) and a == b + n + 1: return 1
            if (a, b) in ((cI, sI), (sI, cI)): return -1
            return 0
        mq = tuple(-x for x in q)
        def comm(L, a, b):
            s = sum(T(q, a, k)*L(q, k, b) for k in range(N))
            s += (-1 if odd(a) else 1)*sum(T(mq, b, k)*L(q, a, k) for k in range(N))
            return s
        for a in range(N):
            for b in range(N):
                cnt += 1
                if comm(Jh, a, b) != -P*P*Dh(q, a, b): bad += 1
                if comm(Dh, a, b) != 0: bad += 1
                if sum(T(q, a, j)*T(q, j, b) for j in range(N)) != 0: bad += 1
                # graded symmetry of the pair multipliers
                sg = -1 if (odd(a) and odd(b)) else 1
                if Jh(q, a, b) != sg*Jh(mq, b, a): bad += 1
                if Dh(q, a, b) != sg*Dh(mq, b, a): bad += 1
    return cnt, bad

if __name__ == "__main__":
    for n, grid in ((4, range(-2, 3)), (2, range(-2, 3)), (3, range(-2, 3)), (5, range(-1, 2)), (6, range(0, 2))):
        cnt, bad = run(n, list(grid))
        print(f"n={n} grid={list(grid)} entries={cnt} failures={bad}")
    # negative controls at n=4: flip the sign of the cK line, or of the cc* entry of Delta
