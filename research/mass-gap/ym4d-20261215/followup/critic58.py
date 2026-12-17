"""CR58. OpenAI GPT-6.3 Astra max gap-20261215-critic58. Finite diagnostics only."""
import numpy as np
from scipy.special import iv


def divergence(p, q):
    return np.sum(p * np.log(p / q))


def heat_test(T, M, s):
    def A(k):
        return np.linalg.matrix_power(T, k)

    def g(k):
        return np.log(np.trace(A(k)))

    def D(k):
        p = A(k) * A(M-k).T / np.trace(A(M))
        q = A(k) * A(k).T / np.trace(A(2*k))
        return divergence(p, q)

    P = np.einsum("ij,jk,ki->ijk", A(s), A(s), A(M-2*s))
    P /= P.sum()
    Y = P.sum(axis=(0, 2))[None, :, None]
    J = divergence(P, P.sum(axis=1, keepdims=True)*Y)
    C = divergence(P, P.sum(axis=2, keepdims=True)*P.sum(axis=0, keepdims=True)/Y)
    upper = 2*g(2*s)+g(2*M-4*s)-2*g(M)
    assert J <= upper+1e-12 and abs(J+C+2*D(s)+D(M-2*s)-upper) < 1e-11
    return J, upper, D(s)


def oscillator():
    maximum = 0
    for beta, u, M in [(2., .7, 12), (7., .15, 24), (4., 1/48, 24)]:
        rho = np.exp(-u)
        var = 1/(2*beta*np.sinh(u))
        assert abs(1/(rho*var)-beta*np.expm1(2*u)) < 1e-12
        I = np.eye(M)
        A = np.roll(I, 1, axis=0)+np.roll(I, -1, axis=0)
        for t in [0., .7, 8.]:
            Q = beta*(2*np.cosh(u)*I-A)
            Q[0, 0] += t
            C = np.linalg.inv(Q)
            previous = None
            for i in range(1, M//2+1):
                ids = sorted({i, M-i})
                X = I[ids]
                R = X@C@X.T
                d = C[0]@X.T@np.linalg.inv(R)
                v = d@R@d
                if i >= 2:
                    free = I[np.setdiff1d(np.arange(M), ids)]
                    S = X@A@free.T
                    G = beta*S@np.linalg.inv(free@Q@free.T)@S.T
                    assert np.linalg.eigvalsh(G)[-1] <= 2+1e-12
                    energy = d@np.linalg.solve(G, d)
                    ratio = energy/(beta*(previous-v))
                    assert 0 < ratio <= 1+1e-8
                    maximum = max(maximum, ratio)
                previous = v
    return maximum


def pinned(order, beta):
    # Three links on one spatial column. All other links fixed at identity.
    theta = np.pi*np.arange(1, order+1)/(order+1)
    z = np.cos(theta)
    w = 1-z*z
    r = beta*np.sqrt(26+10*z)
    ratio = iv(2, r)/iv(1, r)
    p = w*np.exp(4*beta*z)*(2*iv(1, r)/r)**2
    p /= np.sum(p)
    # W = grad x_0. Hessian of log Z(beta*x+5*beta*e_0) in ambient coordinates.
    axial = 1-ratio**2-3*ratio/r
    cov = ratio/r*w + (axial-ratio/r)*(5*beta*w/r)**2
    score = 3*z-(4*beta+2*ratio*5*beta**2/r)*w
    radial = ratio*beta*(1+5*z)/r
    lhs = p@(score**2+2*beta**2*cov)
    rhs = p@(3*z*z+(2+4*beta*z+2*beta*radial)*w)
    assert abs(lhs-rhs) < 1e-10 and lhs < p@(3*z*z+(2+18*beta)*w)
    return lhs, p@(beta**2*cov)


if __name__ == "__main__":
    A = np.array([[.32, .12, .12], [.03, .47, .11], [.06, .17, .54]])
    T = A@A.T
    T /= np.linalg.eigvalsh(T)[-1]
    tests = [heat_test(T, 12, s) for s in range(1, 6)]
    assert max(x[2] for x in tests) > .001  # Dropping the two divergences is not an identity.
    p, rho = 1e-8, 1-1e-7
    K = rho*np.eye(2)+(1-rho)*np.array([[1-p, p]]*2)
    J, upper, _ = heat_test(K, 12, 4)
    entropy = -p*np.log(p)-(1-p)*np.log1p(-p)
    assert abs(J-np.log(2)) < 1e-8 and upper-J < 1e-8 and entropy < .000001
    print("three-row entropy identity, five spacings. Rare stationary %.9f thermal %.9f upper %.9f" % (entropy, J, upper))
    print("Gaussian metric and posterior energy. Maximum loss fraction %.8f" % oscillator())
    for beta in [.6, 2., 7.]:
        lhs, missed = pinned(128, beta)
        assert abs(pinned(64, beta)[0]-lhs) < 1e-10 and missed > .01
        print("pinned beta %.1f weighted divergence plus covariance %.8f one missing neighbor %.8f" % (beta, lhs, missed))
