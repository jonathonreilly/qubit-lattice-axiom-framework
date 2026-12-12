"""Check the one-axis alias identities of row 1883 (float, random points), and
the bound 0 < S2(A,-nu) <= 8/(5A) for A >= 1, 0 < nu <= 11/4 (grid)."""
import cmath, math, random
rng = random.Random(1)
worst = 0.0
for _ in range(2000):
    A = rng.uniform(0, 12)
    k = complex(rng.uniform(-math.pi, math.pi), rng.uniform(-1.5, 1.5))
    g = 2 - 2*cmath.cos(k)
    xs = [2 - 2*cmath.cos((k + 2*math.pi*j)/3) for j in (0, 1, -1)]
    ws = [1 - x/3 for x in xs]
    P = A*(A+3)**2 + g
    s2 = sum(w**2/(A+x) for w, x in zip(ws, xs))
    s4 = sum(w**4/(A+x) for w, x in zip(ws, xs))
    r2 = ((A+3)**2 - (A+4)*g/3)/P
    r4 = (27*(A+3)**2 - (4*(A+3)**2 + 3*(A+6))*g + g*g)/(27*P)
    alt = -(A+4)/3 + (A+3)**2*(1 + A*(A+4)/3)/P
    rel = A*s4 - (1 - 4*g/27 - g*s2/9)
    cub = [x*(3-x)**2 - g for x in xs]
    four = sum((3-x)**4 for x in xs) - (81 - 12*g)
    for e in (s2-r2, s4-r4, s2-alt, rel, *cub, four):
        worst = max(worst, abs(e)/(1+abs(s2)+abs(s4)))
print("max relative residual of S2, S4, alt form, A*S4 relation, cubic, quartic:", worst)
# bound on high transverse terms
mx = 0.0
for i in range(1, 400):
    A = 1 + i*0.05
    for jn in range(1, 276):
        nu = jn*0.01
        val = A*((A+3)**2 - (A+4)*(-nu)/3)/(A*(A+3)**2 - nu)
        assert val > 0
        mx = max(mx, val)
print("max A*S2(A,-nu) over A in [1,21], nu in (0,2.75]:", mx, "(claim < 8/5)")
print("check (A+4)/(A+3)^2 <= 5/16 at A=1:", 5/16, " and [1+5nu/48]/[1-nu/16] at nu=11/4:", (1+5*2.75/48)/(1-2.75/16))
