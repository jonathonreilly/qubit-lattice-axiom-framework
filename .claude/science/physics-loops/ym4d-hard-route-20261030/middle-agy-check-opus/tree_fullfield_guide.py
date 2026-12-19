"""Exact check (Fractions, stdlib only) of the constrained tree energy of the
4D L_c=2 cell-averaged abelian block with ALL fine link variables free.
agy Theorem 3.2(2) minimises only over a_2(x_1). Fine torus: direction 1 has
2*N1c sites, directions 0,2,3 have 2 sites (coarse period 1 there loses
nothing: the problem is convex and its constraints are invariant under coarse
translations in 0,2,3, so an invariant minimiser exists).
Energy at beta=1: (1/2) sum_p curl_p^2. Coarse: (1/2) sum_P curl_P^2."""
import itertools
from fractions import Fraction as F

def rref_solve(M):
    """Solve augmented system M (list of rows, last column rhs); free vars = 0."""
    M = [row[:] for row in M]
    nr, nc = len(M), len(M[0]) - 1
    piv_cols, r = [], 0
    for c in range(nc):
        p = next((i for i in range(r, nr) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(nr):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv_cols.append(c); r += 1
        if r == nr:
            break
    for i in range(r, nr):
        assert M[i][-1] == 0, "inconsistent KKT system"
    x = [F(0)] * nc
    for i, c in enumerate(piv_cols):
        x[c] = M[i][-1]
    return x

def run(N1c, H2):
    Ls = [2, 2 * N1c, 2, 2]
    sites = list(itertools.product(*[range(L) for L in Ls]))
    idx = {}
    for s in sites:
        for mu in range(4):
            idx[(s, mu)] = len(idx)
    n = len(idx)
    def sh(s, mu):
        t = list(s); t[mu] = (t[mu] + 1) % Ls[mu]; return tuple(t)
    Q = [[F(0)] * n for _ in range(n)]
    for s in sites:
        for mu in range(4):
            for nu in range(mu + 1, 4):
                terms = [(idx[(s, mu)], 1), (idx[(sh(s, mu), nu)], 1),
                         (idx[(sh(s, nu), mu)], -1), (idx[(s, nu)], -1)]
                for i, a in terms:
                    for j, b in terms:
                        Q[i][j] += a * b
    Cs, b = [], []
    Lc = [L // 2 for L in Ls]
    for z in itertools.product(*[range(L) for L in Lc]):
        for mu in range(4):
            r = [F(0)] * n
            for y in itertools.product(range(2), repeat=4):
                if y[mu] != 0:
                    continue
                x = tuple(2 * z[k] + y[k] for k in range(4))
                r[idx[(x, mu)]] += F(1, 8)
                r[idx[(sh(x, mu), mu)]] += F(1, 8)
            Cs.append(r); b.append(H2[z[1]] if mu == 2 else F(0))
    m = len(b)
    K = [Q[i] + [Cs[k][i] for k in range(m)] + [F(0)] for i in range(n)]
    K += [Cs[k] + [F(0)] * m + [b[k]] for k in range(m)]
    sol = rref_solve(K)
    a = sol[:n]
    for k in range(m):
        assert sum(Cs[k][i] * a[i] for i in range(n)) == b[k]
    E = F(1, 2) * sum(a[i] * Q[i][j] * a[j] for i in range(n) for j in range(n) if Q[i][j])
    E_fine = E / F(len(sites), 16)
    E_coarse = sum(F(1, 2) * (H2[(z + 1) % N1c] - H2[z]) ** 2 for z in range(N1c)) / N1c
    return E_fine, E_coarse

for N1c, H2, label in [(2, [F(-1, 4), F(1, 4)], "R=1 q=pi"),
                       (4, [F(-1, 2), F(0), F(1, 2), F(0)], "R=2 q=pi/2")]:
    Ef, Ec = run(N1c, H2)
    print(f"{label}: E_fine/site = {Ef}, E_coarse/site = {Ec}, ratio = {Ef / Ec}")
