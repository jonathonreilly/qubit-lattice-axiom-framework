"""EX197 finite algebra and conditioning controls. Python 3 and NumPy."""
import math
import numpy as np


def separation():
    # h = grad(a*(x^2*y + x*y^2)), ordinary first coordinate is the local one.
    a = .025
    def h(v):
        x, y = v
        return a*np.array([2*x*y+y*y, x*x+2*x*y])
    proj = np.diag([1., 0.])
    other = np.eye(2) - proj
    for x in np.linspace(-3., 3., 17):
        for y in np.linspace(-3., 3., 11):
            g = np.array([x, y])
            delta = -other @ h(g)
            ds = -2*a*np.array([[0., 0.], [x+y, x]])
            assert np.linalg.norm(ds) < .4
            moved = g + delta
            np.testing.assert_allclose(proj @ moved, proj @ g, atol=1.e-15)
            np.testing.assert_allclose(other @ (g-h(g)),
                                       other @ (moved-h(other @ moved)), atol=1.e-15)
            phi = lambda z: math.exp(-np.dot(z,z)/2)
            jplus = np.linalg.det(np.eye(2)+ds)
            jminus = np.linalg.det(np.eye(2)-ds)
            lhs = phi(g)**2 / (phi(moved)*jplus)
            rhs = phi(g-delta)*jminus*math.exp(delta@delta)/np.linalg.det(np.eye(2)-ds@ds)
            assert abs(lhs-rhs) < 1.e-13
            if x == 3. and y == 3.:
                assert abs(lhs-jplus*lhs) > .1*lhs
                assert abs(lhs-phi(g-delta)*jminus*math.exp(delta@delta)) > .01*lhs
    # Boundary sign is correlated with the interior through a centered square.
    # Here take just h_y = a*x^2.  Conditional on |x| the sign mean is
    # -erf(a*x^2/sqrt(2)), strictly decreasing in x^2.
    xs = np.array([-2., -1., 1., 2.])
    mark = xs**2 - 2.5
    means = np.array([-math.erf(a*x*x/math.sqrt(2)) for x in xs])
    assert mark @ means < -.1
    assert abs(mark.mean()*means.mean()) < 1.e-15


def curl_projection():
    # Complexified Fourier block on a thin torus. The ordinary slice differs
    # from the shifted transverse space.  The face covariance is a projector.
    for m, lengths in [(3, np.array([144,144,144,8])),
                       (8, np.array([384,384,384,60]))]:
        low = 1/math.sqrt(m*min(lengths))
        freq = [2*np.abs(np.sin(np.pi*np.arange(n)/n)) for n in lengths]
        # Product majorant to the low-frequency count.  No inverse powers.
        count = math.prod(int(np.sum(v <= low)) for v in freq)
        assert count <= 16*np.prod(lengths)*low**4
        for index in ([1,0,0,0], [1,2,3,1]):
            p = 2*math.pi*np.array(index)/lengths
            u = np.exp(1j*p)-1
            w = np.exp(1j*(p+[0.,0.,0.,2.4/lengths[-1]]))-1
            a = np.eye(4)
            wedge = np.array([w[i]*a[j]-w[j]*a[i]
                              for i in range(4) for j in range(i+1,4)])
            _, _, vh = np.linalg.svd(u.conj()[None, :])
            b = wedge @ vh[1:].conj().T
            cov = b @ np.linalg.solve(b.conj().T@b, b.conj().T)
            goal = wedge @ wedge.conj().T / (w.conj()@w)
            np.testing.assert_allclose(cov, goal, atol=1.e-12)
            wrong = b@b.conj().T / (u.conj()@u)
            if index[3] == 0:
                assert np.linalg.norm(wrong-goal) > 1


if __name__ == '__main__':
    separation()
    curl_projection()
    print("EX197 coordinate, determinant, mask and curl tests passed")
