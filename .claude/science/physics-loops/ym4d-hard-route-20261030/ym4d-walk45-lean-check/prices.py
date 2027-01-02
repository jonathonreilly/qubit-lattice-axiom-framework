"""Exact-fraction recomputation of the two certificates from Tables.lean counts (own code)."""
from fractions import Fraction as F
from math import factorial
import lean_data as L
c0, c1, c2, c3 = L.counts
# per-node numbers indexed by half-length i (length 2i), i = 1..11 / 1..10
O = {i: 4*c0[i-1][0] + 2*c1[i-1][0] for i in range(1, 12)}
B = {i: 4*c2[i-1][0] + 2*c3[i-1][0] for i in range(1, 11)}
G = {i: 4*c2[i-1][1] + 2*c3[i-1][1] for i in range(1, 11)}
def Dr(r, V): return 6*5**r + 16*sum((r-i)*5**(r-i-1)*V[i] for i in range(2, r))
D12, D11 = Dr(12, O), Dr(11, B)
print("O_i:", [O[i] for i in range(1,12)]); print("B_i:", [B[i] for i in range(1,11)]); print("G_i:", [G[i] for i in range(1,11)])
print("D12(O) =", D12, "(Lean 52213455096838)", D12 == 52213455096838)
print("D11(B) =", D11, "(Lean 17928105998)", D11 == 17928105998)
# identity with exact (row 2173) per-node counts
Cex = dict(zip(range(2,12), [4,168,1428,29440,536620,10214792,201791412,4074316800,83958339444,1759190873352]))
N0ex = dict(zip(range(2,12), [0,24,4,360,2808,22008,184724,1622976,14039440,123469456]))
print("identity, exact C, r=12:", Dr(12, Cex), "vs row 2173 48833590184422", Dr(12, Cex) == 48833590184422)
for r, tot in ((8,4809158),(9,31845214),(10,224190806),(11,1670408750)):
    print("identity, exact N0, r=%d:" % r, Dr(r, N0ex), "vs row 2173", tot, Dr(r, N0ex) == tot)
print("quotient >= exact: O", all(O[i] >= Cex[i] for i in range(2,12)), " B", all(B[i] >= N0ex[i] for i in range(2,11)))

def bessel_ratio_bounds(z, terms=60):
    # I_nu(z) = sum_k (z/2)^{2k+nu}/(k!(k+nu)!) ; ratio I2/I1 with rigorous tail bounds
    def partial(nu): return sum(F(z/2)**(2*k+nu) / (factorial(k)*factorial(k+nu)) for k in range(terms))
    def tail(nu):  # next term times geometric factor (ratio of successive terms <= (z/2)^2/(terms*(terms+nu)) < 1/2)
        t = F(z/2)**(2*terms+nu) / (factorial(terms)*factorial(terms+nu)); return 2*t
    i1l, i2l = partial(1), partial(2)
    return i2l/(i1l+tail(1)), (i2l+tail(2))/i1l
def exp_neg_bounds(y, terms=30):
    s = sum((-y)**k/F(factorial(k)) for k in range(terms))   # alternating, terms decreasing for y<1
    t = y**terms/F(factorial(terms))
    return s - t, s + t
def cert(beta, x, c, label):
    print("\n==", label, "beta0 =", beta, "x =", x, "c =", c)
    t0 = 1 + beta**2/24; rho = F(2,3)*t0; alpha = 1 - 3*(1-rho)/625; kappa = 2 + F(7,10)*(1+rho)
    w = 25*x**2; assert alpha*w**3 < 1
    T = (1+w+w*w)/(1-alpha*w**3)
    S = 2*sum(O[i]*x**(2*i) for i in range(2, 12)) + 2*D12*x**24*T
    Z = 2*sum(B[i]*x**(2*i) for i in range(2, 11)) + 2*D11*x**22*T
    H = 4*x**4 + 4*sum(G[i]*x**(2*i) for i in range(4, 11)) + 4*D11*x**22*T
    U = S - 48*x**6
    assert 2*U < 1
    P = Z + U*H/(1-2*U)
    b = x**14
    print("rho", rho, "kappa", kappa, "alpha", float(alpha))
    print("T=%.6f S=%.9f Z=%.9f H=%.9f U=%.9f P=%.12f 2U=%.7f" % tuple(map(float,(T,S,Z,H,U,P,2*U))))
    print("96x^2<=4:", 96*x**2 <= 4, "  cube<=S:", 48*x**6 <= S)
    gap = c - b - P
    print("c - x^14 - P =", float(gap), " >= table lower bound?")
    # note's r_hi and E_lo
    z = beta; q = z/12
    for j in (4,3,2,1): q = z/(2*(j+1) + z*q)
    y = kappa*c; Elo = 1 - y + y**2/2 - y**3/6
    rlo, rhi_true = bessel_ratio_bounds(z)
    elo, ehi = exp_neg_bounds(y)
    print("r_hi(note) =", float(q), " true r in [%.15f, %.15f]" % (float(rlo), float(rhi_true)), " r_hi>=true r:", q >= rhi_true)
    print("E_lo =", float(Elo), " true e^-y in [%.15f,%.15f]" % (float(elo), float(ehi)), " E_lo<=e^-y:", Elo <= elo)
    print("note fugacity margin x*E_lo - r_hi =", float(x*Elo - q), "  true margin x e^-y - r >", float(x*elo - rhi_true))
    return dict(gap=gap, twoU=2*U, rhi=q, Elo=Elo, fmargin=x*Elo-q)
m1 = cert(F(4,5), F(991,5000), F(26541,5000000), "main")
m2 = cert(F(800053,10**6), F(4955413,25000000), F(2667067453,500000000000), "extra")
tab = {"main": (6085368, 12091073886, 194871275771, 983266230292, 2654052),
       "extra": (987, 7497265, 194883532378, 983185154671, 2671694)}
for nm, m in (("main", m1), ("extra", m2)):
    pg, fg, ru, el, tu = tab[nm]
    print(nm, "table: gap>", m["gap"] > F(pg,10**15), " fug>", m["fmargin"] > F(fg,10**15),
          " r_hi<", m["rhi"] < F(ru,10**12), " E_lo>", m["Elo"] > F(el,10**12), " 2U<", m["twoU"] < F(tu,10**7))
    print("   gap*1e15 =", float(m["gap"]*10**15), " fmargin*1e15 =", float(m["fmargin"]*10**15),
          " r_hi*1e12 =", float(m["rhi"]*10**12), " E_lo*1e12 =", float(m["Elo"]*10**12), " 2U*1e7 =", float(m["twoU"]*10**7))
