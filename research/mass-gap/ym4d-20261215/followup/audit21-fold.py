"""AU21F finite nested-history and actual normalized soft-law diagnostic."""
from itertools import product
import numpy as np

m, b = 2, 4
a, t, eps = .12, .24, .001
wt = lambda x: 4 * int(x).bit_count()
A = np.array([[1., eps], [eps, 1.]])
L = [A.T @ np.diag([a**wt(x), float(x==0)]) @ A for x in range(b)]
C = np.block([[L[x^y] for y in range(b)] for x in range(b)])
R = np.max(C)/np.min(C)
L0 = max(1., R*a**(-8))
h = 1/(2*(b-1)*R**2*(L0**2-1))
W = np.diag([1.,1.]+[np.sqrt(h)]*(2*b-2))
S = [W@np.block([[L[x^y^w] for y in range(b)] for x in range(b)])@W for w in range(b)]
for P in (3,4):
    tr = {}
    for hist in product(range(b),repeat=P):
        K = np.eye(2*b)
        for w in hist: K = K@S[w]
        tr[hist] = np.trace(K)
    for hist in tr:
        subs = [[v for v in range(b) if v&w == v] for w in hist]
        for sub in product(*subs):
            d = sum(wt(w)-wt(v) for w,v in zip(hist,sub))
            assert tr[hist] <= tr[sub]*t**d*(1+1e-10)
    for eta in (1e-4,.1,.7,1.):
        weight = {hist: val*eta**sum(map(wt,hist)) for hist,val in tr.items()}
        Z = sum(weight.values())
        expected = np.trace(np.linalg.matrix_power(sum(eta**wt(w)*S[w] for w in range(b)),P))
        assert abs(Z/expected-1)<1e-10
        for marks in product(range(b),repeat=P):
            d = sum(map(wt,marks))
            prob = sum(v for hist,v in weight.items() if all(x&y==x for x,y in zip(marks,hist)))/Z
            assert prob <= (eta*t)**d*(1+1e-10)
print("AU21F all nested traces, arbitrary softened-history denominator, and multi-layer marked probabilities: pass")
