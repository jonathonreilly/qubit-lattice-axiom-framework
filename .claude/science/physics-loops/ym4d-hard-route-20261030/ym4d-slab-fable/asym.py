"""d -> infinity limits.  F(r, alpha) = lim_D D * L_{alpha D}(r D)  (scaling form of the floor)
and the asymptotic retained fraction  1 + off_b(alpha) - F(c/b, alpha)/(g1 log b)."""
import math, json
import numpy as np
import kernel
g1 = 11 / (3 * math.pi ** 2); KAP = 0.0881922
L = {n: kernel.L_n(n) for n in (48, 64, 96, 128, 192, 256)}
def F(r, alpha):
    out = []
    for D in (12, 16, 24, 32, 48, 64):
        n = alpha * D
        R = r * D
        if n in L and abs(R - round(R)) < 1e-9:
            R = int(round(R))
            out.append((D, D * (L[n][R] if R < n // 2 else 0.0)))
    return out
def extrap(seq):
    # two largest D, assume 1/D correction
    if len(seq) < 2: return seq[-1][1] if seq else float("nan")
    (D1, f1), (D2, f2) = seq[-2], seq[-1]
    return f2 + (f2 - f1) * D1 / (D2 - D1) if D2 != D1 else f2
off = {2: {4: -0.137, 8: -0.072}, 3: {4: -0.117, 8: -0.061}, 4: {4: -0.105, 8: -0.054}}
for b in (2, 3, 4):
    lb = g1 * math.log(b)
    for c in (1, 2, 3, 4):
        r = c / b
        s = "b=%d c=%d (R/D=%.3f): n=inf: %.3f" % (b, c, r, 1 - KAP * b / (c * lb))
        for alpha in (4, 8):
            seq = F(r, alpha)
            f = extrap(seq)
            s += " | alpha=%d: F=%.4f (from %s) rho_hi=%.3f" % (alpha, f, ",".join("%d:%.4f" % x for x in seq[-3:]), 1 + off[b][alpha] - f / lb)
        print(s)
print("threshold c*(b) = 3 kappa b /(g1 log b):", {b: round(3 * KAP * b / (g1 * math.log(b)), 3) for b in (2, 3, 4, 5, 6, 8, 16)})
print("ball threshold:", {b: round(3 * (1 / (3 * math.pi)) * b / (g1 * math.log(b)), 3) for b in (2, 3, 4, 5, 6, 8, 16)})
