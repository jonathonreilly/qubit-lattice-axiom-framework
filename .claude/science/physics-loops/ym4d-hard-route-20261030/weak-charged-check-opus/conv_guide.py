"""GUIDE: folded midpoint averages of f and f_n with this folder's own float
coding of the trace terms (f_series in fd_guide.py), N = 8, 12, 16, 24."""
import itertools, math, sys, time
import numpy as np
sys.argv = [sys.argv[0], sys.argv[1]] + sys.argv[2:]
import fd_guide_core as core
for N in map(int, sys.argv[2:]):
    t0 = time.time()
    nodes = (np.arange(N//2) + 0.5)*2*math.pi/N
    tot = np.zeros(2)
    for k in itertools.product(nodes, repeat=4):
        tot += core.f_series(np.array(k))
    ch, ne = tot/(N//2)**4
    print(f"GUIDE N={N}: charged {ch:.10f} neutral {ne:.10f} total {ch+ne:.10f} ({time.time()-t0:.0f} s)", flush=True)
