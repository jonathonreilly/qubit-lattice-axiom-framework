"""WT115 finite likelihood identities on a common noisy four-bit law."""
from itertools import product
from math import isclose


def check():
    # Each equality probability is 5/8 after two independent 1/4 flips of a shared bit.
    words = list(product((0, 1), repeat=4))
    p = {w: (5 if w[0] == w[2] else 3)*(5 if w[1] == w[3] else 3)/256 for w in words}
    assert sum(p.values()) == 1
    for n in (2, 3, 16):
        t = 1/n
        g = sum(v*(16*v)**(-t) for v in p.values())
        for order in ((0, 1, 3, 2), (0, 2, 1, 3)):
            wt = 0
            for d in range(4):
                for prefix in product((0, 1), repeat=d):
                    match = [w for w in words if tuple(w[i] for i in order[:d]) == prefix]
                    mass = sum(p[w] for w in match)
                    x = sum(p[w] for w in match if w[order[d]])/mass
                    a = (x**(1-t)+(1-x)**(1-t))*.5**t
                    wt += n*mass*(mass*2**d)**(-t)*(1-a)
            assert isclose(wt, n*(1-g), abs_tol=1e-12)
        for x in (.25, .375, .625, .75):
            u = v = cu = cv = 1.0
            for j in range(1, 256):
                cu *= (1-x)*(t+j-1)/j
                cv *= (1-x)*(t if j == 1 else j-1-t)/j
                u += cu
                v -= cv
            assert abs(u-x**(-t)) < 1e-12 and abs(v-x**t) < 1e-12
        if n == 2:
            assert g*g < .999 and isclose(sum(v/(16*v) for v in p.values()), 1)
    print("WT115 orders, geometric series and reused draw control pass")


if __name__ == "__main__":
    check()
