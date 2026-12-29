"""Exact finite overlap and thermal identities for CQ266. Use SymPy."""
from itertools import product
from sympy import Matrix, eye, zeros


def psd(m):
    assert m == m.T and m[0, 0] >= 0 and m[1, 1] >= 0 and m.det() >= 0


vectors = [Matrix([1, 0]), Matrix([3, 4]), Matrix([5, -12])]
qs = [v*v.T/v.dot(v) for v in vectors]
rho = Matrix([[7, 1], [1, 3]])/10
seen = False
for labels in product(range(3), repeat=4):
    f, cost = eye(2), zeros(2)
    for i in labels:
        f = qs[i]*f
        cost += eye(2)-qs[i]
    e = f.T*f
    d = eye(2)-e
    psd(d)
    psd(4*cost-d)
    diff = (rho**2).trace()-((f*rho*f.T)**2).trace()
    assert diff == 2*(rho**2*d).trace()-(rho*d*rho*d).trace()
    assert 0 <= diff <= 8*(rho**2*cost).trace()
    if (cost-d).det() < 0:
        seen = True
assert seen  # replacing four by one can fail for overlapping cuts
print("CQ266 passed all 81 orders and detected the perturbed constant")
