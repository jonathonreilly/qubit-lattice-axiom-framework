import itertools, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from geom import *
# every plaquette has four colours; colour well defined at other endpoint (i-link at z vs from z+e_i backwards same link) -- formula is per link so only check 4 colours.
bad = 0
for z in itertools.product(range(2), repeat=4):
    for a, b in itertools.combinations(range(4), 2):
        split((z, a, b))
# degree of G at selected nodes = 6 and simple
for z in itertools.product(range(2), repeat=4):
    for i in range(4):
        if colour(z, i) in SEL:
            nb = []
            for p in plaqs_at_link(z, i):
                s, u = split(p)
                assert (z, i) in s
                other = s[0] if s[1] == (z, i) else s[1]
                nb.append(other)
            assert len(set(nb)) == 6, nb
print("geom ok: 4 colours per plaquette, G 6-regular simple at all 2^4 parity classes")
