"""MV183i. Test a cut on a free spatial cube, including the actual SU(2) product."""
from itertools import product
import numpy as np
from scipy.linalg import null_space
from scipy.spatial.transform import Rotation

rng = np.random.default_rng(183)
L = 6
vertices = list(product(range(L), repeat=3))
index = {v: j for j, v in enumerate(vertices)}
edges, tree, boundary = [], [], []
for v in vertices:
    for axis in range(3):
        if v[axis] == L-1:
            continue
        y = list(v)
        y[axis] += 1
        edges.append((index[v], index[tuple(y)]))
        tree.append(not any(v[axis+1:]))
        boundary.append(any(v[j] in (0, L-1) for j in range(3) if j != axis))
tree = np.array(tree)
boundary = np.array(boundary)
rim = np.array([0 in v or L-1 in v for v in vertices])
u, v = np.array(edges).T
a = np.eye(len(vertices))[v] - np.eye(len(vertices))[u]
a0 = a[:, 1:]
assert tree.sum() == len(vertices)-1
# Start with free log shifts. Compute their orthogonal decomposition before
# imposing the potential constraint, independently of tree integration.
free = np.eye(len(edges))[:, ~(tree | boundary)]
pot = np.linalg.solve(a0.T @ a0, a0.T @ free)
basis = null_space(pot[rim[1:]], rcond=1.e-11)
assert basis.shape[1] > 2
weights = basis @ rng.standard_normal((basis.shape[1], 3))
lift = free @ weights
p = np.vstack((np.zeros(3), pot @ weights))
w = lift-a @ p
assert np.linalg.norm(a.T @ w) < 1.e-10
assert np.linalg.norm(p[rim]) < 1.e-10 and np.linalg.norm(p) > .01
recovered = np.linalg.solve(a0[tree], -w[tree])
assert np.max(abs(recovered-p[1:])) < 1.e-10
assert np.max(abs(lift[tree | boundary])) == 0
print("vertices, edges, allowed dimensions", len(vertices), len(edges), basis.shape[1])

# Row-vector convention for the three colour components.
h = 4
rots = Rotation.from_rotvec(rng.normal(size=(h, 3))).as_matrix()
frame = np.eye(3)
start = lift
start_p = p
kinetic = 0.
bad = 0.
for j, o in enumerate(rots):
    next_frame = frame @ o
    end = (1-(j+1)/h)*lift @ next_frame
    end_p = (1-(j+1)/h)*p @ next_frame
    shift = -start_p + end_p @ o.T
    delta = start+a @ shift-end @ o.T
    assert np.max(abs(shift[rim])) < 1.e-11
    assert np.max(abs(delta-w @ frame/h)) < 1.e-11
    kinetic += (delta**2).sum()
    bad += ((start-end @ o.T)**2).sum()
    if j == 1:
        probe = start, end, o, shift, delta
    start, start_p, frame = end, end_p, next_frame
predicted = (w*w).sum()/h
assert abs(kinetic-predicted) < 1.e-10 and bad > kinetic+.001
print("two-arm kinetic term", kinetic, "omitting temporal compensation", bad)

# Direct plaquette products in the quaternion group. The rotation angle
# is twice the length of the imaginary exponential coordinate.
s, t, o, dv, delta = probe
g = Rotation.from_matrix(o)
for scale in (1.e3, 1.e6):
    def exp(y):
        return Rotation.from_rotvec(2*y/scale)

    def chord(y):
        x = y.as_quat()
        assert np.all(x[:, 3] > 0)
        return scale*x[:, :3]

    first, last = exp(s), exp(t)
    rail = exp(dv)*g
    face = first*rail[v]*last.inv()*rail[u].inv()
    reverse_rail = rail.inv()*g
    err = np.max(abs(chord(face)-delta))
    rev = np.max(abs(chord(reverse_rail)+dv @ o))
    wrong = np.max(abs(chord(reverse_rail)+dv))
    print("scale, forward and reverse errors, missing adjoint", scale, err, rev, wrong)
    assert err < 50/scale and rev < 20/scale and wrong > .01
