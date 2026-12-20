"""RE105: finite probability identities and a failed posterior substitution."""
from fractions import Fraction as Q
from itertools import product

def split():
    # Hidden z, two equally weighted orientations per quotient coordinate.
    # Entries below are *joint masses* in the conditional law given z.
    rows = [[(9, 5), (15, 4), (1, 2)], [(3, 2), (4, 20), (6, 1)]]
    mask = [[(1, 1), (1, 0), (0, 0)], [(1, 0), (1, 1), (0, 0)]]
    lam = Q(1, 8)
    erased = []
    wrong = []
    for z, row in enumerate(rows):
        assert sum(map(sum, row)) == 36
        q = [Q(sum(cell), 36) for cell in row]
        a = [sum(Q(w*h, 36) for w, h in zip(cell, flag))
             for cell, flag in zip(row, mask[z])]
        H = max(a)
        e = [lam*H, lam*H, Q(0)]
        got = []
        for u in range(3):
            assert lam*a[u] <= e[u] <= q[u]
            residual = (e[u]-lam*a[u])/(q[u]-lam*a[u])
            p = sum(Q(w,36)*(lam*h+(1-lam*h)*residual)
                    for w, h in zip(row[u],mask[z][u]))
            assert p == e[u]
            got.append(p)
        erased.append([p/sum(got) for p in got])
        wrong.append([w/sum(q[:2]) for w in q[:2]])
    assert erased[0] == erased[1] == [Q(1,2), Q(1,2), Q(0)]
    assert wrong[0] != wrong[1]  # using a constant erase chance within cap
    print('Two projected cap laws coincide; constant posterior substitution fails')

def adaptive():
    # The next step is bad if the previous pair of coins were both tails.
    # Before observing any coins at this step the good mark is fixed.
    m = 8
    for p in [Q(1, 10**10), Q(1, 2)]:
        # State is (good next, union of erased positions, good count).
        dist = {(True,0,0): p}
        for _ in range(m):
            nxt = {}
            for (good, mask, count), w in dist.items():
                for coins in range(4):
                    key = (coins!=0, mask | (coins if good else 0), count+good)
                    nxt[key] = nxt.get(key,0)+w/4
            dist = nxt
        fail = sum(w for (_,mask,h),w in dist.items() if mask!=3 and h>=m//2)
        assert fail/p <= 2*Q(1,2)**(m//2)
        print('initial mass', p, 'miss on enough good steps, conditional', fail/p)
    for x,y,z in product(range(12), repeat=3):
        assert x*x <= 2*y*z+3*((x-y)**2+(x-z)**2)
    for b in range(2,101):
        d = 3*b*b*(b+1)+6*b*(b-1)**2
        assert 12*(62*d+b**3) < 20000*b**3
    print('Quadratic, geometry and moment constants passed')
if __name__ == '__main__':
    split()
    adaptive()
