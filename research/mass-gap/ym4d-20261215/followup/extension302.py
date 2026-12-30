"""BP302 finite exact checks. They do not test Wilson scaling or the odd-map theorem."""
from fractions import Fraction as Q
from itertools import product


def double_failure():
    # Stationary reversible chain, flux matrix in twentieths. Asymmetric mark.
    flux = [[3, 2, 1], [2, 5, 1], [1, 1, 4]]
    pi = [Q(sum(row), 20) for row in flux]
    P = [[Q(v, 20)/pi[i] for v in row] for i, row in enumerate(flux)]
    h = [Q(1), Q(2), Q(3)]
    I = range(3)
    def failed(i, j):
        return i < j or i == j == 2
    answers = []
    for reverse in (False, True):
        def f(i, j):
            return failed(j, i) if reverse else failed(i, j)
        left = sum(pi[i]*sum(P[i][j]*f(i, j)*h[j] for j in I)**2 for i in I)
        right = sum(pi[a]*P[a][i]*P[i][j]*h[a]*h[j]*f(i, a)*f(i, j)
                    for a, i, j in product(I, repeat=3))
        wrong = sum(pi[a]*P[a][i]*P[i][j]*h[a]*h[j]*f(a, i)*f(i, j)
                    for a, i, j in product(I, repeat=3))
        assert left == right and wrong != right
        answers.append(left)
    assert answers[0] != answers[1]


def inequalities():
    for i in range(101):
        x = Q(i, 100)
        for j in range(101):
            y = Q(j, 100)
            # 1-exp(-4x) >= 4x-8x^2.
            upper = 2*x-(2*x-4*x*x)*(1-y)
            assert 0 <= upper <= 4*x*x+2*x*y
            assert 8*x*y <= (4*x+y/2)**2
        for w in range(1, 10):
            # x stands for exp(-d) here. Two-state permanent pin saturates.
            q = (1-x)/2
            assert 1-2*q == x <= (1-q)**2
            assert x**(2*w) <= (1-q)**(4*w)
    print("BP302 exact reflected failures, adjoint, absorption and jump tests passed")


if __name__ == "__main__":
    double_failure()
    inequalities()
