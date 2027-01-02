# Referee test, part 2 (s = 1): free box 2 x 3 in D = 2 and chain of 4 in D = 1.
#  (8.2): d chi/dj <= (max degree) chi^2 <= 2D chi^2 ;  GHS: <B>_h concave for h >= 0 ;  E_free(h) >= E_free(0) - |X| chi h^2/2 ;
#  bound of (a): <phi_0^2> on the box is non-decreasing in j and >= pi^2/12 - 1/2.
import math, sys
from smallh import Sys, ground, meas, comb, dot

def chi_all(sy, j, m=24):
    E, Om = ground(sy, j, m=36)
    S = sy.S
    # sum_y int dt G(x;y,t) = 2 <phi_x Om, (h-E)^-1 B Om> by polarisation from the rows
    B = [1.0] * S
    out = []
    rB = sum(2 * w / e for e, w in meas(sy, Om, E, B, j, m))
    for x in range(S):
        f = [1.0] * S
        f[x] += 1.0
        rp = sum(2 * w / e for e, w in meas(sy, Om, E, f, j, m))
        g = [0.0] * S
        g[x] = 1.0
        r1 = sum(2 * w / e for e, w in meas(sy, Om, E, g, j, m))
        out.append((rp - rB - r1) / 2)
    phi2 = max(dot(comb(sy, Om, [1.0 if i == x else 0.0 for i in range(S)]), comb(sy, Om, [1.0 if i == x else 0.0 for i in range(S)])) for x in range(S))
    return E, out, rB, phi2

def run(name, sy, D, js, N):
    print(name, "(D=%d, %d sites, %d levels per site)" % (D, sy.S, N))
    prev = None
    d = 0.02
    for j in js:
        E, c, tot, p2 = chi_all(sy, j)
        E2, c2, tot2, _ = chi_all(sy, j + d)
        chi, chi2 = max(c), max(c2)
        lhs = 1 / chi - 1 / chi2
        rhs = 2 * D * d
        rows = [(1 / a - 1 / b) / d for a, b in zip(c, c2)]
        print("  j=%.2f chi=%.5f  (1/chi(j) - 1/chi(j+d))/d = %.4f <= 2D = %d  %s ; <phi^2>max=%.5f ; rows %s"
              % (j, chi, lhs / d, 2 * D, "ok" if lhs <= rhs else "VIOLATED", p2, " ".join("%.3f" % r for r in rows)))
        # field dependence
        hs = [0.0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.6]
        Es, Ms = [], []
        for h in hs:
            e, v = ground(sy, j, h, 36)
            Es.append(e)
            b = comb(sy, v, [1.0] * sy.S)
            Ms.append(dot(v, b))
        slopes = [(Ms[i + 1] - Ms[i]) / (hs[i + 1] - hs[i]) for i in range(len(hs) - 1)]
        conc = all(slopes[i + 1] <= slopes[i] + 1e-7 for i in range(len(slopes) - 1))
        low = all(Es[i] >= Es[0] - sy.S * chi * hs[i] ** 2 / 2 - 1e-9 for i in range(len(hs)))
        print("      <B>_h: %s  concave: %s ;  slope at 0 = %.4f vs sum_xy int G = %.4f ; E(h) >= E(0) - |X| chi h^2/2: %s"
              % (" ".join("%.4f" % m for m in Ms), "ok" if conc else "VIOLATED", slopes[0], tot, "ok" if low else "VIOLATED"))
        sys.stdout.flush()

if __name__ == "__main__":
    N = 5
    run("chain of 4", Sys(4, [(0, 1), (1, 2), (2, 3)], N), 1, (0.0, 0.5, 1.0, 1.5), N)
    N = 3
    # 2 x 3 box: sites (x,y) -> x + 2 y
    bonds = [(0, 1), (2, 3), (4, 5), (0, 2), (2, 4), (1, 3), (3, 5)]
    run("free box 2 x 3", Sys(6, bonds, N), 2, (0.0, 0.3, 0.6, 0.9), N)
