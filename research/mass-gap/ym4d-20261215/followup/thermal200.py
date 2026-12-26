"""Finite thermal activation. Deterministic matrix diagnostics, no data fit."""
import numpy as np
from math import exp, log, pi
from scipy.linalg import expm
from scipy.integrate import quad

energy = np.array([0., 0.9, 1.8, 3.1])
H = np.diag(energy)
T, tau = 2., 3.5
def gibbs(t):
    a = np.exp(-t*energy)
    return np.diag(a/a.sum()), log(a.sum())

cold, g = gibbs(tau)
hot, h = gibbs(T)
J = h-g-(tau-T)*np.trace(cold@H)
K = h+gibbs(2*tau-T)[1]-2*g
def v(t):
    r = gibbs(t)[0]
    return (t-T)*(np.trace(r@H@H)-np.trace(r@H)**2)
assert 0 < J < K and abs(J-quad(v,T,tau)[0]) < 2e-14
# Gibbs probabilities and normalized pressure curvature ignore any energy shift.
assert abs((h-7*T)-(g-7*tau)-(tau-T)*np.trace(cold@(H+7*np.eye(4)))-J)<1e-13
assert abs(h-g-J)>0.01

def entropy(a):
    x = np.linalg.eigvalsh(a)
    return -np.dot(x,np.log(x))
def relative(a,b):
    return -entropy(a)-np.dot(np.diag(a).real, np.log(np.diag(b)))
def ber(x,y):
    return x*log(x/y)+(1-x)*log((1-x)/(1-y))

def test():
    r = cold
    p = 0.04
    total, info, disturbance = 0.,0.,0.
    for i in range(5):
        B = np.zeros_like(H)
        B[1,0],B[2,1] = (0.5,0.8) if i%2 else (0.95,-0.3)
        w = np.trace(cold@B.T@B)
        assert abs(np.trace(cold@B@B.T)-exp(-tau*0.9)*w)<1e-14
        eps = 0.07
        Q = B@np.linalg.solve(B.T@B+eps*np.eye(4),B.T)
        assert np.trace(cold@Q) <= exp(-tau*0.9)*w/eps
        U = expm(0.5j*(B+B.T))
        u = U@r@U.conj().T
        d = np.trace(H@(u-r)).real
        f,a = np.trace(r@Q).real,np.trace(u@Q).real
        distortion = abs(f-np.trace(cold@Q))
        disturbance += distortion
        out = (1-p)*f+p*a
        mi = p*ber(a,out)+(1-p)*ber(f,out)
        nxt = (1-p)*r+p*u
        assert entropy(nxt)-entropy(r) >= mi-1e-13
        total += p*(a*log(1/(f+p))-log(2)-T*d)
        info += mi-T*p*d
        r = nxt
    assert total<=info+1e-12 and info<=J-relative(r,hot)+1e-12
    assert disturbance>0.01  # the cold predictions cannot be reused at every step
    return disturbance

for b in [1.1,2,5]:
    # Six oscillator polarizations, radial continuum integral.
    def j(k):
        if k==0: return 0.
        return (3/pi**2)*k*k*(log(-np.expm1(-b*k))-log(-np.expm1(-k))
                              -(b-1)*k*exp(-b*k)/(-np.expm1(-b*k)))
    expected = pi*pi/15*(1-b**-3-3*(b-1)*b**-4)
    assert expected>0 and abs(quad(j,0,80,epsabs=1e-11)[0]-expected)<2e-10

print("TA200 normalized curvature, entropy increments, radial control passed")
print("J, K, total change of false positive probabilities",J,K,test())
