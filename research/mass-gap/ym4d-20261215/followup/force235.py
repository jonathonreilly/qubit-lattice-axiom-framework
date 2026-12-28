"""Alternating Wilson example on the invariant period-two subspace. NumPy."""
from itertools import combinations
import numpy as np


def close(a, b):
    np.testing.assert_allclose(a, b, atol=1e-10, rtol=1e-10)


def mul(q, r):
    a, b, c, d = q
    e, f, g, h = r
    return np.array([a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
                     a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e])


def chain(words):
    out = one
    for q in words:
        out = mul(out, q)
    return out


def inv(q):
    return q*conjugate


def move(x, i):
    return x ^ (i >= 2)


one, I, J, K = np.eye(4)
conjugate = np.array([1., -1., -1., -1.])
faces = [(x, i, j) for x in (0, 1) for i, j in combinations(range(4), 2)]
cubes = [(x, i, j, k) for x in (0, 1) for i, j, k in combinations(range(4), 3)]


def section(n):
    return slice(4*n, 4*n+4)


def run(delta, tau):
    s, c = np.sin(delta), np.cos(delta)
    u = [[one*c+K*a, one*c+I*a, one, one] for a in [s, -s]]
    vel = [K, tau*I, one*0, one*0]
    h = np.zeros(192)
    Z = np.zeros(192)
    Y = np.zeros(48)
    D = np.zeros((32, 48))
    S = np.zeros((12, 48))
    lift = np.zeros((192, 48))
    jac = np.zeros((192, 24))
    for n, (x, i, j) in enumerate(faces):
        a = s*(-1)**x
        Y[section(n)] = {(0, 1): J, (0, 2): -a*K/2, (0, 3): -a*K/2,
                         (1, 2): -a*I/2, (1, 3): -a*I/2,
                         (2, 3): 0*I}[i, j]
        edges = [(x, i), (move(x, i), j), (move(x, j), i), (x, j)]
        factors = [u[y][l] for y, l in edges]
        A = chain(factors[:2])
        B = chain(factors[:1:-1])
        S[n, section(n)] = (A+B)/2
        q = factors[:2]+[inv(t) for t in factors[2:]]
        for r in range(4):
            rows = section(4*n+r)
            R = chain(q[:r])
            for l, e in enumerate(np.eye(4)):
                lift[rows, 4*n+l] = chain([inv(R), e, inv(B), R])/2
            indices = [(t+r) % 4 for t in range(4)]
            w, dw, ddw = one, np.zeros(4), np.zeros(4)
            for t in indices:
                y, l = edges[t]
                v = vel[l]
                dq = mul(v, factors[t])
                if t >= 2:
                    dq = inv(dq)
                ddq = -np.dot(v, v)*q[t]
                ddw = mul(ddw, q[t])+2*mul(dw, dq)+mul(w, ddq)
                dw = mul(dw, q[t])+mul(w, dq)
                w = mul(w, q[t])
                for j0, e in enumerate([I, J, K]):
                    moved = q.copy()
                    tmp = mul(e, factors[t])
                    moved[t] = inv(tmp) if t >= 2 else tmp
                    jac[rows, 12*y+3*l+j0] += chain([moved[k] for k in indices])/2
            h[rows] = (w-one)/2
            Z[rows] = ddw/2
    for n, (x, i, j, k) in enumerate(cubes):
        for a, b, d in [(i, j, k), (j, k, i), (k, i, j)]:
            sign = 1 if b < d else -1
            def idx(y):
                return faces.index((y, min(b, d), max(b, d)))
            for t, e in enumerate(np.eye(4)):
                D[section(n), 4*idx(move(x, a))+t] += sign*mul(u[x][a], e)
                D[section(n), 4*idx(x)+t] -= sign*mul(e, u[move(move(x,b),d)][a])
    G = jac@jac.T
    A = G+lift@(D.T@D+S.T@S)@lift.T+np.eye(192)-lift@lift.T
    y = lift@Y
    force = jac.T@h
    signed = force[2]-force[14]
    close(signed, 2*(4*np.sin(2*delta)+4*s**3*c))
    assert abs(signed-8*np.sin(2*delta)) > 1e-6
    close(D@Y, 0)
    close(S@Y, 0)
    close(jac.T@y, 0)
    close(A@y, 0)
    close(y@y, 2*(1+s*s))
    close(h@y, -4*s*s)
    close(A@h, G@h)
    damaged = Y.copy()
    for n, (x, i, j) in enumerate(faces):
        if (i, j) != (0, 1):
            damaged[section(n)] *= -1
    assert np.linalg.norm(jac.T@lift@damaged) > s
    # This finite threshold gives a low spectral projector, not a test
    # of exact multiplicity of zero. The analytic vector checks are above.
    spec, O = np.linalg.eigh(A)
    low = O[:, spec <= 1]
    x = np.hstack([v[1:] for v in vel]*2)
    actual = (h@low)@(low.T@Z)/(delta**2*(x@x))
    whole = (h@Z+np.linalg.norm(jac@x)**2)/(delta**2*(x@x))
    expected = (4*s*s*(c*c-s*s)+8*tau*s*s*c*c)/delta**2
    close(whole, expected)
    assert abs(actual+4*tau) <= 12*delta
    assert actual*whole < 0
    return actual, whole


if __name__ == '__main__':
    for tau in [-1, 1]:
        for d in [.13, .04, .015]:
            print(tau, d, *run(d, tau))
    print('Transverse alternating fields have the asserted null vector. '
          'Wrong mixed signs rejected.')
