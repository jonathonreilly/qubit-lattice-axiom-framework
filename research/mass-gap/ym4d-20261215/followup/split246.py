"""MS246. Run python3 -E split246.py with SymPy. Exact finite diagnostics."""
from sympy import Matrix, Rational as Q, diag, eye, zeros, sqrt, simplify
from itertools import product
from math import factorial


def positive(matrix):
    assert matrix == matrix.T
    return all(matrix[:j, :j].det() > 0 for j in range(1, matrix.rows+1))


def pinning(s=8):
    # Explicitly list the spatial plaquettes containing either free link.
    def step(x, i):
        return tuple((a + (j == i)) % s for j, a in enumerate(x))

    free = {((0, 0, 0), 0), ((0, 1, 0), 0)}
    other = {e: [] for e in free}
    shared = []
    for x in product(range(s), repeat=3):
        for i, j in [(0, 1), (0, 2), (1, 2)]:
            face = {(x, i), (step(x, i), j), (step(x, j), i), (x, j)}
            touched = face & free
            if len(touched) == 2:
                shared.append(face)
            if len(touched) == 1:
                parallel, = [e for e in face - free if e[1] == 0]
                other[next(iter(touched))].append(parallel)
    assert len(shared) == 1
    assert all(len(es) == 3 for es in other.values())
    assert len(set().union(*other.values())) == 6
    # A real great-circle regular pentagon. Any one omitted leaves norm one.
    c, b = (sqrt(5)-1)/4, -(sqrt(5)+1)/4
    pentagon = [Matrix([1, 0])] + [Matrix([x, sign*sqrt(1-x*x)])
                                    for x in (c, b) for sign in (1, -1)]
    assert all(simplify(z.dot(z)) == 1 for z in pentagon)
    assert sum(pentagon, zeros(2, 1)) == zeros(2, 1)
    assert sum(pentagon[1:], zeros(2, 1)) != zeros(2, 1)
    # cosh(2) upper by bounding the tail after degree 6 geometrically.
    terms = [Q(2**j, factorial(j)) for j in range(0, 10, 2)]
    cmax = sum(terms[:-1]) + terms[-1]/(1-Q(4, 90))
    assert cmax < 4 and 4*Q(1, 2)/(1+(cmax-1)/4) > 1
    assert 2*sqrt(20)/11 + Q(16, 121) < 1
    assert 1 + sqrt(2)*(sqrt(3)+2)/2 < 4


def gaussian(Sigma, cross, d, beta, t):
    # Raw covariances, with the pins independent conditional on the row.
    n = Sigma.rows
    cov = Matrix.vstack(*(Matrix.hstack(*(
        Sigma if i == j else cross if not i or not j else
        cross*Sigma.inv()*cross for j in range(d+1))) for i in range(d+1)))
    assert positive(cov)
    G = cov.inv()
    D = diag(*([1]*n + [d]*(n*d)))
    A = G*D
    U = (A+t*eye(A.rows)).inv()[:, :n]
    S = G[:, :n]*U[:n, :]
    Kform = (cov*A*U)[:n, :]
    K = Sigma.inv()*Kform
    B = Sigma.inv()*G[:n, :n].inv()
    assert Kform == (G+t*D.inv()).inv()[:n, :n]
    assert (cov*S)[:n, :] == Kform
    assert (cov*S)[n:, :] == zeros(d*n, n)
    assert S.T*cov*S == K.T*Sigma*B.inv()*K
    J = U.T*D*U
    assert Kform-K.T*Sigma*K-t*J == (A*U).T*cov*(A*U)-K.T*Sigma*K
    mixed = zeros(n)
    for j in range(1, d+1):
        cut = slice(j*n, (j+1)*n)
        block = G[:n, cut]
        assert (beta**2*eye(n)-block*block.T).is_positive_semidefinite
        mixed += U[:n, :].T*block*U[cut, :]
    central = U[:n, :].T*U[:n, :]
    assert S.T*cov*S == Kform - t*central - d*(mixed+mixed.T)/2
    a = d*beta/2
    upper = (a+t)*B*(a*B+t*eye(n)).inv()
    assert positive(Sigma*(upper-K))
    if n == 2:
        assert K*B != B*K
        total = zeros(n)
        for i in range(n):
            part = G[:, i]*U[i, :]
            total += part.T*cov*part
        # Exact inverse costs in the first Gaussian degree. For each
        # scalar color, the conditional variance is inverse precision.
        price_H = Kform.T*diag(*G[:n, :n].diagonal())*Kform
        price_R = Kform.T*diag(*Sigma.inv().diagonal())*Kform
        assert price_H == total
        assert positive(price_H-price_R)
        assert abs(G[0, 1]) <= 12*beta
        assert positive(Kform+(6+sqrt(37))*beta*J-total)
    return K, upper


def tests():
    pinning()
    for d in [1, 2]:
        gaussian(Matrix([[2, 1], [1, 3]]), diag(1, Q(1, 2)), d, Q(1), Q(2, 7))
        for m in (16, 128, 1024):
            scores = []
            for j in (1, m):
                r = 1-Q(1, m*j)
                beta, t = Q(7), Q(7, m)
                var = r/(beta*(1-r*r))
                k, upper = gaussian(Matrix([[var]]), Matrix([[r*var]]), d, beta, t)
                score = k[0]
                assert score == 1/(1+t*var*(1+r*r/(1+t*r/(d*beta))))
                assert upper[0]-score < Q(2, m)
                # The one-step rate is essential. Halving a fails near r=1.
                a = d*beta/4
                b = (1-r*r)/(1+(d-1)*r*r)
                assert (a+t)*b/(a*b+t) < score
                scores.append(score)
                assert r**(2*m) < 1
            assert abs(scores[0]-Q(1, 2)) < Q(2, m)
            assert scores[1] < Q(2, m)
            assert (1-Q(1, m*m))**(2*m) > 1-Q(2, m)
    print("MS246: pinned geometry, mixed forms, noncommuting order and Gaussian controls verified on the stated examples.")


if __name__ == "__main__":
    tests()
