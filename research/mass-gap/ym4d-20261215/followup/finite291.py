"""FT291. Algebra controls only. No Wilson sampling."""
import numpy as np
from math import exp, factorial, log, tanh, ceil
from fractions import Fraction as Q
from itertools import combinations, product


def tree_test():
    # Four-cycle with a frustrated binary crossing.
    edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    trees = list(combinations(range(4), 3))
    energy = lambda g, j: (-1 if j == 2 else 1)*g[edges[j][0]]*g[edges[j][1]]
    totals = []
    for g in product([-1, 1], repeat=4):
        e = [energy(g, j) for j in range(4)]
        assert sum(Q(4, 3)*sum(e[i] for i in t) for t in trees)/4 == sum(e)
        totals.append(exp(sum(e)))
    assert 1 < sum(totals)/16 < np.cosh(4/3)**3
    assert 12*log(6)-10 > 11


def compression():
    # Small analogue with nonconstant endpoints, intentionally reduced degree.
    x = 1.
    points = np.array([0., .45, 1.9, 3.])
    a = np.cos(points[:, None]-points[None, :])
    h = .5*np.cos(points)
    poly = lambda y, b: exp(-b)*sum((y+b)**j/factorial(j) for j in range(7))
    assert np.linalg.eigvalsh(poly(a,x))[0] >= -1.e-14
    mat = lambda m, k: m[:, None]*k*m[None, :]
    T, U = mat(np.exp(h),np.exp(a)), mat(poly(h,.5),poly(a,x))
    p = np.max(1-U/T)
    vals, vec = np.linalg.eigh(T)
    A, B = T/vals[-1], U/np.linalg.eigvalsh(U)[-1]
    gap = 1-vals[-2]/vals[-1]
    assert 2*p < gap/2
    assert np.linalg.norm(A-B,ord=2) <= 2*p
    for k in [1, 3, 17, 1200]:
        left, right = (np.linalg.matrix_power(m,k) for m in (A,B))
        assert abs(np.trace(left-right)) <= 24*p*np.trace(A)/gap
        for y in vec.T[:-1]:
            assert abs((1-np.linalg.norm(right@y)**2)/(1-np.linalg.norm(left@y)**2)-1) <= 4*p/gap
    # Wrong divisor gives the wrong vacuum term at long times.
    assert np.trace(np.linalg.matrix_power(U/vals[-1],1000000)) < .01


def fold_and_flip():
    for b in (1, 3.5, 13):
        for l in (ceil(6*b)+4, ceil(6*b)+19):
            bound = 32*(l+1)*2.**(ceil(6*b)-l)
            actual = sum(((j+1)+4*(j-1))*2.**(ceil(6*b)-j)
                         for j in range(l,51*l,l))
            assert actual <= bound
    for h in [0, .01, 1]:
        w = np.array([exp(h), exp(-h)])
        w /= sum(w)
        assert abs(w @ [1,-1]-tanh(h)) < 1.e-14
    # The parity premise is necessary: at zero tilt two odd signs have covariance 1.
    assert np.var([1,-1]) > 2*tanh(0)


if __name__ == "__main__":
    tree_test()
    compression()
    fold_and_flip()
    print("FT291 tree, polynomial approximation, heat, fold and symmetry controls passed")
