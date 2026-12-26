"""Small diagnostics for LP211b. Python 3 and NumPy."""
import numpy as np


def projection_test():
    # Prefix filtration in an orthonormal basis.  Each projection has radius 1.
    rng = np.random.default_rng(211)
    n, radius, count = 30, 8, 40
    start = np.eye(n)[:, 0]
    h = np.arange(n)
    chi = np.clip(1.5 - 2*h/radius, 0, 1)
    z = .08
    M = np.exp(z*np.minimum(radius, h))
    actual = frozen = start
    losses = []
    defects = []
    seq = []
    for j in range(count):
        d = np.eye(n)
        a = np.eye(n)
        for i in range(j % 2, n-1, 2):
            phi = rng.uniform(.35, 1.2)
            u = np.array([np.cos(phi), np.sin(phi)])
            p = np.outer(u, u)
            d[i:i+2, i:i+2] = p
            if i+1 < radius:
                a[i:i+2, i:i+2] = p
        assert np.linalg.norm(a @ d-d) < 1e-12
        prev = actual
        actual = d @ prev
        frozen = a @ frozen
        loss = prev - actual
        losses.append(loss @ loss)
        assert np.linalg.norm((a-d) @ (chi*loss)) < 1e-12
        defect = a @ (chi*loss) - (chi*actual-a @ (chi*actual))
        assert np.linalg.norm(defect - (a @ (chi*prev)-chi*actual)) < 1e-12
        defects.append(defect)
        seq.append(a)
        tilted = M[:, None]*d/M[None, :]
        assert np.linalg.norm(tilted-d, 2) <= np.expm1(z)
    assert abs(sum(losses) + actual @ actual - 1) < 1e-12
    check = np.zeros(n)
    for a, defect in zip(seq, defects):
        check = a @ check + defect
    assert np.linalg.norm(check - (frozen-chi*actual)) < 1e-12
    assert np.linalg.norm(frozen-actual) > 1e-10


def bit_test():
    def walk(lam, steps, radius):
        q = 2*lam/(1+lam**2)
        mass = np.zeros(2*steps+1)
        mass[steps] = 1
        for _ in range(steps):
            out = np.zeros_like(mass)
            for i, v in enumerate(mass):
                if not v:
                    continue
                if abs(i-steps) == radius:
                    out[i] += v
                else:
                    out[i-1] += .5*q*v
                    out[i+1] += .5*q*v
            mass = out
        return mass @ (lam**np.abs(np.arange(-steps, steps+1)))
    for lam in (.1, .67, .95, .999):
        for radius in range(2, 13):
            x = lam**(2*radius)
            for k in (1, 2, 7, 12, 43):
                r = walk(lam, 2*k-1, radius)
                assert r+1e-13 >= 2*x/(1+x)
                if radius > 2*k-1:
                    assert abs(r-walk(lam, 2*k-1, radius+1)) < 1e-13


if __name__ == "__main__":
    projection_test()
    bit_test()
    print("LP211b weighted blocks, losses, telescope and stopped signs passed")
