"""HT203 finite algebra and walk checks. Requires numpy."""
import numpy as np
rng = np.random.default_rng(1203)
for V in [1, 3, 5]:
    n = 12 * V
    C = rng.normal(size=(18*V, n))
    G = rng.normal(size=(n, 3*V))
    W = rng.normal(size=(n, n))
    L = W.T @ W
    H = rng.normal(size=(n,n))
    Q = rng.normal(size=(n,n))
    h = rng.uniform(0, 2, size=18*V)
    for r in (.01, 1, 110):
        lam = max(1/r, r**(-.5))
        A = np.linalg.inv(L+lam*np.eye(n))
        Y = np.sqrt(r*(2*h-h*h))
        z = A @ C.T @ Y
        D = L-C.T@C-G@G.T
        rhs = r*(h@h)+np.linalg.norm(Y-C@z)**2+lam*(z@z)+np.linalg.norm(G.T@z)**2+z@D@z
        assert np.isclose(2*r*h.sum()-Y@C@z, rhs, rtol=1.e-10)
        tr = np.trace
        lhs = tr(A@H+Q)-9*V
        target = -lam*tr(A)+3*V-tr(G.T@A@G)+tr(A@(H+G@G.T-L))+tr(Q)
        assert abs(lhs-target) < 1.e-9
        assert abs(lhs-target-tr(G.T@A@G)) > .1
for lam in np.geomspace(.00001,1,50):
    assert 8/(8+lam)*(.75+np.cosh(.5*np.sqrt(lam))/4) < 1
assert 8/9*(.75+np.cosh(3)/4)>1
p = np.array([32, 48, 64])
signs = np.array([-1, 2, -1])
assert (p@signs) == 0 and (p@abs(signs)) > 100
print("HT203 signed trace, square, stopped walk parameter and constant tests passed")
