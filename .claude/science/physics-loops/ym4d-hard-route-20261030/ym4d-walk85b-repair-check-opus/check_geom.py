import itertools, sys
sys.path.insert(0, '.')
from geom import *
import random
random.seed(1)
# 1. colour formula agreement and one side of each colour per plaquette
for _ in range(20000):
    v = tuple(random.randrange(-6, 7) for _ in range(4))
    i = random.randrange(4)
    assert colour(v, i) == colour_direct(v, i)
    assert colour(v, i) == colour(add(v, i), i)
    j = random.choice([k for k in range(4) if k != i])
    a, b = min(i, j), max(i, j)
    cols = sorted(colour(s[0], s[1]) for s in plaquette_sides(v, a, b))
    assert cols == [0, 1, 2, 3]
# 2. at each site the four axes have four colours; selected axes xor = 1 (even) / 2 (odd)
for v in itertools.product(range(4), repeat=4):
    cs = [colour(v, i) for i in range(4)]
    assert sorted(cs) == [0, 1, 2, 3]
    sel = [i for i in range(4) if cs[i] in SEL]
    assert (sel[0] ^ sel[1]) == (1 if sum(v) % 2 == 0 else 2)
# 3. at each selected link: 2+2 square arcs and 2 parallel arcs in direction a^3; parallel runs continue straight
nsq = 0
for v in itertools.product(range(4), repeat=4):
    for i in range(4):
        l = (v, i)
        if not selected(l): continue
        kinds = []
        for p, t in arcs(l):
            # square if the two selected sides share an endpoint
            ends_l = {l[0], add(l[0], l[1])}
            ends_t = {t[0], add(t[0], t[1])}
            if ends_l & ends_t:
                kinds.append('sq')
            else:
                kinds.append('par')
                d = [k for k in range(4) if t[0][k] != l[0][k]]
                assert t[1] == i and len(d) == 1 and d[0] == i ^ 3, (l, t)
                # continuation: from t the parallel arcs are along the same direction
                for p2, t2 in arcs(t):
                    e2 = {t2[0], add(t2[0], t2[1])}
                    if not (e2 & {t[0], add(t[0], t[1])}):
                        d2 = [k for k in range(4) if t2[0][k] != t[0][k]]
                        assert d2 == [i ^ 3]
        assert kinds.count('sq') == 4 and kinds.count('par') == 2
        nsq += 1
# square edges at link l: two at each endpoint
print('geometry ok; selected links checked', nsq)
