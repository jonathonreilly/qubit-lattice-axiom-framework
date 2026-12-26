"""Small exterior-algebra and differentiation tests for HC195. Python 3, NumPy."""
import numpy as np
from itertools import combinations

def lift(d):
    n = len(d)
    rows = []
    for i, j in combinations(range(n), 2):
        a = np.zeros((n, n))
        a[i,j], a[j,i] = 1., -1.
        rows.append(a.flatten()/np.sqrt(2.))
    r = np.array(rows)
    z = r @ (np.kron(d, np.eye(n))+np.kron(np.eye(n), d)) @ r.T
    h = np.zeros((1+n+len(z),)*2)
    h[1:n+1,1:n+1] = d
    h[n+1:,n+1:] = z
    return h

def matrix(b, s):
    lam, r = np.linalg.eigh(b)
    a = (r*np.exp(-s*lam/2)) @ r.T
    return a/np.linalg.norm(a)

rng = np.random.default_rng(195)
dirs = []
for _ in range(7):
    f = rng.normal(size=(6,6))*.11
    dirs.append(lift(f+f.T))
bound = np.linalg.eigvalsh(sum(f@f for f in dirs))[-1]
num = 0
for spec in [[-1,-1,0,.3,1,2], [-2,1,2,2,3,4], [1]*6,[0]*6,[-.1]*6]:
    u = np.linalg.qr(rng.normal(size=(6,6)))[0]
    b = lift((u*spec)@u.T)
    low = sum(min(0,x) for x in sorted(spec)[:2])
    assert abs(np.linalg.eigvalsh(b)[0]-low) < 1e-12
    for s in [.2, 1., 3., 12.]:
        m = matrix(b,s)
        assert abs(np.linalg.norm(m)-1)<1e-12
        assert low-1e-12 <= np.trace(m.T@b@m) <= low+np.log(len(b))/s+1e-12
        step = 2.e-6
        der = [(matrix(b+step*f,s)-matrix(b-step*f,s))/(2*step) for f in dirs]
        assert max(abs(np.sum(v*m)) for v in der)<2e-8
        assert sum(np.sum(v*v) for v in der) <= s*s*bound/4+2e-7
        num += 1
d = np.diag([-2,1,2,2,3,4])
assert np.linalg.eigvalsh(lift(d)[7:,7:])[0]>-1.5
assert np.linalg.eigvalsh(lift(d))[0] == -2
assert np.linalg.eigvalsh(lift(np.eye(6)))[0]==0
print("HC195",num,"normalized column cases, crossings and wrong-degree controls passed")
