# GUIDE only (floats). Test of the flat-exterior majorant for adjoint labels on K_{3,3}.
# F(R) = sum eps(a_v.) eps(b_.w) prod R^{vw}[a_vw, b_vw];  flat value F(1).
import numpy as np, itertools
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Rot
eps = np.zeros((3,3,3))
for p in itertools.permutations(range(3)):
    eps[p] = np.linalg.det(np.eye(3)[list(p)])
def F(Rs):
    # Rs[v][w] 3x3. a indices: a[v][w]; b indices b[v][w]
    # contract: prod_v eps[a_v0,a_v1,a_v2] prod_w eps[b_0w,b_1w,b_2w] prod R[v][w][a_vw,b_vw]
    T = np.einsum('abc,ai,bj,ck->ijk', eps, Rs[0][0], Rs[0][1], Rs[0][2])  # row0: indices b00,b01,b02
    U = np.einsum('abc,ai,bj,ck->ijk', eps, Rs[1][0], Rs[1][1], Rs[1][2])
    W = np.einsum('abc,ai,bj,ck->ijk', eps, Rs[2][0], Rs[2][1], Rs[2][2])
    return np.einsum('ijk,lmn,pqr,ilp,jmq,knr->', T, U, W, eps, eps, eps)
I = [[np.eye(3)]*3]*3
print('flat', F(I))
rng = np.random.default_rng(1)
def obj(v, sgn):
    Rs = [[Rot.from_rotvec(v[9*i+3*j:9*i+3*j+3]).as_matrix() for j in range(3)] for i in range(3)]
    return -sgn*F(Rs)
best = 0
for t in range(40):
    for sgn in (1,-1):
        r = minimize(obj, rng.normal(size=27)*2, args=(sgn,), method='BFGS')
        best = max(best, -r.fun)
print('max |F| found', best)
