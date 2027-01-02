"""Own exact-fraction recomputation of row 2178's endpoint from the note's formulas,
using my own DP tables (tables.json, equal to returns.tsv) and row 2174's Tables.lean counts."""
import json, sys
from fractions import Fraction as F
sys.path.insert(0, "../py")
import lean_data as LD
tab = json.load(open("tables.json")); O, M, C = tab["O"], tab["M"], tab["C"]
c0, c1, c2, c3 = LD.counts
ord74 = lambda i: 4*c0[i-1][0] + 2*c1[i-1][0]       # row 2174 ordinary, length 2i, i<=11
zero74 = lambda i: 4*c2[i-1][0] + 2*c3[i-1][0]      # zero-bin, i<=10
peak74 = lambda i: 4*c2[i-1][1] + 2*c3[i-1][1]      # all-bin max, i<=10
def Lj(kind, j):
    flat = 4 if j % (4 if kind == "M" else 2) == 0 else 0
    six = 0
    if j % 3 == 0: six = 168 if (kind == "O" or j % 6 == 0) else 24
    return flat + six
def Dsub(kind, i): return 4*sum(5**(i-j-1)*Lj(kind, j) for j in range(2, i))
o = {}; z = {}; v = {}
for i in range(2, 29):
    raw = O[2*i] - Dsub("O", i); assert raw >= 0
    o[i] = min(raw, ord74(i)) if i <= 11 else raw
for i in range(2, 24):
    zm = M[2*i] - Dsub("M", i); vc = C[2*i] - Dsub("C", i); assert zm >= 0 and vc >= 0
    z[i] = min(zm, o[i]); z[i] = min(z[i], zero74(i)) if i <= 10 else z[i]
    v[i] = min(vc, o[i])
Wd = lambda i: 0 if 2*i < 26 else 240*F(8)**(2*i)*F(4,25)**26
def d(V, r): return 6*F(5)**r + 16*sum((r-j)*F(5)**(r-j-1)*V[j] for j in range(2, r)) + 5*Wd(r)
def f(V, i): return min(V[i] + Wd(i), d(V, i))
beta0 = F(808825368, 10**9); x = F(199876962, 10**9); c = F(4700771602, 10**12)
rho = F(687, 1000); p = F(21, 1000); Q = F(137, 100)
C0 = Q + 1/(1-rho); t = 1 - p/C0
w = 25*x*x
assert w*t*t < 1
T = sum(w**j for j in range(5)) + w**5/(1 - w*t*t)
def A(V, r): return 2*(sum(f(V, i)*x**(2*i) for i in range(2, r)) + d(V, r)*x**(2*r)*T)
ro, rm, rc = 29, 24, 24
U = A(o, ro) - 48*x**6
Z = A(z, rm)
Cc = min(U, A(v, rc) - 48*x**6)
H = 4*(sum(peak74(i)*x**(2*i) for i in range(4, 11)) + sum(d(z, i)*x**(2*i) for i in range(11, rm)) + d(z, rm)*x**(2*rm)*T)
J = min(U, 2*(sum(min(f(o, i) - (24 if i == 3 else 0), d(v, i))*x**(2*i) for i in range(2, rc)) + d(v, rc)*x**(2*rc)*T))
P = Z + U*(H + 32*x**6)/(1 - 2*U) + (4*x**4 - 32*x**6)*(Cc + 2*U*J/(1 - 2*U))
kappa = 2 + F(7, 10)*(1 + rho)
y = kappa*c
Elo = 1 - y + y**2/2 - y**3/6
def bessel_hi(z):
    q = z/12
    for j in (4, 3, 2, 1): q = z/(2*(j+1) + z*q)
    return q
rhi = bessel_hi(beta0)
t017 = 1 + F(17,20)**2/24
print("t =", float(t), " T =", float(T))
for nm, val in (("U", U), ("Z", Z), ("C", Cc), ("H", H), ("J", J), ("P", P)): print(nm, "=", float(val))
print("2U =", float(2*U), " 2U < 295/1000:", 2*U < F(295, 1000))
print("rho(17/20) = 2t0/3 =", float(2*t017/3), " <= 687/1000:", 2*t017/3 <= rho)
print("8x^2<1:", 8*x*x < 1, " 0<kappa c<1:", 0 < y < 1)
print("c - P - x^14 =", float(c - P - x**14), " > 1e-12:", c - P - x**14 > F(1, 10**12))
print("x*Elo - r_hi =", float(x*Elo - rhi), " > 3e-11:", x*Elo - rhi > F(3, 10**11))
print("r_hi =", float(rhi), " Elo =", float(Elo))
# which branch of each min is active, for the record
print("C uses U?", Cc == U, " J uses U?", J == U)
print("pieces of U: finite", float(2*sum(f(o,i)*x**(2*i) for i in range(2,29))), " tail", float(2*d(o,29)*x**58*T))
print("winding part of U finite:", float(2*sum(Wd(i)*x**(2*i) for i in range(13,29))))
json.dump({k: str(vv) for k, vv in dict(U=U, Z=Z, C=Cc, H=H, J=J, P=P, T=T).items()}, open("price.json", "w"))
