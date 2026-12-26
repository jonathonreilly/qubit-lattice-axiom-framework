"""Finite covariance and contact checks for LS191. Python 3 and NumPy."""
import itertools
import numpy as np


def curl_filter():
    n = 4
    angles = np.indices((n,)*4).reshape(4, -1).T * (2*np.pi/n)
    delta = np.exp(1j*angles) - 1.
    d = np.zeros((len(angles), 6, 4), dtype=complex)
    for i, (a, b) in enumerate(itertools.combinations(range(4), 2)):
        d[:, i, b] = delta[:, a]
        d[:, i, a] = -delta[:, b]
    cov = d @ np.linalg.pinv(d)
    lap = d @ d.conj().transpose(0, 2, 1)
    eye = np.eye(6)
    # Y is the first face coordinate. Z is the residual after the curl filter.
    # Compute covariances of Y, Z in position space, using the full matrices.
    def kernel(s):
        v = np.fft.ifftn(s[:, 0, 0].reshape((n,)*4))
        assert np.max(np.abs(v.imag)) < 5e-13
        return v.real
    reference = kernel(cov)
    omega = (np.abs(delta)**2).sum(axis=1)
    # Independent scalar propagator and enumeration of two-leg momentum slices.
    r = np.zeros_like(omega)
    r[1:] = (np.abs(delta[:, :2])**2).sum(axis=1)[1:] / omega[1:]
    momenta = np.indices((n,)*4).reshape(4, -1).T
    q_minus_k = (momenta[:, None, :] - momenta[None, :, :]) % n
    ind = np.ravel_multi_index(q_minus_k.transpose(2, 0, 1), (n,)*4)
    sizes = []
    for power in (0, 2, 8, 32):
        a = np.linalg.matrix_power(eye - lap/16, power)
        yz = kernel(cov @ a)
        zz = kernel(a @ cov @ a)
        wick = np.fft.fftn(reference*zz + yz*yz).reshape(-1)
        h = (1-omega/16)**power
        right = np.mean(r[None, :]*r[ind]*(h[None, :] + h[ind])**2/2, axis=1)
        assert np.max(np.abs(wick - right)) < 2e-12
        if power == 2:
            # A missing contraction gives a different spectrum.
            wrong = np.fft.fftn(reference*zz).reshape(-1)
            assert np.max(np.abs(wrong-right)) > 1e-4
        sizes.append(float(right.max()))
    assert all(u > v for u, v in zip(sizes, sizes[1:]))
    print("Wick residual maxima", *(f"{v:.8g}" for v in sizes))


def contact():
    n, width = 64, 3
    u = np.arange(n)*2*np.pi/n
    lag = np.minimum(np.arange(n), n-np.arange(n))
    raw = np.zeros(n)
    raw[0], raw[lag == 1] = 8., 1.
    tail = lag >= width
    mixture = [(0.64, 0.001), (0.81, 0.0005), (1., 0.00002)]
    extension = np.zeros(n)
    poisson = np.zeros(n)
    for z, mass in mixture:
        raw[tail] -= mass*(z**(lag[tail]-width)+z**(n-width-lag[tail]))
        extension -= mass*z**(-width)*(z**lag+z**(n-lag))
        kernel = (2*n*(lag == 0) if z == 1. else
                  (1-z**n)*(1-z*z)/(1-2*z*np.cos(u)+z*z))
        poisson += mass*z**(-width)*kernel
    density = np.fft.fft(raw).real
    assert density.min() > 0
    assert np.max(np.abs((raw-extension)[tail])) < 1e-14
    assert np.max(np.abs(density+poisson-np.fft.fft(raw-extension))) < 5e-13
    assert np.all(np.diff(poisson[:n//2+1]) <= 1e-13)
    assert density[0] > density[1]  # exact monotonicity fails with contacts
    budget = np.sum(lag**2*np.abs(raw-extension))/2
    for j in range(n//2+1):
        assert density[:j+1].max() <= density[j]+budget*u[j]**2+1e-12
    # A positive constant coefficient sequence is reflection-even and has
    # unbounded peak/mean ratio as n grows. It cannot obey the odd upper.
    for period in (16, 32, 64):
        even = np.fft.fft(np.ones(period)).real
        assert np.isclose(even.max()/even.mean(), period)
    print("Cyclic Poisson extension, contact and false parity controls passed")


def clover():
    # Compute directly from oriented two by two link matrices on a finite patch.
    rng = np.random.default_rng(191)
    units = np.eye(4, dtype=int)
    zero = np.zeros(4, dtype=int)
    beta = 7.
    links = {}
    def half(m):
        return float(np.trace(m).real)/2
    def norm(a):
        return np.sqrt(half(a.conj().T @ a))
    def link(x, a):
        i = int(np.argmax(abs(a)))
        key = (tuple(x if a[i] > 0 else x+a), i)
        if key not in links:
            q = rng.normal(size=4)
            r, u, v, w = q/np.linalg.norm(q)
            links[key] = np.array([[r+1j*w, v+1j*u], [-v+1j*u, r-1j*w]])
        g = links[key]
        return g if a[i] > 0 else g.conj().T
    def rest(x, a, b):
        return link(x+a,b) @ link(x+a+b,-a) @ link(x+b,-b)
    def color(x, u, v):
        a = np.zeros((2,2), complex)
        for i, j in itertools.product((-1,1), repeat=2):
            p = link(x,i*u) @ rest(x,i*u,j*v)
            a += i*j*(p-p.conj().T)/2
        return a/norm(a)
    def mark(basis, two_ends=True):
        t, a, u, v = basis
        value = 0.
        for x in (-a, zero):
            g = link(x,a)
            w = g.conj().T @ color(x,u,v) @ g
            if two_ends:
                w = (w + color(x+a,u,v))/2
            value += half(g @ w @ (rest(x,a,t)-rest(x,a,-t)))
        return beta*value/(2*np.sqrt(beta+2)), w
    actual, w = mark(units)
    assert abs(actual) > 1e-5
    for i in range(4):
        reflected = units.copy()
        reflected[i] *= -1
        assert abs(actual + mark(reflected)[0]) < 1e-12
        if i == 1:
            assert abs(mark(units,False)[0]+mark(reflected,False)[0]) > 1e-5
    key = (tuple(units[1]), 0)
    g = links[key]
    p = link(zero,units[1]) @ rest(zero,units[1],units[0])
    expected = -beta*norm(w)**2*half(p)/(2*np.sqrt(beta+2))
    def perturbed(h):
        angle = norm(w)*h
        links[key] = (np.cos(angle)*np.eye(2)+np.sin(angle)*w/norm(w)) @ g
        return mark(units)[0]
    h = 1e-5
    assert abs((perturbed(h)-perturbed(-h))/(2*h)-expected) < 1e-9
    print("Clover reflections, one-ended defect and temporal derivative passed")


if __name__ == "__main__":
    curl_filter()
    contact()
    clover()
