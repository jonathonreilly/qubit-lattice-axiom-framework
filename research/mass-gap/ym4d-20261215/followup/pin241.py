"""PB241. Exact finite diagnostics, no Wilson gap inference. Requires SymPy."""
from itertools import product
from sympy import Matrix, Rational as R, ones, eye, diag, integrate, factorial, symbols


def oscillator():
    for n, r in product((2, 3, 5, 8, 17), (R(1, 2), R(9, 10), R(123, 124))):
        G = Matrix(n+1, n+1, lambda i, j: r**abs(i-j))
        c = sum(r**i for i in range(1, n))/(1+r**n)
        h = Matrix([-c]+[1]*(n-1)+[-c])
        w = [i*(n-i) for i in range(1, n)]
        S, Q = sum(w), sum(z*z for z in w)
        assert 5*Q == (n*n+1)*S
        s = (1/r-r)/2
        m = (1/r+r)/2-1
        v = (h.T*G*h)[0]
        L = Matrix(n-1, n-1, lambda i, j: 2*int(i == j)-int(abs(i-j) == 1))
        d = (L+2*m*eye(n-1)).inv()*ones(n-1, 1)
        assert G*h == Matrix([0]+list(2*s*d)+[0])
        assert v == 2*s*sum(d) and v >= S*s/(1+m*Q/S)
        beta = R(7)
        C = G/(2*beta*s)
        # Solve A acting on coefficients of linear functions of the raw coordinates.
        A = C.inv()*diag(n, *w, n)
        gradient = A.inv()*h
        J = (h.T*C*gradient)[0]/(h.T*C*h)[0]
        assert J == sum(x*x/y for x, y in zip(d, w))/(beta*sum(d))
        assert 2*beta*J >= 1/(1+m*Q/S)
        wrong = Matrix([-(n-1)*R(1, 2)]+[1]*(n-1)+[-(n-1)*R(1, 2)])
        assert (G*wrong)[0] != 0
    print('Rational covariance and Gaussian inverse. Wrong endpoint coefficient detected.')


def flux():
    # Interior and exterior differences on two cross-classified bits with non-product weights.
    D = Matrix([[1, -1, 0, 0], [0, 0, 1, -1]])
    F = Matrix([[1, 0, -1, 0], [0, 1, 0, -1]])
    W = diag(2, 3, 4, 7)
    U = W.inv()*D.T
    T = W.inv()*F.T
    B = U*D
    A = B+3*T*F
    p = Matrix([1, 2, 3, 4])
    h = A*p
    b = 3*F*p
    k = h-T*b
    assert k == B*p and (W*k)[0]+(W*k)[1] == 0
    assert (W*(h+T*b))[0]+(W*(h+T*b))[1] != 0
    assert (p.T*W*h)[0] == (p.T*W*k)[0]+(b.T*b)[0]/3
    assert (p.T*W*h)[0] != (p.T*W*k)[0]+(b.T*b)[0]
    print('Divergence identity. Wrong sign and unweighted endpoint detected.')


def hermite():
    # Integrate an exact bivariate Gaussian polynomial by moments.
    from sympy import Poly
    x, y, t = symbols('x y t')
    def moment(i):
        return 0 if i % 2 else factorial(i)/(2**(i//2)*factorial(i//2))

    def mean(poly):
        return sum(c*moment(i)*moment(j) for (i, j), c in Poly(poly, x, y).terms())

    beta = R(4)
    a, b = 2+x/4, -3+y/4
    g = 7*a+3*b+3*a**2+a*b-5*b**2
    v = Matrix([7+6*2-3, 3+2+30])
    M = Matrix([[6, 1], [1, -10]])
    L = 4*beta*(mean(g*g)-mean(g)**2)
    assert L == v.dot(v)+(M.T*M).trace()/(8*beta)
    assert L < v.dot(v)+(M.T*M).trace()/(4*beta)
    # Sign of the gate's displacement integral via an alternating series bound.
    # 4*p01(t)*p11(1-t) = 1-exp(-2)+exp(-2(1-t))-exp(-2t).
    # Weight 2t-1, cancel the constant, substitute t->1-t on one term.
    # Bound exp(-2t) by its degree 6 series with pointwise error <= 2^7/7!.
    series = sum((-2*t)**j/factorial(j) for j in range(7))
    displacement = integrate((1-2*t)*series, (t, 0, 1))/2
    assert displacement > R(2**7, 2*factorial(7))
    print('Gaussian second degree and gate displacement. Doubled Hessian cost detected.')


if __name__ == '__main__':
    oscillator()
    flux()
    hermite()
