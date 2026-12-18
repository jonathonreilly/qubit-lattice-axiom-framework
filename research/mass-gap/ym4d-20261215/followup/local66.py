"""LC66. Check reflected dyadic paths, facing-pair geometry and transfer signs."""
from itertools import product
import numpy as np


def paths(m):
    origin = np.zeros(4, int)
    box = 4 * m

    def dyadic(x):
        p = origin.copy()
        vertices = [p.copy()]
        stride = box // 2
        while stride:
            for k in range(4):
                if x[k] & stride:
                    for _ in range(stride):
                        p[k] += 1
                        vertices.append(p.copy())
            stride //= 2
        return np.array(vertices)

    count = 0
    for x in product((m, 2*m, 3*m), repeat=4):
        p = dyadic(x)
        assert np.all(p[-1] == x)
        p[:, 0] = box - p[:, 0]
        connector = np.zeros((box, 4), int)
        connector[:, 0] = np.arange(box)
        joined = np.vstack([connector, p])
        assert np.max(np.abs(joined[1:] - joined[:-1]).sum(1)) == 1
        assert np.all((0 <= joined) & (joined <= box))
        assert not np.array_equal(dyadic(joined[-1]), p)
        count += 1
    print(f"m={m}  reflected paths {count}")


def transfer(m, r):
    w = r + 4*m
    lag = 2*w + 4*m
    B = 12*w
    centers = np.array([r+2*m, -r-2*m])
    gaps = lag + centers[None, :] - centers[:, None]
    assert gaps[0, 1] == 8*m
    assert np.count_nonzero(gaps < 2*r) == 1
    T = np.array([[1., .08, .03], [.08, .98, .04], [.03, .04, 1.07]])
    T /= np.linalg.eigvalsh(T)[-1]

    def power(t):
        return np.linalg.matrix_power(T, t)

    # A deliberately asymmetric reading in each 4m step cell.
    K = power(m) @ np.diag([.8, -.5, .6]) @ power(2*m) @ np.diag([.9, .3, -.4]) @ power(m)
    assert np.linalg.norm(K - K.T) > .001
    D = power(2*w-4*m) @ K
    O = D - D.T
    Z = np.trace(power(2*B))

    def cor(t):
        return -np.trace(O @ power(t-2*w) @ O @ power(2*B-t-2*w)) / Z

    # Full difference computed by adding the four cell pairings separately.
    signed = 0.
    near = 0.
    for i, U in enumerate((K, K.T)):
        for j, V in enumerate((K, K.T)):
            d = gaps[i, j]
            value = np.trace(U @ power(d-4*m) @ V @ power(2*B-d-4*m)) / Z
            signed -= (-1)**(i+j) * value
            if i == 0 and j == 1:
                near = value
    assert abs(signed-cor(lag)) < 1e-13
    assert abs(near - np.trace(K.T @ power(2*B-12*m) @ K @ power(4*m))/Z) < 1e-13
    data = np.array([cor(t) for t in range(2*w, B+1)])
    assert np.min(data) > 0
    assert np.min(np.diff(np.log(data), 2)) > -1e-8
    assert np.log(data[-1]) >= np.log(data[0]) + (B-2*w)/(4*m)*np.log(data[4*m]/data[0])-1e-10
    print(f"m={m}  r={r}  lag={lag}  facing gap {gaps[0, 1]}  all four terms agree")


if __name__ == "__main__":
    for size in (2, 4, 8, 16):
        paths(size)
    for size in (1, 2):
        transfer(size, 6*size)
