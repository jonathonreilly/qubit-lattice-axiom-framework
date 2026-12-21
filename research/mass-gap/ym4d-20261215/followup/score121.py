"""Finite diagnostics for the predictable score lower. Standard Python 3.
The angular test is a quadrature check outside Wilson theory, not a proof.
"""
from math import exp, log, sin, cos, tau, fsum, isclose
from itertools import product


def close(x, y):
    assert isclose(x, y, abs_tol=3e-11, rel_tol=3e-11), (x, y)


def finite_haar(n=11):
    # Bijective triangular shift and a forbidden simultaneous feedback.
    pairs = list(product(range(n), repeat=2))
    rotation = [((a+3) % n, (b+a*a) % n) for a, b in pairs]
    feedback = [((a+b) % n, (b+a) % n) for a, b in pairs]
    def total(states):
        return sum(1+int(a == b) for a, b in states)
    assert sorted(rotation) == pairs
    assert total(rotation) == total(pairs) == n*n+n
    assert total(feedback) == 2*n*n


def angular_loss(n):
    # New label c, old angles (a,b), initial sign y. The signs y and c
    # are conditionally independent given (a,b). There is a joint face.
    points = [tau*j/n for j in range(n)]
    beta = .81
    face_bound = 2
    max_degree = 2
    penalty = beta * face_bound * max_degree / 2
    loss, tested, before, after = 0., 0., 0., 0.
    label_mass = {-1: 0., 1: 0.}
    for c in (-1, 1):
        def w(a, b):
            return exp(beta * (c*sin(a) + cos(b) + cos(a-b)))
        norm = fsum(w(a, b) for a, b in product(points, repeat=2))
        for y in (-1, 1):
            rows = []
            for a in points:
                entries = []
                for b in points:
                    nu = w(a, b)/norm
                    py = (1+y*(.45*sin(a)+.35*sin(b)))/2
                    S1 = beta*(c*cos(a)-sin(a-b))
                    S2 = beta*(-sin(b)+sin(a-b))
                    X1 = y*.45*cos(a)/(2*py)
                    X2 = y*.35*cos(b)/(2*py)
                    entries.append((a, b, nu, py, S1, S2, X1, X2))
                rows.append(entries)
            data = [v for row in rows for v in row]
            cy = fsum(v[2]*v[3] for v in data)
            label_mass[y] += cy/2
            def conditional(chunk, j):
                return (fsum(v[2]*v[3]*v[j] for v in chunk)
                        / fsum(v[2]*v[3] for v in chunk))
            h1 = conditional(data, 4)
            close(h1, -conditional(data, 6))
            v1 = h1/(2*penalty)
            translated, mgf, dual, predicted = 0., 0., 0., 0.
            for entries in rows:
                h2 = conditional(entries, 5)
                close(h2, -conditional(entries, 7))
                v2 = h2/(2*penalty)
                for a, b, nu, py, s1, s2, _, _ in entries:
                    p = nu*py/2
                    T = v1*s1+v2*s2-penalty*(v1*v1+v2*v2)
                    wshift = w(a+v1, b+v2)/norm
                    assert nu*exp(T) <= wshift + 1e-15
                    translated += wshift
                    mgf += nu*exp(T)
                    dual += p*T
                    predicted += p*(h1*h1+h2*h2)/(4*penalty)
                    loss += p*log(py/cy)
                    before += p*log(2*py)
            close(translated, 1.)
            assert mgf <= 1.+1e-12
            close(dual, predicted)
            tested += predicted
            after += cy/2 * log(2*cy)
    for mass in label_mass.values():
        close(mass, .5)
    close(loss, before-after)
    assert 0. < tested < loss
    return loss, tested


if __name__ == '__main__':
    finite_haar()
    coarse = angular_loss(48)
    fine = angular_loss(96)
    for a, b in zip(coarse, fine):
        close(a, b)
    print("Angular information loss, score lower", *fine)
    print("Finite triangular shift and angular diagnostics passed.")
