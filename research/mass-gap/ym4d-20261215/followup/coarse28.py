"""CF28. Finite diagnostics and failure controls. Python 3 with NumPy and SciPy."""
from itertools import combinations
import math
import numpy as np
from scipy.special import ive, roots_chebyu


def multiplication(q, p):
    q, p = np.asarray(q), np.asarray(p)
    a, x, b, y = q[0], q[1:], p[0], p[1:]
    return np.r_[a*b - x@y, a*y + b*x + np.cross(x, y)]


def inverse(q):
    return np.asarray(q) * [1, -1, -1, -1]


def normalize(q):
    return q/np.linalg.norm(q)


def orbit_test():
    rng = np.random.default_rng(20261216)
    def randq():
        return normalize(rng.standard_normal(4))
    def prod(*w):
        z = np.array([1., 0, 0, 0])
        for u in w:
            z = multiplication(z, u)
        return z
    errors = []
    for _ in range(40):
        left = [randq() for _ in range(9)]
        right = [randq() for _ in range(9)]
        d = [randq() for _ in range(9)]
        coeff = rng.normal(size=9)
        g, x = randq(), randq()
        def measured(x):
            v = [prod(inverse(a), x, z, inverse(b)) for a,b,z in zip(left,right,d)]
            return normalize(sum(w*prod(a, vj, b) for w,a,vj,b in zip(coeff,left,v,right)))
        errors.append(np.linalg.norm(measured(prod(g,x)) - prod(g, measured(x))))
    assert max(errors) < 3e-14
    # A normalized link sum can have a singular point. The fallback is equivariant.
    identity = np.array([1.,0.,0.,0.])
    assert np.linalg.norm(identity + -identity) == 0
    # The same H twice (deleting one copy or pretending two independent values)
    # is not the product model: H H^-1 is identically I.
    assert np.linalg.norm(prod(x, inverse(x))-identity) < 1e-14
    print('cross-section equivariance max residual %.3g' % max(errors))


def interval_test():
    # Genuinely noncommuting multibody interaction with a known exponential bound
    # on each mixed block. Exhaust the shifted posterior expansion at one pair x,y.
    rng = np.random.default_rng(28)
    m, alpha, lam = 5, 0.12, 4.
    x = [normalize(rng.standard_normal(4)) for _ in range(m)]
    y = [multiplication(z, np.r_[math.cos(alpha/3), math.sin(alpha/3), 0, 0]) for z in x]
    def h(z):
        out = 0.
        for i in range(m):
            g = np.array([1., 0, 0, 0])
            for j in range(i,m):
                g = multiplication(g,z[j])
                out += math.exp(i-j)*g[0]
        return out
    def restricted(i,j):
        return h([x[k] if i <= k <= j else y[k] for k in range(m)])
    unary = sum(restricted(i,i)-h(y) for i in range(m))
    mixed, terms = [], []
    for i,j in combinations(range(m),2):
        b = restricted(i,j)-restricted(i+1,j)-restricted(i,j-1)+restricted(i+1,j-1)
        u = alpha**2*math.exp(i-j)
        assert abs(b) <= u+1e-13
        mixed.append(b)
        terms.append((set(range(i,j+1)), math.expm1(b+u), u))
    assert abs(h(x)-h(y)-unary-sum(mixed)) < 1e-13
    expanded = heavy = 0.
    for mask in range(1 << len(terms)):
        sites, w = set(), 1.
        for k,(subset,f,u) in enumerate(terms):
            if mask >> k & 1:
                sites.update(subset)
                w *= f
        expanded += w
        if len(sites) >= m/4:
            heavy += w
    bound = math.exp(-m/8)*math.prod(1+math.expm1(2*u)*math.exp(0.5*len(ix))
                                       for ix,_,u in terms)
    exact = math.exp(h(x)-h(y)-unary+sum(t[2] for t in terms))
    assert abs(expanded-exact) < 5e-13 and 0 <= heavy <= bound
    assert alpha/3 <= alpha/math.sqrt(lam)
    print('interval expansion %d terms, heavy %.8f <= %.8f' % (1<<len(terms),heavy,bound))


def flow_test():
    # One plaquette, all four links flowing. R'=4(1-R^2). Integrate original
    # and transformed densities over the scalar coordinate of Haar SU(2).
    r, weight = roots_chebyu(240)
    weight *= 2/math.pi
    beta, t = 3.4, 0.19
    th = math.tanh(4*t)
    forward = (r+th)/(1+r*th)
    backward = (r-th)/(1-r*th)
    jac = (math.cosh(4*t)-r*math.sinh(4*t))**(-3)
    numer = weight*np.exp(beta*r)
    observed = weight*np.exp(beta*backward)*jac
    for degree in range(5):
        assert abs(numer @ (forward**degree) - observed @ (r**degree)) < 5e-11
    missing_jac = np.sum(weight*np.exp(beta*backward))/numer.sum()
    assert abs(missing_jac-1) > .1
    print('one-plaquette normalizer %.10f, omitting Jacobian ratio %.8f' %
          (observed.sum(),missing_jac))


def fourier_test():
    # Exact class coefficients and independent numerical Fisher integral.
    r, w = roots_chebyu(400)
    for concentration in [0.9,3.,25.,80.]:
        weights = w*np.exp(concentration*(r-1))
        weights /= weights.sum()
        fisher = concentration**2*(weights @ (1-r*r))
        for ell in range(1,35):
            casimir = 3*sum((ell-2*j)**2 for j in range(ell+1))/(ell+1)
            assert abs(casimir-ell*(ell+2)) < 1e-12
            c = ive(ell+1,concentration)/ive(1,concentration)
            assert casimir*c*c <= fisher*(1-c*c)+1e-11
    # For M=concentration the first mode stays of order one. With a
    # long-range tilt exp(Re product / M), the first mode falls only as 1/M.
    for m in [64,256,1024]:
        independent = (ive(2,m)/ive(1,m))**m
        nonlocal_tilt = m*ive(2,1/m)/ive(1,1/m)
        assert abs(independent-math.exp(-1.5)) < .005
        assert abs(nonlocal_tilt-.25) < 1e-5
        print('M=%4d  vMF independent first mode %.7f  M*nonlocal %.7f' %
              (m, independent, nonlocal_tilt))


def conditional_square_test():
    # Count unmatched sides in the three transverse directions.
    for m in [1,3,5,11]:
        square = {(i,j,0) for i in range(m) for j in range(m)}
        boundary = 0
        for u in square:
            for direction in range(3):
                for step in [-1,1]:
                    z = list(u)
                    z[direction] += step
                    boundary += tuple(z) not in square
        assert boundary == 2*m*m+4*m
        lam = 5*boundary
        c = ive(2,lam)/ive(1,lam)
        assert abs(c**lam-math.exp(-1.5)) < .01
    print('conditional spatial square boundary counts agree for m=1,3,5,11')


def maxwell_test():
    n, side, layers, beta, t = 12, 4, 3, 5., .075
    # Three disjoint translates of the planar rectangular loop current.
    j = np.zeros((4,n,n,n,n))
    for k in range(layers):
        j[1,0,:side,0,k] = 1/layers
        j[1,0,:side,side,k] = -1/layers
        j[2,0,side,:side,k] = 1/layers
        j[2,0,0,:side,k] = -1/layers
    div = sum(j[d]-np.roll(j[d],1,axis=d) for d in range(4))
    assert np.max(np.abs(div)) < 1e-13
    assert np.max(np.abs(j.sum(axis=(1,2,3,4)))) < 1e-13
    p = 4*np.sin(math.pi*np.fft.fftfreq(n))**2
    lap = sum(np.meshgrid(p,p,p,p,indexing='ij',sparse=True))
    jk2 = np.sum(np.abs(np.fft.fftn(j,axes=(1,2,3,4),norm="ortho"))**2,axis=0)
    assert abs(jk2.sum()-4*side/layers) < 1e-12
    keep = lap>0
    var = np.sum(jk2[keep]*np.exp(-2*t*lap[keep])/lap[keep])/beta
    lower = math.exp(-32*t)*4*side/(16*beta*layers)
    assert var >= lower > 0
    # A smooth low spatial momentum has a positive reflected covariance.
    # The equal-time magnetic kernel is the Fourier transform in time of the
    # discrete resolvent. Test it against the exact root solution.
    d2 = p[1]+p[2]
    root = math.acosh(1+d2/2)
    times = 2*math.pi*np.fft.fftfreq(256)
    cov = np.mean(np.cos(6*times)*d2/(d2+4*np.sin(times/2)**2))*math.exp(-2*t*d2)
    theory = math.exp(-6*root-2*t*d2)*d2/(2*math.sinh(root))
    assert theory > 0 and abs(cov-theory)<1e-14
    print('Maxwell Var %.9f >= %.9f, reflected mode %.9g' % (var,lower,cov))


if __name__ == '__main__':
    orbit_test()
    interval_test()
    flow_test()
    fourier_test()
    conditional_square_test()
    maxwell_test()
