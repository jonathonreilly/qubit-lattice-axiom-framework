# Check 2556, test T3. EXACT rational arithmetic on full configuration spaces. A finite example is a guide, never a proof step.
# Purpose: U1 step 4 says that PLAN (3)-(8), hence (2), hold for a nearest-neighbour column law with sites in place of links.
# One column on a time circle of L sites (cells = sites), n states, weight prod_i Kt(s_i, s_{i+1}) with Kt symmetric positive.
# Mark F = f(x_0) - E f(x_0).  Shells X(1) = {-R1,+R1}, X(2) = {-R2,+R2}.  Leaf boxes of w sites, one per origin.
# Sweep Q: every leaf projection once, in the order of a greedy proper colouring of the conflict graph (intersect or share a bond).
# Hierarchy: interval lengths lens[0]=L > lens[1] > ... > lens[-1]=w; the children of a parent are its two end subintervals
# (first split of the full circle: half a period apart); all origins are averaged BEFORE the positive part and the division.
# Tested, all exactly:
#   (3)  E[F | X(j)] = P_{inside j} F,  f_2 = P_{inside 2} f_1,  ||f_1 - f_2||^2 = q_1 - q_2
#   (4)  <h, f_2> = q_2,  q_2 <= ||h||^2 <= q_1,  E h = 0            (h = Q f_1)
#   (5)  sum_B V_B(h) <= d^2 (q_1 - ||h||^2)
#   (6)  <z,U+V> = |U|^2+|V|^2 at every origin; V_A+V_B = 2 V_D - (|U|^2+|V|^2); S^2 <= v (S + 2c) after averaging
#   (7)  2v - S >= (1-r)^2 v
#   (8)  mean_o V_A = mean_o V_B = v_{s+1};  v_s (1-r_s)^2 <= 2 v_{s+1}
#   chain and (2):  ||h||^2 <= prod_s [2 (1-r_s)^-2] v_leaf ;  q_2 <= Gamma d^2 prod_s (1-r_s)^-2 (q_1 - q_2)/w,  Gamma = prod 2 lens[s+1]/lens[s]
# Failure condition, fixed before the run: any printed check is False.
from fractions import Fraction as Fr
from itertools import product
import sys, time
ok_all = True
def check(name, cond):
    global ok_all
    ok_all = ok_all and bool(cond)
    print(f"  {name}: {bool(cond)}", flush=True)

def run(title, n, L, Kt, f, w, R1, R2, lens):
    t0 = time.time()
    print(f"{title}: n={n} states, L={L} sites, {n**L} configurations, w={w}, R1={R1}, R2={R2}, lengths {lens}", flush=True)
    N = n ** L
    pw = [n ** (L - 1 - i) for i in range(L)]
    cfgs = list(product(range(n), repeat=L))
    W = []
    for s in cfgs:
        x = 1
        for i in range(L): x *= Kt[s[i]][s[(i + 1) % L]]
        W.append(x)
    Z = sum(W)
    def ip(g, h): return sum(wt * a * b for wt, a, b in zip(W, g, h)) / Z
    def cond(h, keep):
        # conditional expectation given the sites in `keep`; the key is the part of the index carried by those sites
        keep = sorted(set(k % L for k in keep))
        drop = [i for i in range(L) if i not in keep]
        num = {}; den = {}; keys = []
        if len(keep) <= len(drop):
            kp = [(i, pw[i]) for i in keep]
            for idx, s in enumerate(cfgs):
                key = 0
                for i, p in kp: key += s[i] * p
                keys.append(key)
        else:
            dp = [(i, pw[i]) for i in drop]
            for idx, s in enumerate(cfgs):
                key = idx
                for i, p in dp: key -= s[i] * p
                keys.append(key)
        for idx, key in enumerate(keys):
            num[key] = num.get(key, 0) + W[idx] * h[idx]; den[key] = den.get(key, 0) + W[idx]
        val = {k: Fr(num[k]) / den[k] for k in num}
        return [val[k] for k in keys]
    def P(h, D):                      # conditional expectation given all sites outside D
        Dm = set(d % L for d in D)
        return cond(h, [i for i in range(L) if i not in Dm])
    def sub(g, h): return [a - b for a, b in zip(g, h)]
    Ef = sum(W[idx] * f[s[0]] for idx, s in enumerate(cfgs)) / Fr(Z)
    F = [f[s[0]] - Ef for s in cfgs]
    inside = lambda R: [i for i in range(-R + 1, R)]
    f1 = cond(F, [-R1, R1]); f2 = cond(F, [-R2, R2])
    q1 = ip(f1, f1); q2 = ip(f2, f2)
    check("(3) E[F | X(1)] = P_inside(1) F and E[F | X(2)] = P_inside(2) F", f1 == P(F, inside(R1)) and f2 == P(F, inside(R2)))
    check("(3) f_2 = P_inside(2) f_1 and ||f_1 - f_2||^2 = q_1 - q_2", f2 == P(f1, inside(R2)) and ip(sub(f1, f2), sub(f1, f2)) == q1 - q2)
    # sweep
    boxes = [[o + t for t in range(w)] for o in range(L)]
    def conflict(o1, o2):
        dd = (o1 - o2) % L; dd = min(dd, L - dd)
        return o1 != o2 and dd <= w
    colour = {}
    for o in range(L):
        used = {colour[p] for p in colour if conflict(o, p)}
        c = 0
        while c in used: c += 1
        colour[o] = c
    d = max(sum(1 for p in range(L) if conflict(o, p)) for o in range(L))
    order = sorted(range(L), key=lambda o: (colour[o], o))
    check(f"colouring proper with at most d+1 colours (d={d}, colours={max(colour.values())+1})",
          all(colour[o] != colour[p] for o in range(L) for p in range(L) if conflict(o, p)) and max(colour.values()) <= d)
    h = f1; loss = Fr(0)
    for o in order:
        h2 = P(h, boxes[o]); e = sub(h, h2); loss += ip(e, e); h = h2
    H = ip(h, h)
    check("sum of squared increments of the sweep = q_1 - ||h||^2", loss == q1 - H)
    check("(4) <h, f_2> = q_2, q_2 <= ||h||^2 <= q_1, E h = 0", ip(h, f2) == q2 and q2 <= H <= q1 and sum(wt * a for wt, a in zip(W, h)) == 0)
    VB = [H - ip(*(lambda p: (p, p))(P(h, boxes[o]))) for o in range(L)]
    check(f"(5) sum_B V_B(h) <= d^2 (q_1 - ||h||^2)   [ratio {float(sum(VB) / (d * d * (q1 - H))) if q1 != H else 0:.4f}]", sum(VB) <= d * d * (q1 - H))
    # hierarchy
    nl = len(lens); v = []; r = []; allok6 = True; allok8 = True
    for s in range(nl - 1):
        par, ch = lens[s], lens[s + 1]
        off = L // 2 if s == 0 else par - ch
        vs = Fr(0); cs = Fr(0); Ss = Fr(0); mA = Fr(0); mB = Fr(0)
        for o in range(L):
            Dset = [o + t for t in range(par)]; A = [o + t for t in range(ch)]; B = [o + off + t for t in range(ch)]
            assert set(x % L for x in A) <= set(x % L for x in Dset) and set(x % L for x in B) <= set(x % L for x in Dset)
            PD = P(h, Dset) if par < L else [Fr(0)] * N      # full circle: P_D h = E h = 0
            PA = P(h, A); PBh = P(h, B)
            z = sub(h, PD); U = sub(PBh, PD); V = sub(PA, PD)
            vD = ip(z, z); uu = ip(U, U); vv = ip(V, V); uv = ip(U, V)
            VA = ip(sub(h, PA), sub(h, PA)); VBb = ip(sub(h, PBh), sub(h, PBh))
            allok6 = allok6 and ip(z, [a + b for a, b in zip(U, V)]) == uu + vv and VA + VBb == 2 * vD - (uu + vv) and uv <= vD
            vs += vD / L; cs += uv / L; Ss += (uu + vv) / L; mA += VA / L; mB += VBb / L
        rs = (max(cs, 0) / vs) if vs != 0 else Fr(0)
        allok6 = allok6 and Ss * Ss <= vs * (Ss + 2 * cs) and (2 * vs - Ss) >= (1 - rs) ** 2 * vs and rs <= 1
        v.append(vs); r.append(rs)
        allok8 = allok8 and mA == mB
        v_next = mA
        if s == nl - 2:
            allok8 = allok8 and v_next == sum(VB) / L
        if s > 0:
            allok8 = allok8 and prev_next == vs
        prev_next = v_next
        allok8 = allok8 and vs * (1 - rs) ** 2 <= 2 * v_next
        print(f"    level {s}: parent {par}, child {ch}: v={float(vs):.6e}  mean Re<U,V>={float(cs):+.6e}  r={float(rs):.6f}  v_next/v={float(v_next/vs) if vs else 0:.4f}", flush=True)
    check("(6),(7) at every level, with the identities at every origin", allok6)
    check("(8) at every level: the two child averages agree with v_{s+1}, and v_s (1-r_s)^2 <= 2 v_{s+1}", allok8)
    check("v_0 = ||h||^2", v[0] == H)
    if all(x < 1 for x in r):
        prod = Fr(1)
        for x in r: prod *= 2 / (1 - x) ** 2
        vleaf = sum(VB) / L
        check("chain: ||h||^2 <= prod_s [2 (1-r_s)^-2] v_leaf", H <= prod * vleaf)
        Gamma = Fr(1)
        for s in range(nl - 1): Gamma *= Fr(2 * lens[s + 1], lens[s])
        e2S = Fr(1)
        for x in r: e2S *= 1 / (1 - x) ** 2
        rhs = Gamma * d * d * e2S * (q1 - q2) / w
        check(f"(2): q_2 <= Gamma d^2 e^(2S) (q_1 - q_2)/w   [q_2={float(q2):.5e}, rhs={float(rhs):.5e}, Gamma={float(Gamma):.4f}, e^(2S)={float(e2S):.4f}]", q2 <= rhs)
    else:
        print("    some r_s = 1: (8) is not used at that level and (2) is empty", flush=True)
    print(f"    q_1={float(q1):.6e} q_2={float(q2):.6e} ||h||^2={float(H):.6e}   time {time.time()-t0:.1f}s", flush=True)

def sq(M):
    n = len(M)
    return [[sum(M[i][k] * M[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

# instance 1: weighted triangle, kernel (2I + A_w)^2, generic f
run("instance 1", 3, 10, sq([[2, 1, 2], [1, 2, 1], [2, 1, 2]]), [1, -1, 3], 1, 1, 4, [10, 7, 5, 3, 2, 1])
# instance 2: walk on K4 with kernel (3I + A)^2 (the U1 type of law on the smallest 3-regular graph), sign function f
run("instance 2", 4, 8, sq([[3, 1, 1, 1], [1, 3, 1, 1], [1, 1, 3, 1], [1, 1, 1, 3]]), [1, -1, -1, 1], 1, 1, 3, [8, 6, 4, 2, 1])
# instance 3: two states, boxes of two sites (overlapping, non-commuting), longer circle
run("instance 3", 2, 18, [[5, 2], [2, 3]], [1, -1], 2, 1, 7, [18, 12, 8, 5, 3, 2])
print("ALL CHECKS PASS" if ok_all else "SOME CHECK FAILED")
sys.exit(0 if ok_all else 1)
