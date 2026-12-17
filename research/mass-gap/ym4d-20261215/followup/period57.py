"""Finite falsification checks for PE57. Python 3 and NumPy. No random data."""
from math import exp, log, sqrt, tanh
import numpy as np
from numpy.polynomial.hermite_e import hermegauss
from numpy.polynomial.legendre import leggauss

def box(q, length):
    a, w = leggauss(q)
    return length * (a + 1) / 2, length * w / 2

def bias_curvature(q, h, upper=0.85):
    # Equal single-spin marginals, two different pair correlations.
    z, g = hermegauss(h)
    g /= sqrt(2*np.pi)
    sig, x, y = np.array(np.meshgrid(*[[-1., 1.]]*3)).reshape(3, 8)
    prior = (1 + (.52 + .40*sig)*x*y) / 8
    def likelihood(t):
        return np.exp(sqrt(t)*z[:, None]*np.array([-1., 1.]) - t/2)
    def parts(t, u):
        w = prior*likelihood(t)[:, None, (x > 0).astype(int)]*likelihood(u)[None, :, (y > 0).astype(int)]
        den = w.sum(-1)
        mass = np.outer(g, g)*den
        p = w / den[..., None]
        def mean(v):
            return np.sum(p*v, axis=-1)
        def center(v):
            return v-mean(v)[..., None]
        f = mean(sig)
        sx, xx, yy = map(center, (sig, x, y))
        a, b, c = mean(sx*xx), mean(sx*yy), mean(xx*yy)
        k = mean(sx*xx*yy)
        assert abs(mass.sum()-1) < 2e-13
        return np.array([np.sum(mass*v) for v in (f*f, k*k, -2*a*c*b)])
    nodes = list(zip(*box(q, upper)))
    _, k2, correction = sum(w*v*parts(t,u) for t,w in nodes for u,v in nodes)
    direct = parts(upper, upper)[0]
    return direct, k2, correction

def positive_bit(epsilon, gap, m=8):
    # Physical period 1, m time steps. Independent transfer power calculation.
    pi = np.array([1-epsilon, epsilon])
    K = np.eye(2)*exp(-gap/m) + (-np.expm1(-gap/m))*np.tile(pi, (2,1))
    Q = np.linalg.matrix_power(K,m//2)
    P = Q*Q.T
    P /= P.sum()
    joint = np.einsum("ij,kl->ikjl",P,P)
    cross = joint.swapaxes(2,3)
    score = np.sum((joint-cross)**2/(joint+cross))/2
    aff = np.sum(np.sqrt(joint*cross))
    target = (1+exp(-2*gap))/(1+exp(-gap))**2
    assert abs(aff-target) < 1e-12
    p = P.sum(1)
    info = np.sum(P*np.log(P/np.outer(p,p)))
    return score, info

def swapped_pairs(q=6, h=13, upper=.17):
    # Standard spins with corr=.7. Swap the two noisy second outputs.
    r = .7
    z, w = hermegauss(h)
    w /= sqrt(2*np.pi)
    def field(s):
        a = sqrt(s)*z
        return np.tanh(a), w*np.cosh(a)*np.exp(-s/2)
    def parts(s,t):
        u, wu = field(s)
        v, wv = field(t)
        weight = np.einsum("i,j,k,l->ijkl",wu,wu,wv,wv)
        x = [u[:,None,None,None],u[None,:,None,None]]
        y = [v[None,None,:,None],v[None,None,None,:]]
        L, mx, my, c = {}, {}, {}, {}
        for i in (0,1):
            for j in (0,1):
                a,b = x[i],y[j]
                den = L[i,j] = 1+r*a*b
                mx[i,j],my[i,j] = (a+r*b)/den, (b+r*a)/den
                c[i,j] = r*(1-a*a)*(1-b*b)/den**2
        plus, minus = L[0,0]*L[1,1], L[1,0]*L[0,1]
        weight *= (plus+minus)/2
        p = plus/(plus+minus)
        b = 1-p
        direct = np.sum(weight*((plus-minus)/(plus+minus))**2)
        k2 = signed = 0.
        for i in (0,1):
            for j in (0,1):
                outer = (mx[i,i]-mx[i,1-i])*(my[j,j]-my[1-j,j])
                C = (p if i == j else b)*c[i,j]+p*b*outer
                K = 2*p*b*((1 if i == j else -1)*c[i,j]+(b-p)*outer)
                k2 += np.sum(weight*K*K)
                signed -= 8*np.sum(weight*(p*b)**2*outer*C)
        return np.array([direct,k2,signed])
    nodes = list(zip(*box(q,upper)))
    _, k, correction = sum(a*b*parts(s,t) for s,a in nodes for t,b in nodes)
    return parts(upper,upper)[0],k,correction

def main():
    for q,h in ((9,32),(15,64),(20,96)):
        d, k, r = bias_curvature(q,h)
        print("curvature",q,h,"direct %.10f square %.10f signed %.10f error %.2g" % (d,k,r,d-k-r))
    assert abs(r) > .0005 and abs(d-k-r) < 3.e-9
    d, k, r = swapped_pairs()
    print("paired sign direct %.10f square %.10f signed %.10f error %.2g" % (d,k,r,d-k-r))
    assert abs(d-k-r) < 1.e-7 and abs(r) > 1.e-6
    s = 1/sqrt(44)
    level = 2*s/(1+s)**2
    j = ((1+sqrt(level))*log(1+sqrt(level))+(1-sqrt(level))*log(1-sqrt(level)))/2
    print("score, single-copy sufficient information, direct heat information",
          "%.9f %.9f %.9f" % (level, j/(2*log(2)), log(1+s)))
    good, ig = positive_bit(1.e-12, 5.)
    bad, ib = positive_bit(1.e-12, 1.e-6)
    assert good < level < bad and ig < j/(2*log(2)) < ib
    # For Gaussian opposite coordinate and a noisy signal of that coordinate,
    # C(s,t) = rho / [1+s+t+(1-rho^2)st]. Transform s=u/(1-u), t=v/(1-v).
    rho = 1/np.cosh(1/8)
    u, w = box(144,1.)
    integral = .5*rho**2*np.sum(np.outer(w,w)/(1-rho**2*np.outer(u,u))**2)
    assert abs(integral+log(tanh(1/8))) < 5.e-11
    assert 1-tanh(1/8) > level
    print("row controls D,I: gapped %.9f %.9f hidden %.9f %.9f" % (good,ig,bad,ib))
    print("oscillator I %.9f D lower %.9f" % (integral,1-tanh(1/8)))
if __name__ == "__main__":
    main()
