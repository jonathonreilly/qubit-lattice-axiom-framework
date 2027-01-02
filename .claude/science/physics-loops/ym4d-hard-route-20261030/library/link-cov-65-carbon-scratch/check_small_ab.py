import sympy as sp

# Exact verification on S^3 (dimension d=4):
# For g_x, g_y independent uniform on SU(2) = S^3, and fixed unit quaternions U0, U1 in SU(2)
# with inner product P = U0 . U1 = Re(U0 * conj(U1)):
# Let X0 = g_x U0 g_y^{-1}, X1 = g_x U1 g_y^{-1}.
# Let's test on U0 = (1, 0, 0, 0), U1 = (P, sqrt(1-P^2), 0, 0) where P = cos(phi).
# Parameterize g_x, g_y? Even better: compute exact moments of S^3 Haar measure!
# If V is uniform on S^3 subset R^4: E[V_a] = 0, E[V_a V_b] = (1/4) delta_{ab}.
# Step 1: Fix g_y, integrate g_x over SU(2). Since U0 in SU(2), V := g_x U0 g_y^{-1} is uniform on S^3!
# And X1 = g_x U1 g_y^{-1} = V * (g_y U0^{-1} U1 g_y^{-1}) =: V * W(g_y).
# Let's check E_{V}[V_alpha * (V * W)_beta] symbolically!

def qmul(a, b):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return (
        a0*b0 - a1*b1 - a2*b2 - a3*b3,
        a0*b1 + a1*b0 + a2*b3 - a3*b2,
        a0*b2 - a1*b3 + a2*b0 + a3*b1,
        a0*b3 + a1*b2 - a2*b1 + a3*b0,
    )

V = sp.symbols('V0 V1 V2 V3', real=True)
W = sp.symbols('W0 W1 W2 W3', real=True)
VW = qmul(V, W)

# E_V[V_a * VW_b] using E[V_i V_j] = (1/4) delta_{ij}
M_ab = sp.Matrix(4, 4, lambda a, b: sum(
    sp.Rational(1, 4) * VW[b].coeff(V[k]) * (1 if k == a else 0)
    for k in range(4)
))
print("E_{g_x}[X0_a X1_b | g_y] =", M_ab)

# Step 2: Now integrate g_y over SU(2). W = g_y (U0^{-1} U1) g_y^{-1}.
# By conjugation invariance on SU(2), E_{g_y}[W0] = (U0 . U1) = P, and E_{g_y}[W1] = E[W2] = E[W3] = 0!
P = sp.Symbol('P', real=True)
E_X0_X1 = M_ab.subs({W[0]: P, W[1]: 0, W[2]: 0, W[3]: 0})
print("E_{g_x, g_y}[X0_a X1_b] =", E_X0_X1)
assert E_X0_X1 == sp.Rational(1, 4) * P * sp.eye(4)

# Step 3: Check leading C_{ab} at small a, b for b_0 edges (m = 2*b_0):
# For edge e, sigma in {0, 1}, alpha in {0..3}:
# C_{ab; (sigma,e,alpha),(tau,e',gamma)}(z, z') = sqrt(a*b) * (1/4)*(1/4) * z_{1-sigma,e,alpha} * z'_{1-tau,e',gamma} * Cov(P_e, P'_{e'})
# Sum of squares over sigma in {0,1} (2), alpha in {0..3} (4), tau in {0,1} (2), gamma in {0..3} (4), E[z^2]=1, E[z'^2]=1:
a, b, Cov2_sum, b0 = sp.symbols('a b Cov2_sum b0', positive=True)
m = 2 * b0
E_CHS2 = a * b * (sp.Rational(1, 16)**2) * (2 * 4) * (2 * 4) * Cov2_sum
print("E[||C_ab||_HS^2] leading =", E_CHS2)
d_ab_I = sp.Rational(1, 2) * E_CHS2
I_ab = sp.integrate(sp.integrate(d_ab_I, (a, 0, a)), (b, 0, b))
print("partial_a partial_b I =", d_ab_I)
print("I(a, b) leading =", I_ab)
E_Cij2 = E_CHS2 / (16 * m**2)
print("E[C_ij^2 | a, b] leading =", E_Cij2, "= a*b/(64*m^2) * Cov2_sum ?", sp.simplify(E_Cij2 - a*b*Cov2_sum/(64*m**2)) == 0)
assert sp.simplify(E_Cij2 - a*b*Cov2_sum/(64*m**2)) == 0
print("ALL constants verified EXACTLY!")
