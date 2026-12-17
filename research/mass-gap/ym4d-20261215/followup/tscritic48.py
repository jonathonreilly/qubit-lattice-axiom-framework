"""Finite scalar sign check of TC48. Diagnostic quadrature only."""
import numpy as np
from scipy.integrate import quad_vec

beta, s = 3., 3
r = np.tanh(beta)
x = np.array([-1., -1., 1., 1.])
z = np.array([-1., 1., -1., 1.])
S, F = x+z, (x+z)/2
q = (1+r*x*z)/4
p = q*(1+r**s*x)*(1+r**s*z)/(1+r**(2*s+1))
mix = (p+p[::-1])/2

def compute(mu, t, vector=False):
    f = p/mu
    def at(g):
        w = t*S+np.sqrt(t)*g
        a = mu*np.exp(np.outer(w, S)-.5*t*S*S)
        a /= a.sum(axis=1, keepdims=True)
        if vector:
            J = (F-a@F)**2
            D = (a@(F*S)-(a@F)*(a@S))**2
        else:
            h = a@f
            J = f*np.log(f/h)-f+h
            D = .5*f*(a@(f*S)/h-a@S)**2
        return np.array([mu@J, mu@D, (g*g-1)*(mu@J)])*np.exp(-g*g/2)/np.sqrt(2*np.pi)
    val, err = quad_vec(at, -13, 13, epsabs=2e-13, epsrel=2e-13)
    A, D, stein = val
    assert err < 1e-10 and abs(2*t*D-stein)<1e-11
    return A, D

for name, mu in [('variance', q), ('wide', q), ('conditional', mix)]:
    v = name == 'variance'
    unused = compute(mu, beta/2, v)
    A, D = compute(mu, beta, v)
    T = beta-np.log(beta)/32
    short, dshort = compute(mu, T, v)
    if v:
        assert abs(A-(1-r)/2)<1e-12
    ratio = A if v else (1+r**(2*s))/(1+r**(2*s+1))-1
    assert D <= 2*np.sqrt(1/beta)*ratio
    assert 0 <= short-A <= beta**(-.25)/4*ratio
    assert dshort <= np.exp(8*(beta-T))*D
    print(name, 'terminal A and D, omitted drift', *(format(a, '.12g') for a in [A,D,short-A]))
