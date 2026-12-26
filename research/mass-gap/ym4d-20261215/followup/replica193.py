"""Small independent-copies test for the cap in sources193. NumPy."""
from itertools import product
from math import comb
import numpy as np
from functools import reduce


def kron(args):
    return reduce(np.kron, args)


# A positive phase chain. Refresh a biased tag at every visit to a phase.
r = np.array([[.94, .06], [.06, .94]])
prob = np.array([.0005, .02])
p = max(prob)
J = np.zeros((4,2))
J[:2,0] = np.sqrt([1-prob[0],prob[0]])
J[2:,1] = np.sqrt([1-prob[1],prob[1]])
T = J@r@J.T
event = np.array([0., 1., 0., 1.])
c = np.linalg.norm(T@np.diag(event)@T,2)
lam = .76
for k in (1,2,3):
    ev, V = np.linalg.eigh(kron([T]*k))
    B = V[:,ev >= lam]
    assert abs(ev[-2]-.88)<1e-12
    N = np.array([sum(event[list(y)]) for y in product(range(4), repeat=k)])
    for q in range(1,k+1):
        cap = comb(k,q)*c**q/lam**2
        largest = np.linalg.eigvalsh(B.T@((N>=q)[:,None]*B))[-1]
        assert 0 < largest <= cap+1e-12
    # Reading the same tag k times cannot use the iid bound.
    if k == 3:
        assert prob.mean() > c**k/lam**2
print("Shared spectral threshold, product events and duplicated tag checked.")
