"""TC47 finite controls. No simulation of a Wilson law."""
from fractions import Fraction as Q
from math import comb, exp, log, log1p, pi, sqrt
import numpy as np


def close(x, y):
    np.testing.assert_allclose(x, y, atol=3e-11, rtol=3e-11)


def contact():
    # Nonintegral period/stride ratios. Sum the stencil before grouping lags.
    c = [(-1)**i * comb(8, i) for i in range(9)]
    c0 = sum(x*x for x in c)
    count = bad = 0
    for h, d, s in [(8, 1, 148), (12, 3, 218), (64, 1, 1130)]:
        for x in [Q(i, 20) for i in range(21)] + [Q(99999, 100000)]:
            lag = [1+x**(s-2*d)] + [x**(h*i-d)+x**(s-h*i-d) for i in range(1, 9)]
            cost = sum(a*b*lag[abs(i-j)] for i, a in enumerate(c)
                       for j, b in enumerate(c))
            z = x**h
            assert cost >= Q(c0, 4)*(1-z)*(1-x**s)
            assert cost <= c0*lag[0]  # odd off-contact sign is favorable
            bad += cost < Q(c0, 4)*(1-z)  # omit the return factor
            if x:
                def poly(t):
                    return c0+2*sum((-1)**i*comb(16, 8+i)*t**i
                                    for i in range(1, 9))
                assert cost*x**d == (poly(z)+x**s*poly(1/z)
                                     - c0*(1-x**d)*(1-x**(s-d)))
            count += 1
    assert bad > 0
    print("rational contact pairs", count, "fail without wrap factor", bad)


def path_test():
    # Transfer in orthonormal counting coordinates. Direct path sum independently
    # tests a non-even insertion with its terminal factor and shared endpoints.
    from itertools import product
    a = np.sqrt([.4, .35, .25])
    R = .68*np.eye(3)+.32*np.outer(a, a)
    F = np.array([[0., 1., .8], [-1., .2, -.3], [0., .8, -.6]])
    s, u = 8, 4
    moments = np.zeros(3)
    for word in product(range(3), repeat=s):
        wt = 1.
        for i in range(s):
            wt *= R[word[i-1], word[i]]
        value = F[word[0], word[1]]
        moments += wt*np.array([1., value, value*F[word[u], word[u+1]]])
    K = R*F
    D = np.linalg.matrix_power(R, u-1)
    close(moments, [np.trace(np.linalg.matrix_power(R, s)),
                    np.trace(K @ np.linalg.matrix_power(R, s-1)),
                    np.trace(D @ K @ D @ K)])
    wrong = np.trace(D @ K.T @ D @ K)
    assert abs(wrong-moments[2]) > .001
    print("oriented path pair %.7f  wrong adjoint %.7f" % (moments[2], wrong))


def sectors():
    # Exact diagonal compressions. Both the Schwarz defect and the commutator
    # are necessary in the finite trace identity.
    D = np.diag([1., exp(-.5)])
    for J in [np.eye(3)[:, :2],
              np.array([[1., 0.], [0., .6], [0., .8]])]:
        f = np.array([[.5, .5, 0.], [.5, .5, 0.], [0., 0., -.2]])
        A, B = J.T @ f @ J, J.T @ f @ f @ J
        price = np.trace(D @ D @ (B-A @ A))
        shift = np.linalg.norm(D @ A-A @ D)**2/2
        gap = np.trace(D @ D @ B-D @ A @ D @ A)
        close(gap, price+shift)
        assert gap > price+.003
    assert price > .01
    print("compression defect %.7f  commutator price %.7f" % (price, shift))

    for S in (32, 256, 2048):
        eps, s = S**-2, S*8
        pi0 = np.array([1-eps, eps])
        v = np.sqrt(pi0)
        z = np.array([-v[1], v[0]])
        R = np.outer(v, v)+exp(-1/s)*np.outer(z, z)
        K = np.linalg.matrix_power(R, s)
        q = K[1, 1]/np.trace(K)
        A = np.linalg.matrix_power(R, s//2)
        change = 2*A[0, 1]**2/np.trace(K)
        l1 = np.dot(v, abs(z))
        close(q, (eps+(1-eps)*exp(-1))/(1+exp(-1)))
        close(l1, 2*sqrt(eps*(1-eps)))
        assert q > .25 and change < eps
        # Opposite marginals at distinct even periods. Work relative to
        # counting measure, using the spectral formula for long powers.
        T = log(S)
        j = 2*round(4*T)
        short = np.diag(np.linalg.matrix_power(R, j))
        long = pi0+exp(-S)*z*z
        A = np.outer(short, long)
        score = 2*np.sqrt(A*A.T)/(A+A.T)
        read = (A*score).sum()/A.sum()
        close(read, np.sqrt(short*long).sum()**2/(short.sum()*long.sum()))
        assert .5 < read < .5+4*T/S
        close(np.diag(score), np.ones(2))  # reusing x forces read one
        print("cross-period read %.8f  reused 1" % read)
        # C_* E=6. Adding this rare slow mode can still pass H_j <= 2.
        Hmass = exp(S**3*log1p(exp(-6*T)))
        H = Hmass*(1+exp(-T/S))
        assert H < 2
        print("S=%d  stationary %.8f  circle %.8f  change %.8f  L1 %.8f  H %.8f"
              % (S, eps, q, change, l1, H))
    M = int(S/(12*T))
    assert 2*pi*sqrt(3)*M*T/S < 1
    print("massless log heat lower %.3f" %
          (-((2*M+1)**3-1)*log(1-exp(-1))))


def rows():
    # Noncommuting row projectors, almost-balanced leading pair and rare tail.
    w, a, b, k = 1/64, 1/80, 4, 128
    prob = np.array([(1-w)/2, (1-w)/2, w])
    f = np.array([[1., 0., 0.], [a, sqrt(1-a*a), 0.], [0., 0., 1.]])
    B = np.array([np.outer(x, x) for x in f])
    C = sum(p*x for p, x in zip(prob, B))
    assert np.linalg.norm(B[0] @ B[1]-B[1] @ B[0]) > .01
    W = w/np.linalg.eigvalsh(C)[-1]
    threshold = min(1., b*W)
    assert a**b <= threshold/65536

    def score(A):
        return 1-.5*np.trace(np.eye(3)-np.linalg.matrix_power(np.eye(3)-2*A, b))

    g = score(C)
    grad = np.eye(3)-b*np.linalg.matrix_power(np.eye(3)-2*C, b-1)
    direct = sum(p*np.trace(grad @ (x-C))**2 for p, x in zip(prob, B))/k
    err = np.zeros_like(C)
    sums = np.zeros(5)
    for h in range(k+1):
        for i in range(k-h+1):
            j = k-h-i
            p = comb(k, h)*comb(k-h, i)*w**h*prob[0]**(i+j)
            A = (i*B[0]+j*B[1]+h*B[2])/k
            U = A-C
            V = np.trace(grad @ U)
            N = score(A)-g-V
            assert N >= -1e-12
            err += p*(U @ U)
            sums += p*np.array([1., V, V*V, N, score(A) >= -threshold/32768])
    close(sums[:3], [1., 0., direct])
    close(err, (C-C @ C)/k)
    assert g < 0 and sums[4] >= (1-w)**k-1e-13
    print("row G %.8f  linear variance %.8f  mean remainder %.8f  false positive %.8f"
          % (g, direct, sums[3], sums[4]))


if __name__ == "__main__":
    contact()
    path_test()
    sectors()
    rows()
