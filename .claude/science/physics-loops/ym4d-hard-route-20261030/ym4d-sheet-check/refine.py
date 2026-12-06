"""Extra: the 0.790988 refinement with my own exact side-6 counts (Fractions)."""
import json
from fractions import Fraction as Fr
from pricecheck import rho, kappa, alpha, W, Dwind, D8, exp_lower, r_bounds
C = {int(n): v['sel'][0] for n, v in json.load(open('counts.json'))['C'].items()}
D28 = {int(l): v['sel'][0] for l, v in json.load(open('counts.json'))['D'].items()}[28]
l = 28
x = Fr(49239, 250000)
w = 25 * x * x; t3 = alpha * w ** 3; T = (1 + w + w * w) / (1 - t3)
Ct = lambda i: 168 if i == 3 else C[2 * i]
S = sum(2 * (Ct(i) + W(2 * i)) * x ** (2 * i) for i in range(2, l)) + 2 * (D28 + Dwind(l)) * x ** (2 * l) * T
Z = 48*x**6 + 8*x**8 + 720*x**10 + 10228*x**12 + 220000*x**14 + 2*D8*x**16*T
H = 4*x**4 + 712*x**8 + Fr(2*C[10], 5)*x**10 + Fr(C[12], 3)*x**12 + min(3219896, Fr(2*C[14], 7))*x**14 + 4*D8*x**16*T
U = S - 48 * x ** 6
P = Z + U * H / (1 - 2 * U)
print('alpha w^3', float(t3), '2U', float(2*U), 'P', float(P), 'P < 6732281e-9:', P < Fr(6732281, 10**9))
c = Fr(6732282, 10**9)
lo = x * exp_lower(kappa * c, 5)
_, hi = r_bounds(Fr(790988, 10**6))
print('x e^{-kappa c} >=', float(lo), '> 192785405e-9:', lo > Fr(192785405, 10**9), '; r(0.790988) <=', float(hi), '< 192785403e-9:', hi < Fr(192785403, 10**9))
