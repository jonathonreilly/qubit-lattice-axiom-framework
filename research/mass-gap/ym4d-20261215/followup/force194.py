"""Finite, deliberately nonproof checks for HW194. Requires Python 3 and NumPy."""
import numpy as np
rng = np.random.default_rng(194)
n = 29
R = rng.normal(size=(n,n))
H = R.T@R/n
e, Y = np.linalg.eigh(H)
Q = Y[:, :13]
base = rng.uniform(.1, 1.8, size=(5,n))
B = np.diag((base**2).sum(axis=0))
d, Z = np.linalg.eigh(Q.T@B@Q)
v = Q @ Z[:, -1]
assert np.isclose(v @ B @ H @ v, d[-1]*(v @ H @ v))
assert v @ B @ H @ v <= d[-1]*e[12]
# The maximizing condition matters for the equality.
b = Q @ rng.normal(size=13)
b /= np.linalg.norm(b)
assert not np.isclose(b @ B @ H @ b, (b @ B @ b)*(b @ H @ b))
# Direct finite expansion of the commutator for a blocked potential.
A = H.copy()
np.fill_diagonal(A, 0)
for w in base:
    form = np.dot(w*v, A@(w*v)) - np.dot(w*w*v, A@v)
    assert np.isclose(form, -.5*v @ (A*(w[:,None]-w)**2) @ v)

# Laplacian + small mass on a cycle. Direct Gaussian integration uses
# independent diagonal coordinates after restricting to the chosen links.
for n in (8, 32, 96):
    I = np.eye(n)
    B = (2+n**(-4))*I-np.roll(I, 1, axis=0)-np.roll(I, -1, axis=0)
    J = np.arange(0,n,3)
    c = .06
    d = np.linalg.eigvalsh(B[np.ix_(J,J)])
    assert min(d)>0 and max(d)<5
    log_moment = -.5*np.log1p(-2*c*d).sum()
    assert log_moment <= -.5*len(J)*np.log(1-10*c)
    # Reusing a single link n times violates the integrability condition.
    assert 2*c*n*B[0,0] > 1
    assert np.isclose(min(np.linalg.eigvalsh(B)), n**(-4), atol=1e-13)
print("HW194 band maximum, commutator, gapless force and repeated label passed")
