"""Finite controls for GC47. Gaussian smoothing on one Haar S^3, a sign graph
and the exact two-state comparison. No Wilson asymptotics from these tests."""
import itertools
import math as m

import numpy as np


def haar_trial(order, ell=8.0, alpha=0.82):
    """Direct radial likelihood vs the independent score variational bound."""
    # Angular law is Haar on S^3 projected on one unit coordinate.
    a = m.pi*np.arange(1, order+1)/(order+1)
    x, w = np.cos(a), 2*np.sin(a)**2/(order+1)
    s = 1-x*x
    f = 1+alpha*x
    B0 = w @ (f*np.log(f))
    z, h = np.polynomial.legendre.leggauss(order)
    r = (z+1)*(ell+12*m.sqrt(ell))/2
    dr = h*(ell+12*m.sqrt(ell))/2
    # Prior Haar and O=ell X + independent N(0,ell I_4).
    e = np.exp(r[:, None]*x)
    pdf = r**3/(2*ell**2)*np.exp(-r**2/(2*ell)-ell/2)*(e@w)
    assert abs(dr @ pdf-1) < 2e-12
    c = (e @ (w*x))/(e@w)
    fo = 1+np.outer(c, alpha*x)
    out = (dr*pdf) @ ((fo*np.log(fo)) @ w)
    lower = missing = mass = energy = 0.0
    # Supremum over b=p(x) grad x with p of degree at most five.
    p = np.stack([x**j for j in range(6)])
    dp = np.stack([0*x]+[j*x**(j-1) for j in range(1, 6)])
    for theta, dt in zip((z+1)/2, h/2):
        g = 1+theta*alpha*x
        U = alpha*x/g
        du = alpha/g**2
        wq = w*g
        div = (3*x-s*theta*alpha/g)*p-s*dp
        pairing = p @ (wq*s*du)
        assert np.max(abs(pairing-div @ (wq*U))) < 1e-12
        gram0 = (div*wq) @ div.T
        gram = gram0+ell*(p*(wq*s))@p.T
        weight = dt*(1-theta)
        lower += weight*pairing @ np.linalg.solve(gram, pairing)
        missing += weight*pairing @ np.linalg.solve(gram0, pairing)
        mass += weight*wq @ (U**2)
        energy += weight*wq @ (s*du**2)
    assert abs(B0-mass) < 2e-12
    assert abs(energy-w @ (s*alpha**2/(2*f))) < 2e-12
    assert 0 < lower < B0-out < missing < B0
    return np.array([B0, B0-out, lower, missing])


a, b = haar_trial(80), haar_trial(128)
assert np.max(abs(a-b)) < 5e-12
print("Haar S3 B0 residual lower omitted_precision", *(f"{x:.8f}" for x in b))


def sign_graph(edges, t):
    verts = np.array(list(itertools.product([-1, 1], repeat=4)))
    gauge = np.array([verts[:, i]*verts[:, j] for i, j in edges]).T
    labels = np.array(list(itertools.product([-1, 1], repeat=len(edges))))
    def law(flip):
        v = gauge.copy()
        v[:, -1] *= flip
        likelihood = (1+m.sqrt(t)*labels[:, None, :]*v[None, :, :])/2
        return np.prod(likelihood, axis=2).mean(axis=1)
    p, q = law(1), law(-1)
    assert abs(p.sum()-1)+abs(q.sum()-1) < 2e-13
    return np.sum((p-q)**2/q)


tree = [(0, 1), (1, 2), (2, 3)]
assert sign_graph(tree, 0.45) < 1e-26
for cycle in [[(0, 1), (0, 1)], tree+[(3, 0)]]:
    t = 0.125
    chi = sign_graph(cycle, t)
    k = len(cycle)
    # Only the full cycle survives the vertex average in the density expansion.
    expected = 4*t**k/(1-t**k)
    assert abs(chi-expected) < 2e-14 and chi > 0
    assert abs(chi-4*t**(6-k)/(1-t**(6-k))) > 1e-3
    print(f"sign gauge cycle length {k} chi2={chi:.8f}")


# Uniform estimates for the discrete gapped and hidden controls of section 3.
# With sigma <= 1/(2 sqrt(beta)), splitting at Z=1/2 gives a lower bound
# on E[tanh(beta Z/u)] via the one-sided Gaussian tail.
for mesh in (256, 4096):
    L = mesh**2
    for kind, E in [('gapped', 1.0), ('hidden', 1/L**2)]:
        d = E/mesh
        beta = 0.5*(m.log1p(m.exp(-d))-m.log(-m.expm1(-d)))
        p = 0.5*m.erfc(m.sqrt(beta/2))
        margin = (1-p)*m.tanh(beta*2/3)-p
        assert margin > 0.5
        # B0/k^2 >= margin^2/8, Bterm/k^2 <= max(32 eps, 16(H(eps)+eps log 3)).
        e = 2*m.exp(-8*beta)
        entropy = -e*m.log(e)-(1-e)*m.log1p(-e)
        upper = max(32*e, 16*(entropy+e*m.log(3)))
        lower = m.log(margin**2/8)-m.log(upper)
        assert lower > m.log(mesh)
        j = 2*m.ceil(mesh*m.log(L)/2)
        heat = 1+m.exp(-d*j)
        assert (heat < 1.01 if kind == 'gapped' else heat > 1.99)
        print(f"m={mesh} {kind} K_lower={lower:.5f} heat={heat:.8f}")
