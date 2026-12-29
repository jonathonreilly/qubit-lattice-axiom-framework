"""FI261. Finite identities on a positive two-state transfer, not Wilson simulations."""
import itertools
import math
import numpy as np

def direct(n, b):
    # Raw, symmetric nearest-neighbor transfer exp(-b*[x!=y]).
    actions, rows = [], []
    for x in itertools.product((0, 1), repeat=n):
        actions.append(sum(i != j for i, j in zip(x, x[1:] + x[:1])))
        rows.append(2*x[0]+x[n//2])
    a = np.array(actions)
    w = np.exp(-b*a)
    z = sum(w)
    w /= z
    p = np.bincount(rows, w)
    cond = np.bincount(rows, w*a)/p
    full = w@((a-w@a)**2)
    retained = p@((cond-w@a)**2)
    missed = w@((a-cond[rows])**2)
    assert abs(full-retained-missed) < 2e-11
    assert missed > 0 and retained > 0
    # Shared wall paid once in this joint law.
    cross = sum(p*cond**2) - (w@a)**2
    assert abs(cross-retained) < 2e-11
    return p, z, retained

def thermal(n, b):
    T = np.array([[1., math.exp(-b)], [math.exp(-b), 1.]])
    v = np.linalg.matrix_power(T, n//2)
    return v.ravel()/np.linalg.norm(v)

for b in (0.37, 1.2, 2.6):
    Z, marg = {}, {}
    for n in (4, 8, 12):
        p, Z[n], I = direct(n, b)
        marg[n] = np.sqrt(p)
        assert np.max(abs(thermal(n, b)-marg[n])) < 2e-12
        h = 1e-5
        derivative = (thermal(n, b+h)-thermal(n, b-h))/(2*h)
        assert abs(4*derivative@derivative-I) < 2e-8
    direct_p = (marg[4]@marg[12])**2
    assert abs(direct_p-Z[8]**2/(Z[4]*Z[12])) < 2e-12
    logs = {n: math.log(z)+4.5*n*math.log(b) for n,z in Z.items()}
    assert abs(math.log(direct_p)-(2*logs[8]-logs[4]-logs[12])) < 2e-12
    logs[8] += 8*math.log(b)
    assert abs(math.log(direct_p)-(2*logs[8]-logs[4]-logs[12])) > .1

x = 2-math.sqrt(3)
for pi in (.5, 1e-12):
    v = np.sqrt([pi, 1-pi])
    P = np.outer(v,v)
    M = P + x*(np.eye(2)-P)
    z = [np.trace(np.linalg.matrix_power(M,k)) for k in (1,2,3)]
    assert abs(z[1]**2/(z[0]*z[2])-8/9) < 1e-13
assert 21*math.exp(-2*math.pi) > 1/31
print("FI261: conditional information, response, subtraction and hidden level controls passed")
