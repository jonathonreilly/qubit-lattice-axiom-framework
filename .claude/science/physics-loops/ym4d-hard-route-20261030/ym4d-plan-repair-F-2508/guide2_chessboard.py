# GUIDE ONLY (floating point; not a proof step).
# Checks Theorem 4 of repair.md on a ring with reflections through sites.
# Ring of L=8 spins, symmetric bond weight M(s,s'), cells = closed bonds {x,x+1}.
# Cell observable o_x(s_x,s_{x+1}) (2x2 table, not symmetric in general).
# Claim: Var(sum_x v_x O_x) <= sum_x v_x^2 chi_x,
#   chi_x = (1/L) Var( sum_j refl^j o_x placed in cell x+j ), refl swaps the two arguments for odd j.
import itertools, numpy as np
rng = np.random.default_rng(2508)
L = 8
confs = np.array(list(itertools.product([0, 1], repeat=L)))
worst = -1e9; ratio_max = 0.0
for trial in range(3000):
    Mb = np.exp(rng.normal(size=(2, 2)) * rng.uniform(0.2, 2.0)); Mb = (Mb + Mb.T) / 2   # symmetric positive bond weight
    wgt = np.ones(len(confs))
    for x in range(L):
        wgt *= Mb[confs[:, x], confs[:, (x + 1) % L]]
    wgt /= wgt.sum()
    tabs = rng.normal(size=(L, 2, 2)); v = rng.normal(size=L)
    tot = np.zeros(len(confs)); rhs = 0.0
    for x in range(L):
        tot += v[x] * tabs[x][confs[:, x], confs[:, (x + 1) % L]]
        per = np.zeros(len(confs))
        for j in range(L):
            a = confs[:, (x + j) % L]; b = confs[:, (x + j + 1) % L]
            per += tabs[x][a, b] if j % 2 == 0 else tabs[x][b, a]
        chi = (wgt @ per**2 - (wgt @ per)**2) / L
        rhs += v[x]**2 * chi
    lhs = wgt @ tot**2 - (wgt @ tot)**2
    worst = max(worst, (lhs - rhs) / (v @ v)); ratio_max = max(ratio_max, lhs / rhs)
print("max (lhs - rhs)/|v|^2 over 3000 random models:", worst)
print("max lhs/rhs:", ratio_max, "(<= 1 means no violation)")
