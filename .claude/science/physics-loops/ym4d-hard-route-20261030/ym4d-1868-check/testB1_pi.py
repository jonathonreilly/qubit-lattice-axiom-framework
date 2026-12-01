"""Row 2030 test B1: my Bloch construction (blochB.py) at p = pi, averaged over the two coarse
momenta of the (6,3,3,3) torus, against the author's finite replay run on the a* lift
(replay_astar.py, no current). Float corroboration."""
import sys
sys.path.insert(0, '/Users/jonreilly/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-1868-check')
sys.path.append('/Users/jonreilly/Library/Python/3.13/lib/python/site-packages'); import numpy as np
import blochB as bb
p = np.pi
built = bb.build(p)
tot = np.zeros(2)
for k in ((0, 0, 0, 0), (np.pi, 0, 0, 0)):
    ch, ne, herm, L = bb.F(k, p, built)
    print("k =", k, "F_ch =", repr(ch), "F_n =", repr(ne), "hermiticity defect", herm)
    tot += (ch, ne)
print("average over k: charged", repr(tot[0]/2), "neutral", repr(tot[1]/2))
