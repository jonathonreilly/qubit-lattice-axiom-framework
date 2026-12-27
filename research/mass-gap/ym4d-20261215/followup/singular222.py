"""Small finite skew, private coin and singular norm controls, using NumPy."""
import itertools
import math
import numpy as np


def skew():
    # IID signs, J_i = X_i - X_{i+1}, and arrays of length two.
    # log cosh(a) <= a²/2 and ||1-shift|| <= 2 give the cost.
    x = np.array(list(itertools.product((-1, 1), repeat=6)))
    b = np.array([.3, -.23])
    f = (x - np.roll(x, -1, axis=1)).reshape(-1, 3, 2) @ b
    cost = 2 * (b @ b)
    for mask in itertools.product((0, 1), repeat=3):
        assert np.exp(f @ mask).mean() <= np.exp(sum(mask)*cost)+1e-14
    t = .37
    assert np.prod(1+t*np.exp(f), axis=1).mean() <= (1+t*np.exp(cost))**3
    overlap = np.exp(3*f[:, 0]).mean() / np.exp(3*cost)
    assert overlap > 1   # repeating one coefficient list breaks this bound
    return overlap


def marginal(p, axes):
    return p.sum(axis=tuple(i for i in range(p.ndim) if i not in axes), keepdims=True)


def info(p, a, b, c=()):
    def h(axes):
        q = marginal(p, axes)
        return -(q*np.log(q)).sum()
    return h(a+c)+h(b+c)-h(c)-h(a+b+c)


def arms(rho, visibility):
    # Four hidden fair Markov rows. Noisy observation destroys the Markov property.
    y = np.array(list(itertools.product((-1, 1), repeat=4)))
    p = np.prod((1+rho*y[:, :-1]*y[:, 1:])/2, axis=1)/2
    p = (p @ np.prod((1+visibility*y[:, None, :]*y[None, :, :])/2, axis=2)).reshape((2,)*4)
    L, D, A, B, C, S = (0, 1), (2, 3), (0,), (1,), (2,), (4, 5)
    defect = info(p, L, D)-info(p, B, C)
    assert abs(defect-info(p, L, C, B)-info(p, L, D, C)) < 1e-12
    if visibility < 1 and rho:
        assert defect > 1e-6
    v = 2*np.indices((2,)*8)-1
    joint = p[..., None, None, None, None]*np.ones((2,)*8)
    for i, a, k in [(4, 1, .75), (5, 1, .5), (6, 2, .75), (7, 2, .5)]:
        joint *= (1 + k*v[i]*v[a])/2
    information = info(joint, S, D, A)
    assert information <= info(p, L, D)-info(p, A, C)+1e-12

    def conditional(f, axes):
        return marginal(joint*f, axes)/marginal(joint, axes)

    paired = improved = 0.
    for i in range(2):
        prefix = A+S[:i]
        u = v[i+4]-conditional(v[i+4], prefix)
        w = v[i+6]-conditional(v[i+6], (3,)+(6, 7)[:i])
        eu = conditional(u, L+D)
        ew = conditional(w, L+D)
        assert abs((joint*(u*w-eu*ew)).sum()) < 1e-13
        paired += (joint*u*w).sum()
        improved += (joint*conditional(u, prefix+D)**2).sum()
    assert paired >= -1e-12 and paired**2 <= 2*improved+1e-12
    assert improved <= 2*information+1e-12
    if rho == 0:
        # One shared threshold coin on the first sign gives overlap 1 - .75
        # on independent ends, despite conditional information zero.
        assert abs(paired)<1e-12 and .25**2 > 2*abs(information)
    return tuple(float(t) for t in (paired, information, defect))


def singular():
    w = np.sqrt([.2, .8])
    pi = w*w
    for K in (np.outer(w, w), .23*np.eye(2)+.77*np.outer(w, w)):
        u = 3
        Ku = np.linalg.matrix_power(K, u)
        Kp = K @ Ku
        ell = np.log(Ku[None, :, :]/Kp[:, None, :])
        def tensor(t):
            return (Kp**t) * (K @ (Ku**(1-t)))
        t=.25
        A=tensor(t)
        corrected=(Kp**t) * ((K * (w[None, :]/w[:, None])**t) @ (Ku**(1-t)))
        assert np.all(corrected<=Kp+1e-13)
        assert np.linalg.norm(corrected,2)<=1+1e-13
        U, s, Vt = np.linalg.svd(A)
        h, k = abs(U[:, 0]), abs(Vt[0])
        path = h[:, None, None]*K[:, :, None]*Ku[None, :, :]*k[None, None, :]
        tilted = path*np.exp(-t*ell)/s[0]
        assert np.allclose(tilted.sum(axis=(1, 2)), h*h)
        assert np.allclose(tilted.sum(axis=(0, 1)), k*k)
        kl = (tilted*np.log(tilted/path)).sum()
        assert kl >= -1e-13 and abs(kl + np.log(s[0]) + t*(ell*tilted).sum()) < 1e-13
        endpoint = tilted.sum(axis=1)
        three = np.einsum('ab,cb,cd,b,c->abcd', endpoint, endpoint, endpoint, 1/k**2, 1/h**2)
        assert np.allclose(three.sum(axis=(0, 3)), endpoint.T)
        assert abs(three.sum()-1)<1e-13
        bad = np.einsum('ab,cb,cd->abcd', endpoint, endpoint, endpoint)
        assert abs(bad.sum()-1)>.05
        if np.linalg.matrix_rank(K)==1:
            exact = (w**(2-t)).sum()*np.linalg.norm(w**(1+t))
            assert abs(s[0]-exact)<1e-13 and s[0]>1
        def mutual(M):
            law = w[:, None]*M*w[None, :]
            return (law*np.log(law/np.outer(pi, pi))).sum()
        loss = mutual(Ku)-mutual(Kp)
        eps=1e-5
        derivative=np.log(np.linalg.norm(tensor(-eps), 2)/np.linalg.norm(tensor(eps), 2))/(2*eps)
        assert abs(derivative-loss)<1e-9
        print('Finite norm, stationary delta, tilted KL', float(s[0]), float(loss), float(kl))


def hidden():
    for u in (1, 3, 8, 19, 128):
        omega=2*math.pi/(10*u)
        delta=.5*math.log((1-math.exp(-2*(u+1)*omega))/(1-math.exp(-2*u*omega)))
        assert delta >= omega/math.expm1(2*(u+1)*omega)
        assert u*delta > .05
    for k in (1, 4, 8, 12):
        p=2.**(-k)
        pi=np.array([p, 1-p])
        base=np.outer(pi, pi)
        r=2.**(-k-12)
        z=r*(np.diag(pi)/base-1)
        chi=(base*((1+z)*np.log1p(z)-z)).sum()/r**2
        assert abs(chi-.5)<.0001


if __name__=='__main__':
    print('Overlapping-list violation factor', skew())
    for p,q in [(0., 1.), (.75, 1.), (.75, 2/3)]:
        print('Return, conditional information, Markov defect', arms(p, q))
    singular()
    hidden()
    print('Gaussian shell and rare Bernoulli controls passed')
