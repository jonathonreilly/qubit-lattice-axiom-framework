"""PB55. Finite diagnostics, including failures when costs are dropped."""
from fractions import Fraction as F
from itertools import product
from math import acosh, cosh, exp, expm1, log, log1p, pi, sqrt
import numpy as np


def pinned(x, m):
    # Enumerate every endpoint and interior configuration. These are
    # Markov controls, not gauge-theory simulations.
    l = 2*m-1
    kappa = 1-2*x/(1+x*x)
    rate = acosh(1/(1-kappa))
    rows = list(product(range(2), repeat=l))
    inside = np.array(rows)
    transition = np.array([[1+x, 1-x], [1-x, 1+x]])/2
    ans = []
    for b, d in product(range(2), repeat=2):
        full = np.column_stack((np.full(len(rows), b), inside, np.full(len(rows), d)))
        p = transition[full[:, :-1], full[:, 1:]].prod(axis=1)
        p /= p.sum()
        H = np.zeros((len(rows), len(rows)))
        for i in range(l):
            for r in range(len(rows)):
                s = r ^ (1 << (l-1-i))
                H[r, r] += p[s]/(p[s]+p[r])
                H[r, s] -= sqrt(p[r]*p[s])/(p[s]+p[r])
        observed = np.linalg.eigvalsh(H)[1]
        assert observed >= kappa-2e-13
        # Conditional expectations from the first free row to each other row.
        f = inside[:, 0] - p @ inside[:, 0]
        f /= sqrt(p @ (f*f))
        v = []
        for col in inside.T:
            v.append(sum((p[col == a] @ f[col == a])**2 / p[col == a].sum()
                         for a in range(2)))
        delta = -np.diff(v+[0.])
        assert min(delta) > 0
        L = np.eye(l)
        for i in range(1, l):
            norm = sqrt(delta[i-1]+delta[i])
            L[i-1, i], L[i, i] = -sqrt(delta[i])/norm, sqrt(delta[i-1])/norm
        J = L @ L.T
        y = np.sqrt(delta)
        assert np.linalg.norm(J@y-y[0]*np.eye(l)[:, 0]) < 5e-13
        assert np.linalg.eigvalsh(J)[0] >= kappa-1e-12
        assert sqrt(v[-1]) <= 1/cosh((l-1)*rate)+1e-12
        assert abs(sqrt(v[-1]) - x**(l-1)*(1-x**2)/(1-x**(2*l))) < 2e-12
        # One more power reaches the last site.
        assert abs((np.linalg.matrix_power(J, l)@y)[-1]) > 1e-12
        ans.append((observed, sqrt(v[-1])))
    print("binary x %.3f free %d gap %.8f max endpoint %.8f bound %.8f" %
          (x,l,min(g for g,c in ans),max(c for g,c in ans),1/cosh((l-1)*rate)))


def ring():
    # Rational test for the changed reciprocal budget. Compute centered
    # characteristic roots by bisecting the determinant quadratic.
    T = [[18497,5000,7000],[5000,72000,78000],[7000,78000,178000]]
    ids = range(3)
    def det(a):
        return sum(a[0][i]*(a[1][i-2]*a[2][i-1]-a[1][i-1]*a[2][i-2]) for i in ids)
    assert det(T)>0 and T[0][0]*T[1][1]>T[0][1]**2
    def bracket(b,d):
        joint = [[T[b][i]*T[i][j]*T[j][k]*T[k][d] for j in ids]
                 for i,k in product(ids,repeat=2)]
        col = list(map(sum,zip(*joint)))
        R = [[sum(F(row[i]*row[j], col[i]*sum(row)) for row in joint)
               for j in ids] for i in ids]
        tr = sum(R[i][i] for i in ids)-1
        a, z, p = tr/2, F(1), det(R)
        for _ in range(40):
            m = (a+z)/2
            if m*m-tr*m+p > 0:
                z = m
            else:
                a = m
        return a,z
    angles = {(a,b):bracket(a,b) for a,b in product(ids,repeat=2)}
    def worst(q,w,which):
        def trial(a,b,c):
            v = [T[b][d]*T[d][c] for d in ids]
            return sum(v[d]/(q+w-angles[a,d][which]) for d in ids)/sum(v)
        return max(trial(*i) for i in product(ids,repeat=3))-1/w
    old = worst(F(1,2), F(5,4), 0)
    new = worst(F(49999,100000), F(13,10), 1)
    assert old > F(8,10**6) and new < -F(26,10**6)
    print("ring reciprocal excess, old lower %.9f new upper %.9f" % (float(old),float(new)))


def scores():
    # Continuous endpoint marks connected by positive binary arcs.
    from scipy.integrate import quad
    j, b, x = 12, 1.27, .71
    U = np.array([[1+x,1-x],[1-x,1+x]])/2
    V = np.linalg.matrix_power(U,j-2)
    def kernel(s,t):
        a = np.exp(np.array([-1.,1.])*b*s)
        c = np.exp(np.array([-1.,1.])*b*t)
        joint = a[:,None]*V*c[None,:]
        z = joint.sum()
        m = np.array([-b,b])
        return z, m@joint@m/z - (m@joint.sum(axis=1))*(joint.sum(axis=0)@m)/z**2
    mixed = quad(lambda s:quad(lambda t:kernel(s,t)[1],-1,1)[0],-1,1)[0]
    rectangle = sum(s*t*log(kernel(s,t)[0]) for s,t in product((-1,1),repeat=2))
    assert abs(mixed-rectangle)<1e-12 and abs(rectangle)>1e-4
    T = np.array([[kernel(s,t)[0] for t in (-1,1)] for s in (-1,1)])
    actual = np.trace(T)/np.linalg.eigvalsh(T)[-1]-1
    assert 0 < actual <= expm1(abs(mixed)/2)
    print("integrated score %.9f trace %.9f upper %.9f" %
          (mixed,actual,expm1(abs(mixed)/2)))


def budgets():
    from scipy.integrate import quad
    a = 2/pi*quad(lambda t:t*t*np.sin(t)**2, 0, pi)[0]
    assert abs(a-(pi*pi/3-.5)) < 1e-12 and abs(a-pi*pi/3) > .49
    for m in (7, 9, 100):
        weights = [F(m-1-i,m-2) for i in range(1,m)]
        assert weights[0] == 1 and weights[-1] == 0
        assert max(F(3,4)*(a+1-b) for a,b in zip(weights,weights[1:])) <= F(9,10)
    for j in (32,1024):
        beta,m,h = log(j),300,.22
        n = 4*m*j
        N = 3*n**3
        s0 = expm1((pi*pi/3-.5)*beta*N/(2*cosh((2*m-2)*h)))
        rate = (-log(s0)-3.775)/(2*m)
        assert s0 < 1/44 and 0 < rate < h
        print("hypothetical j",j,"seed %.4g rate per stride %.8f" % (s0,rate))
    # A stale sample can report a tiny trace when fresh replicas cannot.
    eig, count = exp(-6.), 100
    assert eig < 1/44 < expm1(count*log1p(eig))
    print("one-bit pass %.8f independent excited trace %.8f" %
          (eig,expm1(count*log1p(eig))))


for coupling in (.23,.84):
    pinned(coupling,4)
ring()
scores()
budgets()
