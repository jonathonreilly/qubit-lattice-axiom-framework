"""OP149i checks on deterministic lists and a three-state positive transfer."""

from itertools import product
from math import log
import os
import resource

import numpy as np


def residual(window):
    # Incrementally remove a fresh direction, going backwards.
    q = []
    v = window[-1].copy()
    u = np.zeros_like(v)
    for x in window[-2::-1]:
        z = x.copy()
        for e in q:
            z -= (e@z)*e
        if np.linalg.norm(z) > 1e-10:
            z /= np.linalg.norm(z)
            q.append(z)
            v -= (v@z)*z
        u += v
    return u/(len(window)-1)


def packing():
    gen = np.random.default_rng(149)
    walsh = np.ones((1, 1))
    count = 0
    for k in (3, 7, 15):
        while len(walsh) <= k:
            walsh = np.block([[walsh, walsh], [walsh, -walsh]])/np.sqrt(2)
        rows = walsh[np.arange(3*k+1) % (k+1)]
        for data in (rows, rows*0+rows[0], gen.choice([-1., 1.], rows.shape)/np.sqrt(k+1)):
            for seq in (data, data[::-1]):
                U = np.array([residual(seq[i:i+k+1]) for i in range(2*k+1)])
                assert np.linalg.norm(U, 2)**2 <= 3+1e-10
                if data is rows:
                    assert np.max(abs(U-seq[k:])) < 1e-12
                    assert abs(sum((U@U[k])**2)-1) < 1e-12
                if np.max(abs(seq-seq[0])) == 0:
                    assert np.linalg.norm(U) < 1e-12
                    assert np.linalg.norm(seq[k:], 2)**2 > 3
                count += 1
    return count


def entropy():
    # Every sign vector, with a nonuniform conditional distribution.
    count = 0
    for n in (4, 8, 10):
        W = np.array(list(product((-1., 1.), repeat=n)))
        for k in (1, 2, 3):
            past = W[[0, 3, 9][:k]]
            P = np.linalg.pinv(past)@past
            costs = ((W@P)**2).sum(axis=1)/n
            err = np.array([np.linalg.norm(residual(np.vstack((past, v)))-v)**2/n
                            for v in W])
            assert max(err-costs) < 1e-12
            assert np.exp(costs*n/4).mean() <= 2**(k/2)
            for tilt in (0., .17, .83):
                probs = np.exp(tilt*n*costs)
                probs /= probs.sum()
                kl = probs@np.log(len(W)*probs)
                assert probs@err <= (4*kl+2*k*log(2))/n
                count += 1
    return count


def transfer(k):
    T = np.array([[.987, .016, .005], [.016, .974, .011], [.005, .011, .994]])
    lam, basis = np.linalg.eigh(T)
    assert min(lam) > 0
    def power(t):
        return np.linalg.matrix_power(T, t)

    signs = np.array([[1., -1, 1, 1, 1], [-1., 1, 1, 1, 1], [1., 1, -1, 1, 1]])/np.sqrt(5)
    a, d = 1, 3
    w = k*d+2*a
    s = 8*w+8
    # Enumerate sign windows. A window goes from the inside out,
    # with the observation nearest the short gap listed first.
    paths = np.array(list(product(range(3), repeat=k+1)))
    V = np.array([residual(signs[p[::-1]]) for p in paths])
    wrong = np.array([residual(signs[p]) for p in paths])
    overlap = V@V.T
    weights = power(d)[paths[:, :-1], paths[:, 1:]].prod(axis=1)
    def edges(t):
        return power(t+2*a)[np.ix_(paths[:, 0], paths[:, 0])]
    def middle(t):
        return weights[:, None]*weights*power(t-2*w+2*a)[np.ix_(paths[:, -1], paths[:, -1])]

    # Independently form each marked matrix then sum spectral squares.
    marks = np.zeros((5, 3, 3))
    for p, v, weight in zip(paths, V, weights):
        marks[:, p[0], p[-1]] += v*weight
    H = basis.T@T@marks@T@basis
    counts = 0
    for B in (2, 5, 8):
        r = s//B
        v = (2*r-1)*B
        u = (2*s-v+1)//2
        c = s-u
        assert c >= 3*w and u <= s/2
        prob = edges(u)*middle(c)/np.trace(power(s))
        qprob = edges(c)*middle(c)/np.trace(power(2*c))
        assert abs(prob.sum()-1)+abs(qprob.sum()-1) < 1e-12
        C = (prob*overlap).sum()
        check = (lam**u @ (H**2).sum(axis=0) @ lam**(s-u-2*w))/(lam**s).sum()
        assert abs(C-check) < 1e-12
        assert abs(C-(prob*(V@wrong.T)).sum()) > 1e-5
        Z = lambda t: np.trace(power(t))
        D = Z(2*u)*Z(2*c)/Z(s)**2
        A = Z(B)*Z(v)/Z(r*B)**2
        # Endpoints of the common arc are unmarked rows. Removing them
        # loses likelihood information, even if the sign windows survive.
        long = power(c)
        P = power(u)*long/Z(s)
        Q = long**2/Z(2*c)
        assert abs((P**2/Q).sum()-D) < 1e-12 and D <= A+1e-12
        assert (prob**2/qprob).sum() < D-1e-6
        J = (qprob*overlap**2).sum()
        sweep = [(edges(c+j*d)*middle(c-j*d)*overlap**2).sum()/Z(2*c)
                 for j in range(-k, k+1)]
        assert min(np.diff(sweep, 2)) >= -1e-12
        assert J <= np.mean(sweep)+1e-12 <= 3/(2*k+1)+1e-12
        assert C*C <= J*D+1e-12 and k*C*C/2 <= A+1e-12
        counts += 1
    return counts


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) > 0
    assert os.environ["OPENBLAS_NUM_THREADS"] == os.environ["OMP_NUM_THREADS"] == "1"
    print("Packing and reversal checks", packing())
    print("Sign entropy checks", entropy())
    print("Arc and spectral comparisons", sum(transfer(k) for k in (2, 3, 4)))
    print("Peak process ru_maxrss", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
