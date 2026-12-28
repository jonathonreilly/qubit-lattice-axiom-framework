"""Finite algebra checks for HH234. Run with Python 3 and NumPy."""
import itertools
import numpy as np

eye = np.eye(3)
eye12 = np.eye(12)


def star(x):
    return x.T.conj()


def close(x, y):
    np.testing.assert_allclose(x, y, atol=5e-11, rtol=5e-11)


def test(k, z):
    # Build the six linear face curls directly. For each individual axis
    # variation the constant connection is flat. Add their first derivatives.
    e = np.exp(1j*k)
    g = 1-e
    c = np.array([np.cross(eye, w).T for w in z])  # Y -> Y cross w
    G = np.vstack([u*eye for u in g])
    C = np.vstack([(1+u)*b for u, b in zip(e, c)])
    B = np.zeros((12, 12), complex)
    J = np.zeros_like(B)
    J_bad = np.zeros_like(B)
    for i, j in itertools.combinations(range(4), 2):
        R = np.zeros((3, 12), complex)
        D = R.copy()
        bad = R.copy()
        for a, b, sign in [(i, j, 1), (j, i, -1)]:
            sl = slice(3*a, 3*a+3)
            R[:, sl] = sign*g[b]*eye
            # Derivative of 1 - phase_b Ad(U_b) and the parallel frame.
            bad[:, sl] = sign*2*e[b]*c[b]
            D[:, sl] = bad[:, sl] - sign*g[b]*c[a]
        B += star(R)@R
        J += star(D)@R + star(R)@D
        J_bad += star(bad)@R + star(R)@bad
    d = np.vdot(g, g).real
    H = eye12 - G@star(G)/d
    close(B, d*H)
    S = np.kron(np.eye(4), 2j*np.einsum('i,ijk->jk', np.sin(k), c))
    close(H@J@H, 2*S@H)
    close(J@G, -B@C)
    assert np.linalg.norm(J_bad@G+B@C) > 1e-3
    M = (C@star(G)+G@star(C)-S)/d
    Mh = -S@H/d
    close(M, star(M))
    close(M@G, C)
    close(B@M+M@B, -J)
    close(H@M@H, Mh)
    old = M-Mh
    close(old@G, C)
    assert np.linalg.norm(B@old+old@B+J) > 1e-3
    for N in (1, 3, 11):
        p = sum(np.linalg.matrix_power(eye12-B/16, j) for j in range(N))/16
        R = B@p@p
        phi = -R@J@R/4
        T = B@phi+phi@B
        r = 1-(1-d/16)**N
        close(T, r**4*Mh)
        close(-2*np.vdot(J, phi).real-np.linalg.norm(T)**2,
              (2*r**4-r**8)*np.linalg.norm(Mh)**2)


if __name__ == '__main__':
    rng = np.random.default_rng(1221)
    for _ in range(30):
        test(rng.uniform(-np.pi, np.pi, 4), rng.normal(size=(4, 3)))
    print("HH234: curl, parallel frames, gauge and horizontal costs verified on 30 symbols")
