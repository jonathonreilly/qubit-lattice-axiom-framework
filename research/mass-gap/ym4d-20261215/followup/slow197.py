"""SE197 endpoint, penalty and exterior checks on a finite reversible law."""
import numpy as np


def rare_tilt():
    # Endpoints i,j, hidden state at the middle, an unbounded-scale row vector.
    p = np.array([1.-1e-7, 1e-7])
    a = np.array([0., 1/np.sqrt(p[1])])
    r = (1-1e-5)*np.eye(2) + 1e-5 * np.ones((2, 1)) * p
    w = p[:, None, None] * r[:, :, None] * r[None, :, :]
    marked = w * a[:, None, None]**2
    interior = np.array([-.1, .9])[None, :, None]
    residual = np.sum(w*interior, axis=1) / w.sum(axis=1)
    mask = residual[:, None, :] / 2
    cost = np.sum(marked * residual[:, None, :]**2)
    gain = np.sum(marked * (mask*interior - mask**2/2))
    assert abs(cost-8*gain/3) < 1e-12
    assert abs(cost-8*np.sum(marked*mask*interior)/3) > .2
    extremizer = a[:, None] * residual / np.sqrt(cost)
    assert abs(np.sum(w.sum(axis=1) * extremizer**2)-1.) < 1e-12
    assert abs(np.sum(w * a[:, None, None] * interior * extremizer[:, None, :])**2 - cost) < 1e-12
    assert cost > 40 * np.sum(w.sum(axis=1) * residual**2)
    drift = np.sum(w * (a[:, None, None]-a[None, None, :])**2)
    loss = 1 - (p*a) @ r @ r @ a
    assert abs(drift-2*loss) < 1e-13


def gaussian_square():
    # Correlated residuals. Direct determinant versus trace upper.
    b = np.array([[1., -.3], [2., .2], [-.7, .8]])
    c = b @ b.T
    t = 1/(4*np.linalg.norm(c, 2))
    log_moment = -.5 * np.linalg.slogdet(np.eye(3)-2*t*c)[1]
    assert t*np.trace(c) < log_moment <= 2*t*np.trace(c)
    assert np.linalg.eigvalsh(np.eye(3) - 6*t*c)[0] < 0


if __name__ == '__main__':
    rare_tilt()
    gaussian_square()
    print('rare label, penalty, exterior dual, endpoint shift and Gaussian moment passed')
