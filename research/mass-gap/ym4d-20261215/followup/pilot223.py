"""GP223 finite controls, Python 3 with NumPy and assertions enabled."""
from math import factorial, log, sqrt
from itertools import product
import numpy as np
from numpy.polynomial.hermite import hermgauss

if not __debug__:
    raise SystemExit("Assertions are required")


def binary_cut():
    # Direct joint law of x,y,w,z on a five-step trace. The entrywise
    # asymmetric field at the two ends is retained by the calculation.
    signs = np.array([-1., 1.])
    beta, s = 2., 0.35
    half = np.array([.71, 1.13])
    K = np.exp(beta*(np.outer(signs, signs)-1))*np.outer(half, half)
    K /= np.linalg.eigvalsh(K)[-1]
    K2 = K@K
    law = np.einsum('ij,jk,kl,li->ijkl', K, K, K, K2)
    assert abs(law.sum()-np.trace(np.linalg.matrix_power(K, 5))) < 1e-12
    law /= law.sum()
    pairs = np.array(list(product(signs, repeat=2)))
    aa = pairs.sum(axis=1)
    for g in (-1., 0., .9):
        def bridge(t):
            likelihood = np.exp(sqrt(t)*g*aa-t*aa**2/2)
            p = law[1].sum(axis=-1)*likelihood.reshape(2, 2)
            return p/p.sum()
        assert abs(np.linalg.det(bridge(beta))) < 3e-16
        a = bridge(s)
        log_odds = log((a[0,0]*a[1,1])/(a[0,1]*a[1,0]))
        assert abs(log_odds - 4*(beta-s)) < 1e-12 and log_odds > 0

    def information(joint):
        a, b = joint.sum(axis=1), joint.sum(axis=0)
        return (joint*np.log(joint/np.outer(a, b))).sum()

    q_y = q_w = j = j_s = score = 0.
    v, weights = hermgauss(128)
    v, weights = v*sqrt(2), weights/sqrt(np.pi)
    for p4 in law:
        prob = p4.sum()
        p = p4/prob
        q_y += prob*information(p.sum(axis=1))
        q_w += prob*information(p.sum(axis=0))
        prior = p.reshape(4, 2).sum(axis=1)
        for i in range(2):
            event = p[:, :, i].sum()
            given = p[:, :, i].ravel()/event
            delta = given-prior
            for t in (s, beta):
                kernel = np.exp(sqrt(t)*np.outer(v, aa)-t*aa**2/2)
                f, r = kernel@given, kernel@prior
                h = kernel@delta
                kl = weights@(f*np.log(f/r))
                shift = (kernel@(aa*given))/f-(kernel@(aa*prior))/r
                if t == s:
                    score += prob*event*(weights@(f*shift**2))
                    j_s += prob*event*kl
                else:
                    j += prob*event*kl
                # Raw moment tensor and independent latent pair agree with
                # direct integration. Cloning a sample is a different cost.
                d = delta@np.exp(t*np.outer(aa, aa))@delta
                series = sum((delta@aa**l)**2 * t**l / factorial(l)
                             for l in range(100))
                assert abs(series-d) < 2e-10*(1+d)
                assert abs(weights@(h*h)-d) < 2e-10*(1+d)
                if t == s:
                    assert abs(given@np.exp(t*aa**2)
                               - given@np.exp(t*np.outer(aa, aa))@given) > 1e-6
                    hell = weights@((np.sqrt(f)-np.sqrt(r))**2)
                    assert hell <= (1+8*t*np.exp(2*t))*t*(weights@(f*shift**2))/2+1e-12
    assert q_y > 0 and q_y < j < q_w
    assert j-j_s >= (beta-s)/(2*(1+4*(beta-s)))*score > 0


def rotated_shell():
    # Mix the modes before the sequential Gaussian observations.
    g = np.random.default_rng(716)
    O = np.linalg.qr(g.standard_normal((12, 12)))[0]
    beta, s = 5., .3
    for u in (4, 19, 170, 1700):
        r = np.exp(-np.linspace(1, 2, len(O))/u)
        va = r*((1+r)**2+1)/beta
        vz = r*(1-r**(2*u+2))/(beta*(1-r**2))
        c = r**u*(r+1+r*r)/beta
        q = O@np.diag(va)@O.T
        t = O@np.diag(va-c*c/vz)@O.T
        total = 0.
        for i in range(0, len(O), 4):
            def prefix(a):
                return (a[i:i+4, i:i+4] -
                        a[i:i+4, :i]@np.linalg.solve(
                            a[:i, :i]+np.eye(i)/beta,
                            a[:i, i:i+4]))
            S, T = prefix(q), prefix(t)
            I = np.eye(4)
            j = .5*log(np.linalg.det(I+beta*S)/np.linalg.det(I+beta*T))
            total += j
            pilot = np.trace(np.linalg.solve(I+s*S, S)-np.linalg.solve(I+s*T, T))
            assert 2*j/(beta*(1+6*s/beta)**2) <= pilot <= 14*j/beta
        direct = -.5*np.log1p(-beta*c*c/((1+beta*va)*vz)).sum()
        assert abs(direct-total) < 2e-13
        assert u*total > .02


def product_color():
    # In an independent fiber the sum of squared linear projections fits.
    # Charging every leave-one-out loss in full can fail by the degree.
    bits = np.array(list(product((-1., 1.), repeat=6)))
    mark = bits.prod(axis=1)
    assert np.linalg.norm(bits.T@mark) == 0
    assert np.var(mark) == 1
    total = 0.
    for i in range(6):
        other = np.delete(bits, i, axis=1)
        e = np.array([mark[(other == row).all(axis=1)].mean() for row in other])
        total += np.mean((mark-e)**2)
    assert total == 6
    h = mark+bits[:, 0]-2*bits[:, 1]
    assert abs(np.linalg.norm(bits.T@h/len(bits))**2-5) < 1e-12
    assert np.var(h) == 6


binary_cut()
rotated_shell()
product_color()
print("GP223 controls passed")
