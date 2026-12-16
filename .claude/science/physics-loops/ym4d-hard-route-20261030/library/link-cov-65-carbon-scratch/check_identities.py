import sympy as sp

# 1. Exact check of quaternion plaquette Hessian formula
t = sp.Symbol('t', real=True)
# Imaginary quaternion basis: 1, i, j, k
def qmul(a, b):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return (
        a0*b0 - a1*b1 - a2*b2 - a3*b3,
        a0*b1 + a1*b0 + a2*b3 - a3*b2,
        a0*b2 - a1*b3 + a2*b0 + a3*b1,
        a0*b3 + a1*b2 - a2*b1 + a3*b0,
    )

def qexp_t2(eta):
    # eta = (0, e1, e2, e3), exp(t*eta) to order t^2
    _, e1, e2, e3 = eta
    norm2 = e1**2 + e2**2 + e3**2
    return (1 - sp.Rational(1, 2) * t**2 * norm2, t*e1, t*e2, t*e3)

etas = []
for r in range(1, 5):
    etas.append((sp.Integer(0), sp.Symbol(f'e{r}1', real=True), sp.Symbol(f'e{r}2', real=True), sp.Symbol(f'e{r}3', real=True)))

c = sp.Symbol('c', real=True)
F1, F2, F3 = sp.symbols('F1 F2 F3', real=True)
U_sq = (c, F1, F2, F3)

prod = (sp.Integer(1), sp.Integer(0), sp.Integer(0), sp.Integer(0))
for eta in etas:
    prod = qmul(prod, qexp_t2(eta))
U_t = qmul(prod, U_sq)

beta = sp.Symbol('beta', real=True)
phi_t = -beta * U_t[0]
hess_exact = sp.expand(sp.diff(phi_t, t, 2).subs(t, 0))

# Compare with beta * c * |sum eta_a|^2 + beta * <F, sum_{a<b} [eta_a, eta_b]>
sum_eta = [sum(eta[k] for eta in etas) for k in range(4)]
term1 = beta * c * sum(sum_eta[k]**2 for k in range(1, 4))

comm_sum = [sp.Integer(0)] * 4
for a in range(4):
    for b in range(a + 1, 4):
        ab = qmul(etas[a], etas[b])
        ba = qmul(etas[b], etas[a])
        for k in range(4):
            comm_sum[k] += ab[k] - ba[k]

term2 = beta * (F1 * comm_sum[1] + F2 * comm_sum[2] + F3 * comm_sum[3])
diff_hess = sp.simplify(hess_exact - (term1 + term2))
print("Plaquette Hessian formula difference:", diff_hess)
assert diff_hess == 0

# 2. Exact check of S^3 integration by parts identity for V(x) = -w . x
# Using spherical coordinates on S^3 or Gaussian lift in R^4!
# On S^3, |nabla_{S^3} V|^2 = |w|^2 - (w.x)^2, Delta_{S^3} V = 3 (w.x)
# Let w = (B, 0, 0, 0), x0 = cos(theta), Haar measure (2/pi) sin^2(theta) d(theta) on [0, pi]
theta, B = sp.symbols('theta B', real=True, positive=True)
haar = sp.Rational(2, 1) / sp.pi * sp.sin(theta)**2
V = -B * sp.cos(theta)
grad2 = B**2 * sp.sin(theta)**2
lapV = 3 * B * sp.cos(theta)

# Check int (grad2 - lapV) * exp(-V) * haar d(theta) == 0 by integration by parts
integrand1 = (grad2 - lapV) * sp.exp(-V) * sp.sin(theta)**2
antideriv1 = -B * sp.sin(theta)**3 * sp.exp(B * sp.cos(theta))
assert sp.simplify(sp.diff(antideriv1, theta) - integrand1) == 0
print("S^3 2nd-moment score identity antiderivative check: EXACT 0")

# Check int (grad2^2 - 5 * (B cos theta) * grad2) * exp(-V) * haar d(theta) == 0
integrand2 = (grad2**2 - 5 * B * sp.cos(theta) * grad2) * sp.exp(-V) * sp.sin(theta)**2
antideriv2 = -B**3 * sp.sin(theta)**5 * sp.exp(B * sp.cos(theta))
assert sp.simplify(sp.diff(antideriv2, theta) - integrand2) == 0
print("S^3 4th-moment score identity antiderivative check: EXACT 0")

# 3. Check 4x4 skew-symmetric tournament matrix K_4 characteristic polynomial
K4 = sp.Matrix([
    [0, 1, 1, 1],
    [-1, 0, 1, 1],
    [-1, -1, 0, 1],
    [-1, -1, -1, 0]
])
lam = sp.Symbol('lam')
charpoly = sp.factor(K4.charpoly(lam).as_expr())
print("K4 charpoly:", charpoly, "expanded:", sp.expand(charpoly))
assert sp.expand(charpoly) == lam**4 + 6*lam**2 + 1
print("All symbolic checks PASSED.")
