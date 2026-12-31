"""Finite PB322 challenges. Python 3 + NumPy. Counting measure in the matrices."""
import math
import numpy as np

rng = np.random.default_rng(322)
power = np.linalg.matrix_power
star = (1 + math.sqrt(.58))/2
H = -star*math.log(star)-(1-star)*math.log(1-star)
L = -math.log(.79)/2
below = 0
for n in (2, 4, 11):
    for j in range(20):
        a = rng.lognormal(size=(n,n))
        R = a @ a.T + 10**(j/4)*np.eye(n)
        r, U = np.linalg.eigh(R)
        R = R/r[-1]
        r = r/r[-1]
        om = abs(U[:, -1])
        t = 16
        Z = sum(r**t)
        p = r**t/Z
        W = power(R,t//2)/math.sqrt(Z)
        mu = (W**2).sum(axis=1)
        g = np.sqrt(mu)
        P = p@p
        for l in (1, 2, 4):
            lam = 4*l/t
            S = power(R,l)
            v = g.copy()
            for _ in range(80):
                v *= np.sqrt(mu/(v*(S@v)))
            assert np.max(abs(v*(S@v)-mu)) < 1e-12
            for f in (g, om, S@v):
                k = S/f
                A = k@mu
                b = A*(S@f)/mu
                assert b@mu <= 1+1e-11
                D = np.diag(k@(W**2)@k.T)/A**2
                assert min(D) > 1-1e-11
                rhs = ((U**2)@(np.sqrt(p)*r**(2*l)))/mu
                assert min(np.sqrt(D)*b-rhs) > -1e-9
                assert mu@np.log(D)+1e-10 >= -(1-lam)*p@np.log(p)+lam*math.log(Z)
                if P <= .79:
                    below += 1
                    cap = 2+(1-lam)*3.5+lam*L
                    assert mu@np.minimum(np.log(D),cap) > (1-lam)*H+lam*L-1e-10
                if f is g:
                    assert mu@np.minimum(np.log(D),4) < sum(r**(2*l))-1/Z+4*(1-1/Z)+1e-10
            Q = S*v[:,None]*v/mu[:,None]
            C = W**2/mu[:,None]
            assert np.max(abs(np.diag(Q@C@Q)/mu-D)) < 1e-9
assert below > 0 and (3.5*(1-math.sqrt(.79)) > H)
n = 10**16
a = n**(-.6)
heat = 1+(n-1)*a*a
assert heat < 1.001 and (n-1)*a*(2*a+(n-2)*a*a)/heat > 1000
z = 1/n
assert n*(math.log1p(z*z)-2*math.log1p(z)) < -1.99
assert n*math.log1p(2*math.sqrt(z)*z**.75/(1+z)) < .001
assert math.tanh(math.pi/2)**6 < .61
print("PB322 finite tests passed;", below, "low-purity comparisons")
