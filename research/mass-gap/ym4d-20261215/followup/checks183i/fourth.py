"""FT183i. Count the actual ordered strips and stress a common time link."""

from collections import Counter
from itertools import product

import numpy as np
from scipy.spatial.transform import Rotation


def strips(length):
    spatial, temporal = Counter(), Counter()
    for x, y, z in product(range(length), repeat=3):
        if x+1 < length:
            spatial.update(("xy", x, t, 0) for t in range(y))
            spatial.update(("xz", x, y, t) for t in range(z))
        if y+1 < length:
            spatial.update(("yz", x, y, t) for t in range(z))
        temporal.update(("xt", t, 0, 0) for t in range(x))
        temporal.update(("yt", x, t, 0) for t in range(y))
        temporal.update(("zt", x, y, t) for t in range(z))
    return max(spatial.values()), max(temporal.values())


for size in (4, 8, 16, 32):
    counts = strips(size)
    assert counts == ((size-1)*size, (size-1)*size**2)
    print("side, maximum spatial and temporal uses", size, *counts)


def chord(vectors):
    value = Rotation.identity()
    for vec in vectors:
        value = value * Rotation.from_rotvec(2*vec)
    x, y, z, w = value.as_quat()
    return np.array([x, y, z, w-1])


common = np.array([0.13, -0.02, 0.06])
base = np.zeros(3), common, np.zeros(3), -common
assert np.linalg.norm(chord(base)) < 1e-14
for step in (1e-3, 1e-5, 1e-7):
    a, d, b = step * np.eye(3)
    args = a, common+d, -b, -common
    error = np.linalg.norm(chord(args) - np.r_[a+d-b, 0])
    mixed = max(np.linalg.norm(v) for v in args)*3*step
    print("step, error/mixed, error/step^2", step, error/mixed, error/step**2)
    assert 0.1 < error/mixed < 2
assert error/step**2 > 1e5
