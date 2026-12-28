"""TC234 finite controls. Python 3 and NumPy. No continuum inference."""
from itertools import combinations, product
import numpy as np


def curl(p):
    # Six linearized square plaquettes, acting on the four link orientations.
    unit = np.eye(4)
    e = np.exp(1j*p)
    return np.array([unit[i] + e[i]*unit[j] - e[j]*unit[i] - unit[j]
                     for i, j in combinations(range(4), 2)])


def lap(p):
    C = curl(p)
    return C.conj().T @ C


def close(x, y, tol=3e-9):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)


theta = np.array([.58, .72, .83, .98])
dF = np.array([1., -.3, .5, .7])
for n in (4, 5):
    grid = (2*np.pi/n)*np.array(list(product(range(n), repeat=4)))
    z = dF/n**3
    trK = norm2 = bad_corrector = 0.
    direct_log_grad = np.zeros(4)
    product_log_grad = np.zeros(4)
    signed_direct = -2*n**4*(z@z)
    d2logD = 0.
    for sigma in (-1, 1):
        for k in grid:
            p = k + 2*sigma*theta/n
            e = np.exp(1j*p)
            g = 1-e
            d = np.vdot(g, g).real
            B = lap(p)
            lam, basis = np.linalg.eigh(B)
            close(lam, [0, d, d, d])
            N = basis[:, 1:]
            # Central derivative of the curl square, not a derivative
            # inferred from the candidate formula for the optimal kernel.
            eps = 1e-4
            step = eps*2*sigma*z
            deriv = (lap(p+step)-lap(p-step))/(2*eps)
            normal = N.conj().T @ deriv @ N
            sums = lam[1:, None]+lam[None, 1:]
            S = -normal/sums
            close(sums*S+normal, np.zeros_like(S))
            bad_corrector += np.linalg.norm(normal)**2
            c = -1j*sigma*z*(1+e)
            X = np.outer(c, g.conj())/d
            gauge = np.outer(g, g.conj())/d
            K = X + X.conj().T @ (np.eye(4)-gauge) + N @ S @ N.conj().T
            close(K, K.conj().T)
            close(K @ g, c)
            h = 2*sigma*(z @ np.sin(p))
            close(K, X + X.conj().T - (h/d)*np.eye(4))
            close(np.linalg.norm(K)**2, 2*np.vdot(c, c).real/d+2*h*h/d**2)
            trK += np.trace(K).real
            norm2 += np.linalg.norm(K)**2
            direct_log_grad += 4*sigma*np.sin(p)/(n*d)
            d2logD += 8*(np.cos(p)@(z*z))/d-16*(np.sin(p)@z)**2/d**2
            signed_direct -= 2*((2-2*np.cos(p))@(z*z))/d+24*(np.sin(p)@z)**2/d**2
        # Independently collapse each line using roots of unity.
        for j in range(4):
            others = [i for i in range(4) if i != j]
            perp = (grid[grid[:, j] == 0]+2*sigma*theta/n)[:, others]
            b = (2-2*np.cos(perp)).sum(axis=1)
            rho = np.arccosh(1+b/2)
            phi = 2*sigma*theta[j]
            raw = np.prod(b[:, None]+2-2*np.cos((2*np.pi*np.arange(n)+phi)/n), axis=1)
            collapsed = 2*(np.cosh(n*rho)-np.cos(phi))
            close(raw, collapsed)
            product_log_grad[j] += (4*sigma*np.sin(phi)/collapsed).sum()
    close(direct_log_grad, product_log_grad)
    # Here F has zero angle Hessian at the test point.
    close(trK, -product_log_grad@dF/n**2)
    close(signed_direct, -2*n**4*(z@z)-norm2+d2logD)
    assert bad_corrector > 1e-5  # deleting S leaves nonzero normal drift
    assert abs(trK + 1.5*product_log_grad@dF/n**2) > 1e-5  # omitted orbit volume
    print("n =", n, "trace =", trK, "charged Frobenius square =", norm2,
          "uncorrected drift square sum =", bad_corrector)
print("TC234 finite tests passed")
