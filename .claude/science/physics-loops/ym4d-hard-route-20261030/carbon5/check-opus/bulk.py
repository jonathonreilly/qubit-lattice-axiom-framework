"""Independent exact check (Opus) of the bulk 2L tables (2.13)-(2.18).
Convolution by near/far split, not by Kronecker packing. Reads the JSON tables only."""
import sys, json
from fractions import Fraction as Fr

def check(entry, beta, N_exp):
    P = entry["P_full"]; S = entry["S_scale"]
    cs = Fr(entry["cs"]); cc = Fr(entry["cc"]); x = Fr(beta) / 4
    pr = entry["profiles"]
    def full(prof):
        far, near = prof
        K = len(near)
        a = [Fr(far, S)] * P
        for t in range(K):
            a[t] = Fr(near[t], S)
            if t: a[P - t] = Fr(near[t], S)
        return a, Fr(far, S), K
    h = [full(pr["h%d" % i]) for i in range(4)]
    b, bfar, Kb = full(pr["rung"])
    z = [full(pr["z%d" % i]) for i in range(4)]
    K = max(Kb, max(v[2] for v in h), max(v[2] for v in z))
    def split(a, far):
        d = {}
        for t in list(range(K)) + list(range(P - K + 1, P)):
            if a[t] != far: d[t] = a[t] - far
        return d
    def conv(a, fa, c, fc):
        da, dc = split(a, fa), split(c, fc)
        sda = sum(da.values()); sdc = sum(dc.values())
        base = fa * fc * P + fa * sdc + fc * sda
        out = [base] * P
        for s, va in da.items():
            for u, vc in dc.items():
                out[(s + u) % P] += va * vc
        return out
    hh = [v[0] for v in h]; hf = [v[1] for v in h]
    m = [[hh[i][t] + b[t] for t in range(P)] for i in range(4)]
    mf = [hf[i] + bfar for i in range(4)]
    hm = [[Fr(0)] * P for _ in range(4)]
    for i in range(4):
        for j in range(4):
            c = conv(hh[j], hf[j], m[i ^ j], mf[i ^ j])
            for t in range(P): hm[i][t] += c[t]
    Sv = [[(1 if (i == 0 and t == 0) else 0) + hh[i][(t - 1) % P] + hh[i][(t + 1) % P] + hh[i ^ 3][t] + b[t] + hm[i][t]
           for t in range(P)] for i in range(4)]
    bad = 0
    for i in range(4):
        for t in range(P):
            if not hh[i][t] >= cs * Sv[i][t] + cc * Sv[i ^ 1][t]: bad += 1
    assert b[0] == 0
    for t in range(1, P):
        if not b[t] >= x * (b[t - 1] + b[(t + 1) % P] + sum(hh[i][t] for i in range(4))): bad += 1
    zz = [v[0] for v in z]; zf = [v[1] for v in z]
    assert zz[0][0] == 0
    W = [[cs * zz[i][t] + cc * zz[i ^ 1][t] for t in range(P)] for i in range(4)]
    Wf = [cs * zf[i] + cc * zf[i ^ 1] for i in range(4)]
    W[0][0] = Fr(0); W[1][0] = x * zz[1][0]
    mW = [[Fr(0)] * P for _ in range(4)]
    for i in range(4):
        for j in range(4):
            c = conv(m[j], mf[j], W[i ^ j], Wf[i ^ j])
            for t in range(P): mW[i][t] += c[t]
    for i in range(4):
        for t in range(P):
            if i == 0 and t == 0: continue
            if not zz[i][t] >= 1 + W[i][(t - 1) % P] + W[i][(t + 1) % P] + W[i ^ 3][t] + 2 * mW[i][t]: bad += 1
    H = sum(sum(r) for r in hh); B = sum(b)
    KN = W[1][0] + W[3][0]; KP = 4 * W[0][1]
    v = KP / KN
    T = (H + B * v) / (1 - H)
    q = KN * (1 + 2 * T)
    L = P; n = (L - 2) // 60
    eps = Fr(80, 2 ** n) + Fr(11520 * (L + 2), 2 ** N_exp)
    return dict(bad_rows=bad, H=float(H), B=float(B), v=float(v), q_circ=float(q), eps=float(eps),
                q_upper=float(q + eps), ok=(bad == 0 and H < 1 and 1 <= v <= 3 and q + eps < 1),
                margin_qcirc=float(1 - q))

if __name__ == "__main__":
    d = json.load(open(sys.argv[1]))
    print("0.504 :", check(d["Bulk_2L_504"], Fr(63, 125), 34))
    print("0.5041:", check(d["Bulk_2L_5041"], Fr(5041, 10000), 40))
