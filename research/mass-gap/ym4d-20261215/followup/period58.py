"""OpenAI GPT-6.3 Astra max gap-20261215-period58. Deterministic diagnostics."""
import itertools
import math
import numpy as np


def multiply(a, b):
    return np.r_[a[0] * b[0] - a[1:] @ b[1:],
                 a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:])]


def rotation(i, t):
    return np.r_[math.cos(t), np.eye(3)[i] * math.sin(t)]


def curvature(delta):
    theta, v, K = -0.55 * math.sqrt(delta), 0.01, 12.
    q = rotation(2, theta)
    h = max(0, np.linalg.norm(q - np.array([1., 0., 0., 0.])) - v*delta)
    # Commutator on a single actual SU(2) face, J a = 0.
    def potential(t):
        U = q
        for i, s in ((0,t), (1,t), (0,-t), (1,-t)):
            U = multiply(U, rotation(i,s))
        bare = 1 - U[0] + 4*delta*(1 - math.cos(t))
        pen = 4*t*t*K*h*h/delta
        passed = math.exp(-pen)
        failed = -math.expm1(-pen)
        assert abs(passed + failed - 1) < 1e-14
        return np.array([bare, bare+pen])
    step = 5e-5
    values = (potential(step) + potential(-step) - 2*potential(0)) / step**2
    b = 4*(math.sin(theta) + delta)
    expected = np.array([b, b+8*K*h*h/delta])
    assert np.allclose(values, expected, atol=2e-6)
    assert values[0] < 0 < values[1]
    print("face delta %g    bare %.8g   with correction %.8g" % (delta, *values))


def propagation(delta, L):
    n = L-1
    P = (2+delta)*np.eye(n) - np.eye(n,k=1) - np.eye(n,k=-1)
    response = np.linalg.solve(P, np.eye(n)[0])[-1]
    h = math.acosh(1+delta/2)
    exact = math.sinh(h) / math.sinh(L*h)
    assert abs(response/exact-1) < 1e-10
    print("length %d delta %g   response %.10g   rate/sqrt(delta) %.9g" %
          (L, delta, response, h/math.sqrt(delta)))


def sign(g):
    rare = 1e-10
    t = math.exp(-g/2)
    K = t*np.eye(2)+(1-t)*np.tile([1-rare,rare],(2,1))
    P = K*K.T/(1+t*t)
    total, D, fresh = 0., 0., 0.
    for i,j,k,l in itertools.product(range(2),repeat=4):
        a = P[i,j]*P[k,l]
        b = P[i,l]*P[k,j]
        prob = (a+b)/2
        total += prob
        D += prob*((a-b)/(a+b))**2
        for c, s in ((a, 1), (b, -1)):
            for d, r in ((a, 1), (b, -1)):
                fresh += c/2 * d/(a+b) * s*r
    target = 2*math.exp(-g)/(1+math.exp(-g))**2
    assert abs(total-1) < 1e-12
    assert abs(D-fresh) < 1e-12 and abs(D-target) < 2e-9
    print("bit g %g   D %.10g   fresh %.10g   reused %.10g" % (g,D,fresh,total))


if __name__ == "__main__":
    for d in (0.04,0.01,0.0025):
        curvature(d)
        propagation(d,round(5/math.sqrt(d)))
    for x in (5.,1e-6):
        sign(x)
    b=44**(-.5)
    print("thresholds %.10g %.10g   oscillator sign floor %.10g" %
          (2*b/(1+b)**2,math.log1p(b),1-math.tanh(1/8)))

def field_decomposition(order):
    # Fair correlated signs. Local coins reveal the sign with a probability
    # depending on that same side's final Gaussian observation.
    rho, S = .72, .6
    nodes, wg = np.polynomial.hermite.hermgauss(order)
    nodes = np.r_[nodes, nodes]*math.sqrt(2)
    wg = np.r_[wg, wg]/(2*math.sqrt(math.pi))
    signs = np.repeat([1., -1.], order)
    def field(t):
        return np.tanh(signs*t + math.sqrt(t)*nodes)
    def reveal(a):
        return .12+.36*a*a
    def kernel(x,y):
        z = 1+rho*x*y
        return z*np.log(z)
    wt = np.outer(wg,wg)
    a, b = field(S)[:,None], field(S)[None,:]
    u, v = reveal(a), reveal(b)
    direct = (1-u)*(1-v)*kernel(a,b)
    last = np.zeros_like(wt)
    for x in (1., -1.):
        px = (1+x*a)/2
        direct += px*u*(1-v)*kernel(x,b)
        direct += (1+x*b)/2*(1-u)*v*kernel(a,x)
        for y in (1., -1.):
            pxy = px*(1+y*b)/2
            direct += pxy*u*v*kernel(x,y)
            ratio = (1+rho*x*y)*(1+rho*a*b)/((1+rho*x*b)*(1+rho*a*y))
            last += u*v*pxy*(1+rho*x*y)*np.log(ratio)
    direct = np.sum(wt*direct)
    last = np.sum(wt*last)
    # Independent quadrature of (7), then a single precision in (8).
    g, w = np.polynomial.legendre.leggauss(14)
    ts, w = (1+g)*S/2, w*S/2
    part = J = 0.
    for t, h in zip(ts,w):
        y = field(t)[None,:]
        z = 1 + rho*a*y
        # Conditional mean variation obtained by conditioning on a revealed X.
        pred = (y+rho*a)/z
        for x in (1., -1.):
            prob = (1+x*a)/2 * (1+rho*x*y)
            part += h/2*np.sum(wt*u*prob*((y+rho*x)/(1+rho*x*y)-pred)**2)
        for s,h2 in zip(ts,w):
            x = field(s)[:,None]
            J += h*h2/2*np.sum(wt*rho**2*(1-x*x)**2*(1-y*y)**2/(1+rho*x*y)**3)
    err = J+2*part+last-direct
    print("word order %d direct %.10g   split %.10g + 2*%.10g + %.10g  error %.3g" %
          (order,direct,J,part,last,err))
    return abs(err)


if __name__ == "__main__":
    field_decomposition(24)
    assert field_decomposition(64)<1.e-7
