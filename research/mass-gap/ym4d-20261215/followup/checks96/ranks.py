"""LO96. Exhaust a five-vertex multigraph and test finite SU(2) actions."""
import resource
import os
import sys
from math import pi
import numpy as np
from geometry import guard, inv, qexp, times, word

guard()
edges = [(0,1)]*3 + [(2,3)]*3 + [(1,2),(1,4),(4,2)]
count = 1 << len(edges)
internal = (1 << 7)-1


def counters(edge_set):
    labels = list(range(5))
    for x,y in edge_set:
        old, new = labels[x],labels[y]
        labels = [new if i == old else i for i in labels]
    components = set(labels)
    cycles = [sum(labels[x]==c for x,y in edge_set) - labels.count(c)+1
              for c in components]
    s = sum(3 if r==0 else 1 if r==1 else 0 for r in cycles)
    return 3*len(edge_set)-15+s, sum(cycles)


basis = np.eye(4)[1:]
blocks = []
for j,(x,y) in enumerate(edges):
    m = np.arange(1.,4.)*(0.49+j)
    a = qexp(0.4*np.cos(m)+0.27*np.sin(m*1.83))
    # Differentiate g_x a g_y^{-1} in both endpoint frames.
    b = np.zeros((4,15))
    for i,t in enumerate(basis):
        b[:,3*x+i] = times(t,a)
        b[:,3*y+i] = -times(a,t)
    blocks.append(b)

r, total = {}, {}
for mask in range(count):
    indices = [i for i in range(len(edges)) if mask & (1 << i)]
    r[mask], nullity = counters([edges[i] for i in indices])
    total[mask] = r[mask]+nullity
    if indices:
        a = np.vstack([blocks[i] for i in indices])
        sing = np.linalg.svd(a,compute_uv=False)
        assert not np.any((sing >= 1e-10) & (sing <= 1e-6))
        assert 3*len(indices)-int(sum(sing > 1e-8)) == r[mask]

checks = 0
exceptional = [0]*count
for mask in range(count):
    bits = [1 << i for i in range(len(edges)) if not mask & (1 << i)]
    for e in bits:
        full = total[mask|e]-total[mask]
        local = total[(mask|e)&internal]-total[mask&internal]
        assert 0 <= local <= full <= 4
        exceptional[mask|e] = max(exceptional[mask|e],
                                  exceptional[mask]+int(not (e & internal) or full != local))
        for other in bits:
            if e != other:
                assert full <= total[mask|other|e]-total[mask|other]
                checks += 1
assert exceptional[-1] <= 5*(len(edges)-internal.bit_count())

# Earlier graph fixes both endpoint groups to the center. Through vertex 4
# their signs must agree, whereas the internal readings do not force agreement.
base, e = internal ^ 64, 64
both = base | 128 | 256
assert r[base|e]-r[base] == r[both|e]-r[both] == 3
assert total[base|e]-total[base]+1 == total[both|e]-total[both]
x = qexp(np.array([pi/3,0.,0.]))
def trace(u):
    return word([x,u,x,inv(u)])[0]
delta = abs(trace(np.eye(4)[0])-trace(qexp(np.array([0.,pi/4,0.]))))
assert delta > 1e-4
print(f"subgraphs={count} increment_comparisons={checks} max_exceptions={exceptional[-1]}")
print(f"center_rank_tie=3 nullity_difference=1 joining_trace_change={delta:.7g}")
guard()
print("checks passed")
print("peak_bytes",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      "nice",os.getpriority(os.PRIO_PROCESS,0),file=sys.stderr)
