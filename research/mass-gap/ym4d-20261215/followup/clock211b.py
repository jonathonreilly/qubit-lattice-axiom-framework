"""HC211b. Small noncommuting tests and a supported graph control."""
from itertools import product
import numpy as np


def from_columns(a):
    u, s, _ = np.linalg.svd(a, full_matrices=False)
    u = u[:, s > 1e-10]
    return u @ u.T


def clock():
    # P positive definite symmetric stochastic, V an average of two times.
    p = np.array([[.88, .09, .03], [.09, .75, .16], [.03, .16, .81]])
    x = p@p
    paths = list(product(range(3), repeat=5))
    a = np.zeros((len(paths), 5, 3))
    for i, path in enumerate(paths):
        w = np.sqrt(np.prod([p[u, v] for u, v in zip(path, path[1:])]))
        for t, value in enumerate(path):
            a[i, t, value] = w
    v = (a[:, 1]+a[:, 3])/2
    identity = np.eye(3)
    assert np.allclose(v.T@v, (identity+x)/2)
    ends = a[:, 0]+a[:, 4]
    l = x @ (identity+x) @ (identity+x) @ np.linalg.inv(2*(identity+x@x))
    assert np.allclose(v.T@from_columns(ends)@v, l)
    # Each projection keeps both ends, together with a different extra column.
    rng = np.random.default_rng(211)
    endpoint = np.hstack((a[:, 0], a[:, 4]))
    extra = rng.normal(size=(len(paths), 2))
    q = from_columns(np.column_stack((endpoint, extra[:, 0]))) @ \
        from_columns(np.column_stack((endpoint, extra[:, 0]+extra[:, 1])))
    k = (q@v).T@(q@v)
    assert np.linalg.norm(k@x-x@k) > 1e-8
    for d in [k-l, v.T@v-k, 3*(identity-x)-2*(identity-k)]:
        assert np.linalg.eigvalsh(d).min() >= -1e-12
    t = np.maximum(2*np.linalg.eigvalsh(k)-1, 0)
    eig = np.linalg.eigvalsh(x)
    assert np.all(t <= eig+1e-12)
    assert np.all(t >= np.maximum(3*eig-2, 0)-1e-12)


def two_arm():
    for rho in [.05, .75, np.exp(-.2)]:
        a = rho/(1+rho)
        matrices = [np.array([[1, a], [0, a]]),
                    np.array([[a, 0], [a, 1]]), np.full((2, 2), a)]
        gram = np.array([[1, rho], [rho, 1]])
        for depth in range(6):
            for word in product(matrices, repeat=depth):
                coeff = np.ones(2)
                for step in word:
                    coeff = step @ coeff
                limit = 1+rho+(1-rho)*a**depth
                assert coeff.sum() <= limit+1e-12
                assert np.sqrt(coeff @ gram @ coeff) <= limit+1e-12
    # True pressure has exponent zero in this example, joint floor exponent >1.
    rho = np.exp(-.2)
    assert abs(3+15*np.log(rho)) < 1e-12
    assert 3+15*np.log(2*rho/(1+rho)) > 1


def graph():
    # Every vertex pair of distance 4 in this tree has its asserted midpoint.
    def shortest(a, b):
        common = 0
        for x, y in zip(a, b):
            if x != y:
                break
            common += 1
        return [a[:i] for i in range(len(a), common, -1)] + \
               [b[:i] for i in range(common, len(b)+1)]
    for x in product(range(4), repeat=2):
        for y in product(range(4), repeat=2):
            path = shortest(x, y)
            if x[0] != y[0]:
                assert len(path) == 5 and path[2] == ()
            else:
                assert len(path) < 5


if __name__ == "__main__":
    clock()
    two_arm()
    graph()
    print("HC211b interval, noncommuting comparison, arm words and tree passed")
