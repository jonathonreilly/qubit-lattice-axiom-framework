"""Row 2030: polynomial fits in u^2 (u = t/0.001) of the test A values in testA_formula1_fine.txt."""
import re, sys
sys.path.append('/Users/jonreilly/Library/Python/3.13/lib/python/site-packages')
import numpy as np
txt = open('/Users/jonreilly/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-1868-check/testA_formula1_fine.txt').read()
rows = re.findall(r"t=([0-9.]+): G=\{'neutral': np.float64\(([-0-9.e]+)\), 'charged': np.float64\(([-0-9.e]+)\), 'full': np.float64\(([-0-9.e]+)\)\}", txt)
t = np.array([float(r[0]) for r in rows]); G = np.array([[float(x) for x in r[1:]] for r in rows])
u2 = (t/0.001)**2
ref = {'neutral': 2257249/3633630, 'charged': -1.9708647563257973 - 0.6212104699708015, 'full': -1.9708647563257973}
for col, name in enumerate(('neutral', 'charged', 'full')):
    y = G[1:, col] - G[0, col]
    for deg in (2, 3, 4, 5):
        V = np.stack([u2[1:]**j for j in range(1, deg+1)], 1)
        c = np.linalg.lstsq(V, y, rcond=None)[0]
        g2 = 2*c[0]/0.001**2
        print(f"{name:8s} deg {deg}: G''(0) = {g2:.8f}  -G''/968 = {-g2/968:.10f}  (row 1868 replay of (8): {ref[name]:.10f}; diff {-g2/968-ref[name]:.2e})")
