"""Finite analytic and quadrature controls for TG47. No Wilson sampling."""
import math as m
import numpy as np

# Positive two-point version of the exact Gaussian crossing, with unequal weights.
# A square root of a conditional density is an amplitude, not a conditional draw.
beta = 0.51
x = np.array([-1.0, 1.0])
h = np.array([0.80, 1.24])
q = np.outer(h, h)*np.exp(beta*np.outer(x, x))
q /= q.sum()
pi = q.sum(1)
P = q/pi[:, None]
L = P/pi
V = np.array([(a, b) for a in x for b in x])
p = q.ravel()
gh, wt = np.polynomial.hermite.hermgauss(180)
gh *= m.sqrt(2)
wt /= m.sqrt(m.pi)
yy = pi[None, None, :]


def posterior(logits):
    a = np.exp(logits-logits.max(axis=-1, keepdims=True))
    return a/a.sum(axis=-1, keepdims=True)


def bridge(u):
    z = (V @ np.array([1-u, u]))[:, None] + m.sqrt(u*(1-u)/beta)*gh
    law = posterior(np.log(h)+beta/u*z[:, :, None]*x)
    F = law @ L
    grad = (beta/u)*((law*x) @ L - (law @ x)[:, :, None]*F)
    b = F*F
    A = (b*wt[None, :, None]).sum(axis=1)
    w = p[:, None, None]*wt[None, :, None]*yy
    D = (w*grad**2).sum()
    J = (w*b).sum()
    ent = (w*b*np.log(b/(p @ A))).sum()
    return J, D, A, ent


def B_and_drift(A, l):
    # Integrate the two independent observations from each possible true pair.
    # Posterior averaging and squared differences both use the entire pair.
    G = np.array(np.meshgrid(gh, gh)).reshape(2, -1).T
    W = np.outer(wt, wt).ravel()
    B = 0.0
    dr = 0.0
    for w, v in zip(p, V):
        O = l*v + m.sqrt(l)*G
        Q = posterior(O @ V.T+np.log(p))
        M = Q @ A
        B += w*(W @ ((Q @ (A*np.log(A))-M*np.log(M)) @ pi))
        means = Q @ V
        for j in range(2):
            diff = (Q*A[:, j]) @ V/M[:, [j]] - means
            dr += 0.5*w*pi[j]*(W @ (M[:, j]*(diff*diff).sum(1)))
    return B, dr


u = 0.5
J, D, A, ent = bridge(u)
t = 1.0e-5
test = (bridge(u-t)[0]-bridge(u+t)[0])/(2*t)
H = [np.trace(np.linalg.matrix_power(P, k)) for k in (2, 3, 4)]
assert abs(H[1]-J) < 1.e-8 and H[0] > J > H[2]
assert abs(test-D/beta) < 2.e-7
assert abs(np.linalg.norm(P)-J) > 1.e-3  # a wrong normalization
B0 = ((p @ (A*np.log(A)))-(p @ A)*np.log(p @ A)) @ pi
B1, _ = B_and_drift(A, 16*beta)
noise = 2*u*(1-u)*D/beta
assert 0.0 < ent - B0 < noise and 0.0 < B1 < noise*5/19
assert ent > J*m.log(J)
l = 0.7
B, drift = B_and_drift(A, l)
diff = (B_and_drift(A, l-t)[0]-B_and_drift(A, l+t)[0])/(2*t)
assert 0.0 < B1 < B < B0 and abs(diff-drift) < 1.e-7
assert abs((p @ (A**2)).sum()-((p @ A)**2).sum()) > 1.e-4
print('two-point crossing, Gaussian quadrature')
print('H2 H3 H4 D/beta', *(f'{a:.8f}' for a in H+[D/beta]))
print('E B(0) B(16beta) noise_bound drift', *(f'{a:.8f}' for a in [ent,B0,B1,noise,drift]))

# Equal-noise unsmoothed reverse comparison fails even for one explicit tilt.
c = 500.0
reverse = c-0.5*m.log1p(2*c)
forward = 0.5*m.log1p(2*c)-c/(1+2*c)
assert reverse > 100*forward
print(f'unsmoothed reverse/forward {reverse/forward:.5f}')

# The projected Gaussian test for one mode at a physical delay.
def price(mass, mesh, steps, u):
    r = m.exp(-mass/mesh)
    b = float(mesh)
    lp, lm = r/(b*(-m.expm1(-mass/mesh))), r/(b*(1+r))
    p = (lp+(1-2*u)**2*lm)/2
    zvar = p+u*(1-u)/b
    z = p/zvar
    c2 = m.exp(-2*steps*mass/mesh)*(lp+lm)/2*(1-u+u*r)**2/zvar
    d = (1+c2)/(1-c2)
    rho = (lp/(1+16*b*lp)+(1-2*u)**2*lm/(1+16*b*lm))/(2*p)

    def g(x):
        return (x*(d-1)-m.log1p(-x*(1-1/d)))/2

    ans = g(z)/(g(z)-g(z*(1-rho)))
    assert 0.25*(1+16*b*lp) <= ans <= 2*(1+16*b*lp)
    return ans


for mesh in [16,64,256]:
    side = mesh**2
    p1 = price(1.0, mesh, mesh, 0.5)
    p2 = price(2*m.pi/side, mesh, mesh, 0.5)
    print(f'm={mesh:3d} exp(K)/m massive={p1/mesh:.5f} massless={p2/mesh:.5f}')
    assert p2 > 0.08*side*p1
    # Tiny weight cannot be thrown out before a long normalized wait.
    e = 1/side
    def snapshot(t):
        return m.exp(-2*t)+side**(-8)*m.exp(-2*t*e)
    w = 8*m.log(side)
    assert snapshot(1)/snapshot(0) < 0.14
    assert snapshot(w+1)/snapshot(w) > 0.99

# Actual chain rule for a hidden parity on a finite non-Wilson comparison.
z = np.array([1.0,-1.0,-1.0,1.0])
R = (1+0.98*np.outer(z,z))/4
M = np.linalg.matrix_power(R, 3)
joint = M*M/np.trace(np.linalg.matrix_power(R, 6))
unseen = joint.reshape(2, 2, 4).sum(axis=1)
assert np.max(abs(unseen-1/8)) < 1.e-12
info = (joint*np.log(16*joint)).sum()
assert info >= m.log(np.trace(np.linalg.matrix_power(R,6)))
print(f'parity first bit=0 final conditional={info:.6f}')
