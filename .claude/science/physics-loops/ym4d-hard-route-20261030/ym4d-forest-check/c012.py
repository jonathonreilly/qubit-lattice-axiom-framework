# C0_12 only, pair 01, at all selected and unselected reps (six arcs, one orientation; and reversed)
from itertools import product
from walks import *
g = G((0,1))
reps = [(x, i) for x in product((0, 1), repeat=4) for i in range(4)]
for e in reps:
    if g.sel(e):
        arcs = g.arcs_out(e); tag = "SEL"
    else:
        arcs = []
        for f in faces_at(e):
            s, _ = g.facesplit(f); arcs.append((s[0], s[1], f))
        tag = "UNS"
    tot = 0; totr = 0
    for a in arcs:
        tot += closed_counts(g, a, 12, marked=True)[12].get(0, 0)
        if tag == "UNS":
            totr += closed_counts(g, rev(a), 12, marked=True)[12].get(0, 0)
    print(tag, e, "C0_12", tot, totr, flush=True)
