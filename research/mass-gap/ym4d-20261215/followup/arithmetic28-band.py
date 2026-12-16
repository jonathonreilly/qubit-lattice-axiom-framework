"""AR28B signed Gram and band constants, finite controls only."""
import numpy as np
from itertools import product, combinations

rng = np.random.default_rng(28281)
q = rng.normal(size=(1000, 3, 4))
q /= np.linalg.norm(q, axis=2, keepdims=True)
a, v = q[:, :, 0], q[:, :, 1:]
dots = np.column_stack([(v[:, i]*v[:, j]).sum(axis=1) for i, j in combinations(range(3), 2)])
f = np.column_stack((a, 2*dots/np.sqrt(3), np.linalg.det(v)))
s = np.sum(f*f, axis=1)
assert 1-1e-12 <= s.min() and s.max() <= 4+1e-12
chars = []
for t in product([-1, 1], repeat=3):
    chars.append([*t, *(t[i]*t[j] for i,j in combinations(range(3), 2)), np.prod(t)])
chars = np.array(chars)
assert np.array_equal(chars.T @ chars, 8*np.eye(7))
assert np.linalg.matrix_rank(np.column_stack((chars, np.ones(8)))) == 8
# Endpoints S=1,4 with weights 4/5 and 1/5 saturate the factor 9/8.
h = np.array([2.,1.])/np.sqrt(5)
S = np.diag([1., 4.])
w = h + S @ h/np.linalg.norm(S @ h)
w /= np.linalg.norm(w)
L = np.outer(w, w)
value = (h @ S @ L @ h)/(h @ S @ h)
assert abs(value-9/8)<1e-14 and value > 1  # replacing by 1 fails
# Signed, complex test on a discrete raw Gram kernel. No Perron input.
x = a[:15]
beta = 2.1
m = rng.uniform(0.3, 1.2, len(x))
T = m[:, None]*np.exp(beta*(x@x.T-3))*m[None, :]
T /= np.linalg.eigvalsh(T)[-1]
l = np.eye(len(x))-T
F = x[:, 0]*x[:, 1]
grad2 = x[:, 0]**2+x[:, 1]**2
h = rng.normal(size=len(x))+1j*rng.normal(size=len(x))
lhs = (np.vdot(F*h, l@(F*h))-np.vdot(F*F*h, l@h)).real
rhs = 0.5*np.dot(np.abs(h)**2, grad2/beta+1/beta**2)
assert lhs <= rhs + 1e-12
print('AR28B character orthogonality, frame, sharp band factor and signed derivative controls passed')
