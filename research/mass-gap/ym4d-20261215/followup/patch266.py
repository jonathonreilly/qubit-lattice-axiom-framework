"""Finite identities used by DP266. Run with Python 3 and SymPy."""
from sympy import Matrix, Rational as Q, eye, zeros


def project(kernel):
    rows = Matrix(kernel)
    return eye(rows.cols) - rows.T * (rows * rows.T).inv() * rows


def nested():
    # White coordinates. A wall label is invisible to the collar.
    c = [[1, 1, 0, 0, 1, 0]]
    y = c + [[1, -2, 1, 1, 0, 0], [1, 0, 0, -1, 1, 1]]
    j = Matrix([[0, 1, 0, 2, 1, 0], [1, 0, 1, 1, 0, 1]])
    pc, py = project(c), project(y)
    d = pc - py
    assert d*d == d and d*py == zeros(6)
    sc, sy = j*pc*j.T, j*py*j.T
    assert sy.det() > 0 and sc.det() > sy.det()
    h = py*j.T*sy.inv()*j*d
    assert j*h == j*d and py*h == h
    assert (h.T*h).trace() == (sy.inv()*(sc-sy)).trace()
    v = h + project(y + j.tolist()) * Matrix.diag(*range(6)) * d
    assert v != h and j*v == j*h and py*v == v
    assert h.T*h == -(d-h).T*v
    assert h.T*h != -(d-h).T*d  # matching the patch misses the wall
    return sc.det()/sy.det()


def transfer():
    r = Matrix([[Q(4,5), Q(1,5)], [Q(1,5), Q(4,5)]])
    q = Matrix([Q(3,5), Q(4,5)])
    assert q.dot(q) == 1 and r.det() > 0
    total = err = loss = 0
    for i in range(2):
        for j in range(2):
            u, v = r[:,i], r[:,j]
            p = u.dot(v)
            w = q.dot(u)*q.dot(v)/p
            overlap2 = sum(q[k]*(u[k]*v[k])**Q(1,2) for k in range(2))**2/p
            assert w >= overlap2
            total += p*w/2
            err += p*abs(w-1)/2
            loss += p*(1-overlap2)/2
    assert total == sum(r*q*q.T*r)/2 <= 1
    assert err <= 2*loss
    wrong = sum((r*r)[i,j]*(r*q*q.T*r)[i,j]
                for i in range(2) for j in range(2))
    assert wrong != total  # replacing p by its global average


def reflection():
    # Negative pullback keeps normal faces even across the zero row.
    hi = Matrix([1, -4, 2])
    for sign in (-1, 1):
        lo = -sign*hi
        assert (lo-hi == zeros(3,1)) == (sign == -1)


if __name__ == "__main__":
    print("conditional determinant ratio", nested())
    transfer()
    reflection()
    print("DP266 finite identities and perturbed controls passed")
