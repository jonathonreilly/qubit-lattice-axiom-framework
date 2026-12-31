"""GN322 finite algebra challenges; no Wilson field samples."""
import math
import numpy as np

r = math.sqrt(.79)
x = (1+math.sqrt(.58))/2
c = 2.35
H = -x*math.log(x)-(1-x)*math.log(1-x)
assert -r*math.log(r)+c*(1-r) > .366 > H
assert c > -math.log(1-x)
assert abs(3*c+4-11.05) < 1e-12
# The single-atom deletion used with a larger cap would fail here.
assert c*(1-r) < H

rng = np.random.default_rng(322)
power = np.linalg.matrix_power
different = False
for n in (3, 5, 9):
    for j in range(12):
        a = rng.lognormal(size=(n, n))
        R = a@a.T + 10**(j/3)*np.eye(n)
        ratios, U = np.linalg.eigh(R)
        R = R/ratios[-1]
        ratios = ratios/ratios[-1]
        K = (1-.03)*np.eye(n)+.03/n
        t = (4, 8, 16)[j%3]
        d = np.diag(power(R,t))
        Z = sum(d)
        p = ratios**t/Z
        mu = d/Z
        nu = K@mu
        g = np.sqrt(mu)
        W = power(R,t//2)/math.sqrt(Z)
        V = U*np.sqrt(p)/g[:,None]
        assert np.allclose((V**2).sum(axis=1),1)
        D = np.diag(K@(W**2)@K.T)/nu**2
        m = power(R,t-1)
        cond = R*m/d[:,None]  # row indexed by the conditioning coordinate
        A = np.log(m/np.sqrt(d[:,None]*d))
        assert np.allclose((cond*np.exp(-A)).sum(axis=1), R@g/g)
        assert np.max(A-.5*np.log(np.diag(power(R,t-2))/d)) < 1e-9
        Diffs = (cond-cond@K)*A
        assert np.sum(mu@Diffs) >= -1e-9
        predicted = np.empty_like(A)
        wrong = np.empty_like(A)
        for i in range(n):
            predicted[i] = np.exp(A-A[i]) @ cond[i]
            wrong[i] = np.exp(A-A[i]) @ mu
        assert np.allclose(predicted,V@V.T)
        different |= np.max(abs(wrong-predicted)) > .1
        weighted = (mu[:,None]*K*(1-predicted)).sum()
        assert np.sum(mu@Diffs)+1e-9 >= weighted
        w = []
        for y in range(n):
            posterior = V.T@((mu*K[y]/nu[y])[:,None]*V)
            top = np.linalg.eigvalsh(posterior)[-1]
            w.append(top)
            spectral = np.diag(posterior)@np.minimum(-np.log(p),c)
            assert math.log(D[y])+1e-9 >= spectral-(2+c)*(1-top)
        assert nu@(1-np.array(w)) <= 2*weighted+1e-9
assert different
# Pointwise radial estimate in (2), including parallel/antiparallel fields.
for beta in (2, 13, 200):
    for q in (32*beta, 700*beta):
        radius = q/2
        d = 6*beta
        for z in np.linspace(-1, 1, 101):
            s = math.sqrt(radius**2+d*d+2*radius*d*z)
            geom = s-radius-d*z
            assert geom >= -1e-9
            assert geom <= 4*d*d*(1-z)/radius + 1e-9
            assert abs(s-radius)*1.5/(radius-d) <= 32*beta/q
print("GN322 conditional, spectral, radial and cap controls passed")
