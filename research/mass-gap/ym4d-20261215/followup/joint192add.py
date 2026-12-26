"""Full depth/offset tangent test for JM192 section 3. Uses AH192 operations."""
import numpy as np
from staples192 import near, inv, product, smear


def test(scale):
    n, alpha = 4, .14
    sizes = (8, 9, 3)
    links = near(scale*np.cos(.765*np.arange(9*np.prod(sizes))).reshape((3,)+sizes+(3,)))

    def observe(v):
        u = links.copy()
        for k, change in enumerate(v):
            i = (0, 4, 4+k, 1)
            u[i] = product(u[i], near(change))
        out = []
        for j in range(n):
            z = np.array([1., 0., 0., 0.])
            for q in u[0, :, 4, 1]:
                z = product(z, q)
            out.append(z)
            if j+1 < n:
                u = smear(u, alpha)
        return np.stack(out)

    y = observe(np.zeros((n, 3)))
    h = 1e-5
    jac = []
    for v in np.eye(3*n).reshape(3*n, n, 3):
        column = (observe(h*v)-observe(-h*v))/(2*h)
        jac.append(product(inv(y), column)[..., 1:].ravel())
    a = np.stack(jac).T
    sv = np.linalg.svd(a, compute_uv=False)
    for j in range(n):
        assert np.linalg.norm(a[3*j:3*j+3, 3*j+3:]) < 1e-12
        if scale == 0:
            assert np.linalg.norm(a[3*j:3*j+3, 3*j:3*j+3]-alpha**j*np.eye(3)) < 1e-8
    assert sv[-1] > 1e-5
    assert np.linalg.matrix_rank(a[:, :-3]) == 3*(n-1)
    print("four depths, input scale", scale, "rank", np.linalg.matrix_rank(a),
          "least singular", round(sv[-1], 7))


if __name__ == "__main__":
    test(0.)
    test(.01)
