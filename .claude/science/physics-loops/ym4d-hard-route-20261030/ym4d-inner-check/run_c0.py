import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z4 import *
t0 = time.time()
kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
lines = Counter()
for kind, reps in (("sel", sel_reps()), ("uns", uns_reps())):
    for l in reps:
        st = arcs_out(l) if kind == "sel" else unsel_start_arcs(l)
        C = tuple(closed_counts_marked(st, k, marked=False) for k in range(2, min(kmax, 6) + 1))
        C0 = tuple(closed_counts_marked(st, k, marked=True) for k in range(2, kmax + 1))
        lines[(kind, C, C0)] += 1
        print(kind, l, "C", C, "C0", C0, "t=%.0f" % (time.time() - t0), flush=True)
print("SUMMARY")
for k, v in sorted(lines.items()):
    print(v, "reps:", k)
