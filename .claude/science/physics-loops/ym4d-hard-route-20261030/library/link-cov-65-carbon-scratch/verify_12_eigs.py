import sympy as sp

alpha = sp.Symbol('alpha', positive=True)
c = sp.cos(alpha)
s = sp.sin(alpha)
K4 = sp.Matrix([
    [0, 1, 1, 1],
    [-1, 0, 1, 1],
    [-1, -1, 0, 1],
    [-1, -1, -1, 0]
])
M = c * sp.ones(4, 4) + sp.I * s * K4
lam = sp.Symbol('lam')
cp = M.charpoly(lam).as_expr()

u = sp.cos(alpha / 2)
v = sp.sin(alpha / 2)
roots = [2*u*(u + 1), 2*u*(u - 1), 2*v*(1 - v), -2*v*(1 + v)]
for r in roots:
    val = sp.trigsimp(cp.subs(lam, r))
    print(f"Root {r} -> charpoly = {val}")
    assert val == 0

# Also check eigenvectors explicitly!
# Note K4 + I? Wait: let omega = exp(i*theta), check unitary / rank-2 structure!
print("Sum of roots:", sp.trigsimp(sum(roots)), "vs trace 4*cos(alpha):", 4*c)
assert sp.trigsimp(sum(roots) - 4*c) == 0
print("All 4 roots verified EXACTLY!")
