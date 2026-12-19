"""Geometric affinity from joint precision matrices and tilted score traces."""
from controls import eye, inv, kl, kron, memory, np, pin_rows, priority, rng, sys


def ld(A):
    assert np.max(abs(A-A.T)) < 1e-10
    value = 2*np.log(np.diag(np.linalg.cholesky(A))).sum()
    assert abs(value - np.log(np.linalg.eigvalsh(A)).sum()) < 1e-10
    return value


def geometric(A, B):
    Q = inv((inv(A) + inv(B))/2)
    return (ld(A) + ld(B))/4 - ld(Q)/2, Q


def check():
    err, extra, twist = [], [], []
    for d in (2, 4, 9):
        for u in (.35, 1., 2.3, 4.):
            w = u/d
            kappa = 2*np.cosh(w) - 2
            U = inv(pin_rows(d, False) + kappa*eye(4*d))[::d, ::d]/d
            P = inv(pin_rows(d, True) + kappa*eye(4*d))[::d, ::d]/d
            swap = eye(4)[[0, 3, 2, 1]]
            c = np.array([1., 0., -1., 0.])/np.sqrt(2)
            base, orig = geometric(P, swap@P@swap.T)
            err.append(np.max(abs(orig-U)))
            alpha = 2*d*np.sinh(w)/np.tanh(u)
            b = d*np.sinh(w)/np.sinh(u)
            for t in (.01, .35, 1., 15.):
                N = np.diag([0., 2*t, 0., 2*t])
                A, B = P+N, swap@P@swap.T+N
                score, geom = geometric(A, B)
                D = 1/(alpha+1/(2*t))
                a = alpha-4*b*b*D
                moved = U + (1/a-1/alpha)*np.outer(c, c)
                err.append(np.max(abs(moved+N-geom)))
                err.append(abs(score-base-kl(moved, U)+2*b*b*D/a))
                err.append(abs(score-.5*np.log((A[0, 0]*A[1, 1]) /
                                                np.linalg.det(A[:2, :2]))))
                slope = (inv(A)-inv(B))[[1, 3]]
                err.append(abs(np.trace(slope@geom@slope.T)/4 -
                               b*b*D*D/(t*t*a)))
                extra.append((kl(U+N, A)+kl(U+N, B))/2-score)
    # Common non-coordinate projection of multiple spatial modes and
    # a colour rotation on one of the alternative edges.
    for n in (5, 9):
        Q, _ = np.linalg.qr(rng.normal(size=(n, n-2)))
        c = np.linspace(.27, 1.6, n)
        L = Q.T @ np.diag(c**2+.5) @ Q
        J = Q.T @ np.diag(c) @ Q
        assert np.linalg.norm(J@L-L@J) > 1e-6
        K = L + .8*eye(n-2)
        pair = np.block([[L, J], [J, K]])
        target = 1.5*(ld(L)+ld(K)-ld(pair))
        A = kron(kron(eye(2), pair), eye(3))
        swap = kron(eye(4)[[0, 3, 2, 1]], eye(3*(n-2)))
        B = swap@A@swap.T
        base, tilt = geometric(A, B)
        err.append(abs(base-target))
        r = 3*(n-2)
        err.append(np.max(abs(tilt[:r, r:2*r]-kron(J, eye(3))/2)))
        for angle in (.2, 1.7, np.pi):
            D = eye(len(B))
            v, s = np.cos(angle), np.sin(angle)
            D[:r, :r] = kron(eye(n-2), np.array([[v, -s, 0.],
                                                  [s, v, 0.], [0., 0., 1.]]))
            twist.append(geometric(A, D@B@D.T)[0]-base)
    print(f"48 time and 2 compressed tests   max error {max(err):.4g}")
    print(f"unchanged contrast max excess {max(extra):.6g}")
    print(f"6 misaligned wiring costs   min excess {min(twist):.6g}")
    assert max(err) < 1e-9 and min(extra) > -1e-10
    assert max(extra) > .01 and min(twist) > 1e-6
    print("PASS")
    print("Python", sys.version.split()[0], "NumPy", np.__version__,
          "nice", priority, "peak bytes", memory(), file=sys.stderr)


if __name__ == "__main__":
    check()
