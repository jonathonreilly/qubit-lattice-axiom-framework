import numpy as np
from fold import *
for m in (2, 3, 4):
    sel, comp, faces = build(6, m)
    one = np.tile([1., 0, 0, 0], (len(comp), 1))
    flat = np.linalg.eigvalsh(operator(sel, comp, faces, one).toarray())[-1]
    vals = []
    rng = np.random.default_rng(100 + m)
    for t in range(200 if m < 4 else 30):
        A = operator(sel, comp, faces, haar(len(comp), rng)).toarray()
        vals.append(np.linalg.eigvalsh(A)[-1])
    vals = np.array(vals)
    print(f"corner box m={m}: nodes {len(sel)} comp {len(comp)} flat {flat:.4f}  Haar min {vals.min():.4f} med {np.median(vals):.4f} max {vals.max():.4f} frac>=5 {np.mean(vals>=5):.3f}")
