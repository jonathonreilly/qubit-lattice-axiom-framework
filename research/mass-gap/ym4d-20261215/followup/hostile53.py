"""HC53 finite scalar and finite-state diagnostics. Python 3, standard library.
Analytic expectations are in HC53 §§2-4. No Wilson field simulation.
"""
from math import exp, expm1, log1p, sqrt, cosh, isclose


def near(a, b):
    assert isclose(a, b, rel_tol=2e-11, abs_tol=2e-13), (a, b)


# Increment test. Stationary W and N are independent signs, V=W+N.
# Take nonconstant G(W), H(V). On the true tilt, N is no longer fair.
rows = [(w, n, 2+w, 5+2*(w+n)) for w in (-1, 1) for n in (-1, 1)]
mass = sum(g*h/4 for w, n, g, h in rows)
cost = sum(g*g/4 for w, n, g, h in rows)*sum(h*h/4 for w, n, g, h in rows)/mass**2
tilted_mean = sum(g*h*n/4 for w, n, g, h in rows)/mass
near(tilted_mean, 1/3)
assert tilted_mean != 0
for u in (-2, -0.5, 0.25, 1, 3):
    mgf = sum(g*h*exp(u*n)/4 for w, n, g, h in rows)/mass
    assert mgf*mgf <= cost*cosh(2*u)
print("tilted increment mean, stationary mean", tilted_mean, 0)

# Compare conditional covariance from a pinned finite full bridge precision
# to the single-mode formula. A cycle edge contributes the AR(1) precision.
# Observing V cancels the edge 0--1. The private side uses a fresh copy.
for x in (0.11, 0.73, 0.998):
    beta = x/(1-x*x)
    diag = (1+x*x)/(1-x*x)+beta
    offdiag = -x/(1-x*x)+beta
    near(offdiag, 0)
    private_diag = 1/(1-x)+x*x/(1-x*x)
    near(beta/diag + beta/private_diag, 2*x/(1+x+x*x))

for z in (0.1, 2.0, 8.0):
    for j in (10, 1000, 1000000):
        x = exp(-z/j)
        s = (j-1)//2
        r = j-s-1
        f = x**(s+1)*sqrt(2/(1+x))
        g = x**r*sqrt((1+x)/2)
        b = (f+g)/(1+f*g)
        vr = 2*x*(1+f*g)/((1-x)*(1-f*g))
        vstar = 2*x/(1+x+x*x)
        precision = b*b/((1-b*b)*vr)
        info = -log1p(-b*b)/2
        loss = log1p(precision*vr/(1+2*vr))/2
        joint = log1p(precision*vstar)/2
        assert joint <= (11/3)*loss
    assert abs(joint/loss - 4/3) < 2e-5
    assert joint/info < 1e-5
    print("z, J/loss, J/I", z, joint/loss, joint/info)

# Exact conditional projector error by summing endpoints and both bridges.
# A universal lower comparison using the whole slab fails for rare signs.
def slab(p, E, j=100, k=24):
    weights = (1-p, p)
    states = range(2)
    def P(t, a, b):
        return exp(-E*t/j)*(a == b)-expm1(-E*t/j)*weights[b]
    cols = [[P(j//2, a, b)/sqrt(weights[b]) for b in states] for a in states]
    gamma = sum(u*v for u, v in zip(*cols))**2
    gamma /= sum(u*u for u in cols[0])*sum(v*v for v in cols[1])
    B = sum(P(j, i, i) for i in states)
    num = 0
    total = 0
    for a in states:
        for b in states:
            q = [P(k, a, i)*P(k, i, b)*P(j-2*k, b, a)/B for i in states]
            total += sum(q)
            num += 2*(1-gamma)*q[0]*q[1]/sum(q)
    near(total, 1)
    bound = 4*p*(1-p)*(-expm1(-E*k/j))*(-expm1(-E*(j-k)/j))/B
    assert 0 <= num <= bound*(1+1e-10)
    glob = 2*P(j, 0, 0)*P(j, 1, 1)*(1-gamma)/B**2
    near(glob, 2*exp(-E)/(1+exp(-E))**2)
    print("p, E, jD/k, unconditional", p, E, j*num/k, glob)
    return j*num/k/glob


assert slab(0.5, 1) > 0.01
assert slab(1e-10, 1) < 1e-8
assert slab(0.5, 1e-9) < 1e-8
