"""PE63 recovery. Prefix and constant-gauge counterchecks, not a simulation."""
from fractions import Fraction as F
from itertools import product
from collections import Counter


def check_order(s):
    seen = set()
    exceptions = Counter()
    def offset(x, i, delta=1):
        return tuple((u + delta*(i == j)) % s for j, u in enumerate(x))
    for wrap, i in product((False, True), range(3)):
        a, b = sorted(set(range(3)) - {i})
        for layer in ([s-1] if wrap else range(s-1)):
            for xa, xb in product(range(s), repeat=2):
                v = [None]*3
                v[i], v[a], v[b] = layer, xa, xb
                x = tuple(v)
                complete = False
                for j, sign in product((a,b), (-1,1)):
                    y = offset(x, j, sign)
                    p = x if sign == 1 else y
                    face = {(y,i), (p,j), (offset(p,i),j)}
                    complete |= face <= seen
                if i == 1 and not wrap and not xa:
                    for z in range(s):
                        far = (z, layer+1, xb)
                        for j in (1, 2):
                            assert not {(far,j), (offset(far,j,-1),j)} & seen
                elif not complete and (wrap or i != 0):
                    exceptions[wrap] += 1
                seen.add((x,i))
    assert len(seen) == 3*s**3
    assert exceptions == {False: s-1, True: 3}
    print(s, len(seen), exceptions[False], exceptions[True])


def mult(q, r):
    a,b,c,d = q
    e,f,g,h = r
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


for side in (8,10,12):
    check_order(side)
i, j = (0,1,0,0), (0,0,1,0)
assert mult(mult(i,j), (0,-1,0,0)) == (0,0,-1,0)
print("constant gauge i sends a pin j to -j")
h = F(12,7)
k = (1+h/6)/5
margin = 2/(6+h*h/8) - (1+h*h*k*k)/4
assert margin > 0
print("single-link inequality at H=12/7, margin after division by H", margin)
