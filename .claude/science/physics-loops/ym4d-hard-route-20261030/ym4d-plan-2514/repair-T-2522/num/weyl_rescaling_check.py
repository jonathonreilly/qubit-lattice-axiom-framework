# Guide, exact symbolic algebra (no floating point). Checks the identity used in repair.md section 4.4 (c):
#   Omega^2 |d(phi'/Omega)|^2 = |d phi'|^2 + phi'^2 (box Omega)/Omega - d_a( phi'^2 d_a Omega / Omega )
# for generic smooth functions of four coordinates, and the expansion of box(tau) - (d tau)^2 for Omega = exp(-tau).
import sympy as sp
x = sp.symbols('x1:5', real=True)
Om = sp.Function('Om')(*x)
ph = sp.Function('ph')(*x)
grad = lambda f: [sp.diff(f, xi) for xi in x]
box = lambda f: sum(sp.diff(f, xi, 2) for xi in x)
lhs = Om**2 * sum(g**2 for g in grad(ph / Om))
total_derivative = sum(sp.diff(ph**2 * sp.diff(Om, xi) / Om, xi) for xi in x)
rhs = sum(g**2 for g in grad(ph)) + ph**2 * box(Om) / Om - total_derivative
print("kinetic identity residual:", sp.simplify(sp.expand(lhs - rhs)))
tau = sp.Function('tau')(*x)
expr = box(tau) - sum(g**2 for g in grad(tau)) + sp.exp(tau) * box(sp.exp(-tau))
print("box tau - (d tau)^2 + e^tau box e^-tau residual:", sp.simplify(sp.expand(expr)))
# on-shell plane-wave superposition: Omega = 1 - sum_j c_j exp(i k_j.x) with k_j null gives box Omega = 0 exactly (linearity);
# symbolic check with two null momenta
c1, c2, a, b = sp.symbols('c1 c2 a b', real=True)
k1 = (a, 0, 0, sp.I * a)   # Euclidean null vector: a^2 + (i a)^2 = 0
k2 = (0, b, 0, sp.I * b)
wave = lambda k: sp.exp(sp.I * sum(ki * xi for ki, xi in zip(k, x)))
Om_on = 1 - c1 * wave(k1) - c2 * wave(k2)
print("box Omega on a two-wave on-shell background:", sp.simplify(box(Om_on)))
print("box tau - (d tau)^2 on that background:", sp.simplify(sp.expand(-sp.exp(-sp.log(Om_on)) * box(Om_on))))
tau_on = -sp.log(Om_on)
second_order = sp.simplify(sp.diff(box(tau_on), c1, c2).subs({c1: 0, c2: 0}))
print("box tau at order c1 c2 (nonzero, so box tau = 0 is not the mass shell):", second_order)
