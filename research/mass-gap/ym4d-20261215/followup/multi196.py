"""MS196 finite diagnostics. Python 3, NumPy. No Monte Carlo."""
import itertools
import math
import numpy as np

def positive(matrix):
    assert np.linalg.eigvalsh((matrix + matrix.T)/2)[0] > -2e-10

# Every order of a small chain of noncommuting local projections.
eye = np.eye(5)
vectors = [eye[i] + (0.9 if i % 2 else -0.65)*eye[i+1] for i in range(4)]
Q = [np.outer(v, v)/(v@v) for v in vectors]
H = sum(Q)
gap = 2
count = 0
for order in itertools.permutations(range(4)):
    X = eye.copy()
    for k in range(1, 10):
        Y = X.copy()
        for i in order[k % 4:] + order[:k % 4]:
            X = (eye-Q[i]) @ X
        loss = eye - X.T @ X
        step = Y.T @ Y - X.T @ X
        positive(gap**2 * step - X.T @ H @ X)
        positive(4*k*H - loss)
        res = eye - np.linalg.inv(eye + k*H)
        positive((1+2*gap+gap**2)*loss - res)
        positive(8*res - loss)
        count += 1
# Skipping an update leaves an exact extra kernel.
Y = eye
for q in Q[:-1]:
    Y = (eye-q) @ Y
assert np.linalg.norm(Y @ eye[-1]) == 1 and eye[-1]@H@eye[-1] > 0

# Conditional expectation on the first Gaussian chaos, all orders mixed.
for m in (4, 16, 64, 256, 1024):
    for a in (1/m, 1/m**2):
        lam = 4*math.sinh(a/2)**2
        tau = lam/(2+lam)
        z = m*m*lam/(1+m*m*lam)
        assert tau <= lam/2 and tau >= lam/(18+lam)
        assert z >= .5 if a == 1/m else z < 1.1/m**2
        q = math.exp(-2*m*a)
        # GD119 inequality on a scalar eigenvalue.
        r = math.exp(-a)
        assert r**(2*(m//2)+1)*(1-r)/(1+r) <= (1-q)/(4*m)+1e-15
        assert z <= 16*(1-q)
print(count, "ordered products, omitted-update control and 10 Gaussian scales passed")
