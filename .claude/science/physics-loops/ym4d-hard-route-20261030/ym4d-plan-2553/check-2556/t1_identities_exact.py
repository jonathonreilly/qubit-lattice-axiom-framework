# Check 2556, test T1. EXACT rational arithmetic. A finite example is a guide, never a proof step.
# Purpose: the algebra of U1 steps 1 and 2 and the Cauchy-Schwarz line of step 3 on a small periodic chain.
# Law: one column = periodic chain of L sites on the Petersen graph (n=10, k=3), kernel K = ((3I+A)/6)^2
#      (symmetric, strictly positive, positive semidefinite, doubly stochastic). K^t plays the role of p_t.
# Failure condition, fixed before the run: any printed check is False.
from fractions import Fraction as Fr
from itertools import product
import random, sys

random.seed(2556)
n = 10
adj = [set() for _ in range(n)]
def edge(a, b): adj[a].add(b); adj[b].add(a)
for i in range(5):
    edge(i, (i + 1) % 5); edge(i, i + 5); edge(i + 5, (i + 2) % 5 + 5)
assert all(len(a) == 3 for a in adj)
I = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
M = [[Fr(3 * int(i == j) + int(j in adj[i]), 6) for j in range(n)] for i in range(n)]
def mul(X, Y): return [[sum(X[i][k] * Y[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
K = mul(M, M)
assert all(K[i][j] > 0 and K[i][j] == K[j][i] for i in range(n) for j in range(n))
assert all(sum(r) == 1 for r in K)
ok_all = True
def check(name, cond):
    global ok_all
    ok_all = ok_all and bool(cond)
    print(f"  {name}: {bool(cond)}")

def powers(L):
    P = [I]
    for _ in range(L): P.append(mul(P[-1], K))
    return P

def run(L, Ts):
    print(f"Petersen chain, period L={L}")
    P = powers(L)
    Z = sum(P[L][v][v] for v in range(n))                      # Tr K^L
    pi = [P[L][v][v] / Z for v in range(n)]                    # law of x_0
    check("law of x_0 sums to 1", sum(pi) == 1)
    prevQ = None
    f0 = [random.choice((-1, 1)) for _ in range(n)]
    for T in Ts:
        KT, K2T, Krest = P[T], P[2 * T], P[L - 2 * T]
        # joint law of (x_-T, x_T) and conditional law w of x_0
        Pyz = [[K2T[y][z] * Krest[z][y] / Z for z in range(n)] for y in range(n)]
        check(f"T={T}: law of (x_-T,x_T) sums to 1", sum(map(sum, Pyz)) == 1)
        w = [[[KT[y][v] * KT[v][z] / K2T[y][z] for v in range(n)] for z in range(n)] for y in range(n)]
        check(f"T={T}: w is a probability vector for every (y,z)", all(sum(w[y][z]) == 1 for y in range(n) for z in range(n)))
        check(f"T={T}: marginal of x_0 from (y,z,w) equals Tr-law", all(sum(Pyz[y][z] * w[y][z][v] for y in range(n) for z in range(n)) == pi[v] for v in range(n)))
        c = [[sum(Pyz[y][z] * w[y][z][v] * w[y][z][u] for y in range(n) for z in range(n)) for u in range(n)] for v in range(n)]
        check(f"T={T}: coefficients c(v,v') >= 0, sum to 1, c(v,v') <= P(x_0=v)",
              all(x >= 0 for r in c for x in r) and sum(map(sum, c)) == 1 and all(c[v][u] <= pi[v] for v in range(n) for u in range(n)))
        sT = sum(c[v][v] for v in range(n))
        # all 2^10 sign functions
        vals = []; means2 = []
        for f in product((-1, 1), repeat=n):
            vals.append(sum(c[v][u] * f[v] * f[u] for v in range(n) for u in range(n)))
            means2.append(sum(pi[v] * f[v] for v in range(n)) ** 2)
        mean = sum(vals) / len(vals)
        var = sum((x - mean) ** 2 for x in vals) / len(vals)
        check(f"T={T}: average over f of E m^2 equals s_T = E sum_v w(v)^2", mean == sT)
        check(f"T={T}: variance over f equals 2 sum_(v!=v') c^2", var == 2 * sum(c[v][u] ** 2 for v in range(n) for u in range(n) if u != v))
        check(f"T={T}: variance over f <= 2 max_v P(x_0=v)", var <= 2 * max(pi))
        check(f"T={T}: average over f of (E f(x_0))^2 = sum pi^2 <= max pi", sum(means2) / len(means2) == sum(x * x for x in pi) <= max(pi))
        # Cauchy-Schwarz line of step 3 with arbitrary set-valued S(y,z)
        good = True
        for trial in range(40):
            S = [[set(v for v in range(n) if random.random() < random.choice((0.1, 0.3, 0.6))) for z in range(n)] for y in range(n)]
            for B in (1, 2, 3, 5, 10):
                lhs = sT
                pr = sum(Pyz[y][z] * sum(w[y][z][v] for v in S[y][z]) for y in range(n) for z in range(n) if len(S[y][z]) <= B)
                good = good and (lhs >= pr * pr / B)
        check(f"T={T}: s_T >= P(x_0 in S, |S|<=B)^2 / B for 40 random set maps S and B in (1,2,3,5,10)", good)
        # monotonicity of E m^2 in T for one fixed f
        Q0 = sum(c[v][u] * f0[v] * f0[u] for v in range(n) for u in range(n))
        if prevQ is not None:
            check(f"T={T}: E m_T^2 <= E m_(T-1)^2 for the fixed f", Q0 <= prevQ)
        prevQ = Q0
        print(f"    s_T = {float(sT):.6f}   E m^2 (fixed f) = {float(Q0):.6f}   Var_f = {float(var):.3e}   2 max pi = {float(2*max(pi)):.3f}")

def brute(L, T):
    # full enumeration of the periodic chain: the formula for E[f(x_0) | x_-T, x_T] and for E m^2
    print(f"Brute force over all {n}^{L} configurations, T={T}")
    Ki = [[int(K[i][j] * 36) for j in range(n)] for i in range(n)]
    f = [random.choice((-1, 1)) for _ in range(n)]
    num = {}; den = {}; Zb = 0
    for s in product(range(n), repeat=L):
        wgt = 1
        for i in range(L): wgt *= Ki[s[i]][s[(i + 1) % L]]
        key = (s[(-T) % L], s[T]); num[key] = num.get(key, 0) + wgt * f[s[0]]; den[key] = den.get(key, 0) + wgt; Zb += wgt
    Em2_brute = sum(Fr(num[k] * num[k], den[k]) for k in den) / Zb
    P = powers(L); Z = sum(P[L][v][v] for v in range(n))
    Em2 = 0
    for y in range(n):
        for z in range(n):
            m = sum(P[T][y][v] * P[T][v][z] * f[v] for v in range(n)) / P[2 * T][y][z]
            Em2 += P[2 * T][y][z] * P[L - 2 * T][z][y] / Z * m * m
            check_m = Fr(num[(y, z)], den[(y, z)]) == m
            if not check_m: print("   mismatch at", y, z)
    check(f"L={L},T={T}: E m^2 from the heat-kernel formula equals brute force", Em2 == Em2_brute)

run(12, (1, 2, 3, 4, 5))
run(8, (1, 2, 3))
brute(6, 1)
brute(6, 2)
print("ALL CHECKS PASS" if ok_all else "SOME CHECK FAILED")
sys.exit(0 if ok_all else 1)
