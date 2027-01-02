"""Exact arithmetic replay for row 1902 (Fractions only)."""
from fractions import Fraction as F
ok = lambda name, c: print(("OK   " if c else "FAIL ") + name)
def BJ(alpha, m, d, J):  # (2)
    N = 3 ** J
    return alpha * (m + 2) * F(N) ** (d - 4) * F(2, d) * (1 - F(1, N ** d))
for m, val in ((3, F(100, 243)), (1, F(20, 81))):
    ok(f"m={m} ladder (alpha=1/6) = {val} 81^-j", all(BJ(F(1,6),m,4,j+1)-BJ(F(1,6),m,4,j) == val*F(1,81**j) for j in range(5)))
ok("sums 5/12, 1/4", (val:=F(100,243))*F(81,80)==F(5,12) and F(20,81)*F(81,80)==F(1,4))
T = lambda N: (1 - F(1, N**4)) / 4
ok("T_N = Wilson-geodesic U(1) quartic", T(3) == BJ(F(1,6),1,4,1) and T(9) == BJ(F(1,6),1,4,2))
ok("T9-T3 = 20/6561", T(9) - T(3) == F(20, 6561))
heat = F(3,2)**2 * (F(3,2)**3 - 1) * F(2,3)  # (3/2)^2 * int_0^1 (3/2-s/2)^2 ds
ok("(7) 57/16", heat == F(57,16))
intl = 4 * heat / (27 * 4)
ok("internal loss 19/144", intl == F(19,144))
C3lo = -2*F(1,9)*(F(3,32)+intl); C9lo = -2*(F(1,9)+F(1,729))*(F(1,8)+intl)
ok("C3 >= -65/1296", C3lo == F(-65,1296)); ok("C9 >= -(82/81)(37/648)", C9lo == -F(82,81)*F(37,648))
lo, hi = F(20,6561) + C9lo, F(20,6561) - C3lo
ok("(8) endpoints", (lo, hi) == (F(-5748,104976), F(5585,104976)))
ok("(8) inside (-1/18,1/18)", -F(1,18) < lo and hi < F(1,18))
ok("charged width 1789/104976", F(1,8) - F(5748+5585,104976) == F(1789,104976))
L, H = F(752295,10**6), F(796663,10**6)
ok("B2 window offsets", (H-F(1,16), L+F(1,16)) == (F(734163,10**6), F(814795,10**6)))
ok("B2 width 0.080632", F(1,8)-(H-L) == F(80632,10**6))
# 5D and K7 readings
N = lambda J: 3**J
ok("5D raw quartic difference", all((F(N(j+1))-F(1,N(j+1)**4))/3 - (F(N(j))-F(1,N(j)**4))/3 == F(2,3)*3**j + F(80,243)*F(1,81**j) for j in range(4)))
ok("5D via (2): (N - N^-4)/3", all(BJ(F(1,6),3,5,J) == (F(N(J)) - F(1,N(J)**4))/3 for J in range(4)))
a = F(4,13)
ok("K7 depth-one shift", BJ(a,3,4,2)-BJ(a,3,4,1) == F(800, 1053*81) and BJ(a,3,4,1)==F(5,2)*a*(1-F(1,81)))
# momentum check profile
for NN in (3, 9):
    for n in ([1] if NN == 3 else [1, 3]):
        r0 = (NN-1)//2
        wv = {r: F(3*(NN*NN+1) - 12*r*r, 2*NN*(NN*NN+2)) for r in range(-r0, r0+1)}
        ok(f"N={NN} profile cell sum 1", sum(wv.values()) == 1)
        ok(f"N={NN} boundary slope = (1) at z=-1", -wv[r0] - wv[-r0] == F(-6, NN*NN+2))
        # weight one balanced digit at mesh n by t^2-2/3; r = sum of digits
        import itertools as it
        digits = [3**u for u in range(len(str(NN))) ]
        J = {3: 1, 9: 2}[NN]
        tot = 0; cnt = 0
        for ds in it.product((-1,0,1), repeat=J):
            r = sum(dd * 3**u for u, dd in enumerate(ds))
            t = ds[{1: 0, 3: 1}[n]]
            tot += (F(t*t) - F(2,3)) * NN * wv[r]; cnt += 1
        ok(f"N={NN} n={n} relative row response", tot / cnt == F(-4*n*n, 3*(NN*NN+2)))
