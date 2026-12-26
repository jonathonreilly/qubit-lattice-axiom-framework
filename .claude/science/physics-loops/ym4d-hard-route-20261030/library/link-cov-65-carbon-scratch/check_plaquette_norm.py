import sympy as sp

c, s, lam = sp.symbols('c s lam', real=True)
ones = sp.ones(4, 4)
K4 = sp.Matrix([
    [0, 1, 1, 1],
    [-1, 0, 1, 1],
    [-1, -1, 0, 1],
    [-1, -1, -1, 0]
])
M = c * ones + sp.I * s * K4
cp = sp.expand(M.charpoly(lam).as_expr())
print("Charpoly of c*11^T + i*s*K4:", cp)
cp_unit = sp.simplify(cp.subs(c**2, 1 - s**2))
print("On c^2 + s^2 = 1:", cp_unit)

# Check maximum |lam| over c = cos(alpha), s = sin(alpha)
# Differentiate cp(lam, cos a, sin a) = 0 wrt a -> d(cp)/da = 0 at extremal lam!
alpha = sp.Symbol('alpha', real=True)
cp_a = cp.subs({c: sp.cos(alpha), s: sp.sin(alpha)})
dcp_da = sp.trigsimp(sp.diff(cp_a, alpha))
print("d(cp)/d(alpha):", dcp_da)
