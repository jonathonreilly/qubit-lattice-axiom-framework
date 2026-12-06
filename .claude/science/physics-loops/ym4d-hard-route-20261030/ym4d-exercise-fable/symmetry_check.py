"""Check that the k-step numbers of block_rowsum.py do not depend on the root link.
Roots: every link of the cell {0,1}^4 x 4 axes (even translations preserve the colouring), with the
colour pair that selects it.  For each root and each of its six first arcs, compute (endpoints, sumZ,
sum of isqrt(10^12 Z)) at k = K and collect the distinct triples.  Expect exactly two (adjacent, parallel).
Usage: python3 -I symmetry_check.py K"""
import sys, os, itertools
from collections import Counter
from math import isqrt
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graph import Indexed, colour

K = int(sys.argv[1])
seen = Counter()
for z in itertools.product((0, 1), repeat=4):
    for i in range(4):
        pair = (0, 1) if colour(z, i) in (0, 1) else (2, 3)
        G = Indexed(pair); r = G.id(z + (i,))
        for first, _ in G.nb(r):
            kind = "parallel" if G.nodes[first][4] == i else "adjacent"
            st = Counter({(r, first, 0): 1})
            for k in range(K):
                nx = Counter()
                for (p, c, h), n in st.items():
                    for nb, hh in G.nb(c):
                        if nb != p:
                            nx[(c, nb, h ^ hh)] += n
                st = nx
            Z = Counter()
            for (p, c, h), n in st.items():
                Z[(p, c)] += n * n
            seen[(kind, len(Z), sum(Z.values()), sum(isqrt(10**12 * v) for v in Z.values()))] += 1
for key, n in sorted(seen.items()):
    print(key, "arcs:", n)
print("distinct classes:", len(seen))
