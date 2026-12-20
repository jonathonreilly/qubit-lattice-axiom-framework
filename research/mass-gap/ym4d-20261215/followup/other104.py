"""OA104. Exact entropy accounting in bits on stationary parity observations."""
from fractions import Fraction as F

def rank(rows):
    pivots = {}
    for v in rows:
        while v:
            i = v.bit_length()
            if i not in pivots:
                pivots[i] = v
                break
            v ^= pivots[i]
    return len(pivots)

def test(b, M):
    volume = b**M
    all_sites = (1 << volume) - 1
    q = [((1 << b**m) - 1) << ((volume - b**m)//2) for m in range(M+1)]
    tests = 0
    active = 0
    # Z is iid uniform, G displays the fixed linear forms in rows.
    for stride in [1, 2, b, volume//3, volume//2, volume]:
        for width in [1, 2, 3, b, volume]:
            base = 0
            for i in range(width):
                base |= 1 << ((i*stride) % volume)
            rows = [((base << i) | (base >> (volume-i))) & all_sites
                    for i in range(volume)]
            S = F(rank(rows), volume)
            def free(mask):
                return mask.bit_count() - rank(v & mask for v in rows)
            c = [F(free(mask), b**m) for m, mask in enumerate(q)]
            assert all(0 <= u <= v <= 1-S for u,v in zip(c, c[1:]))
            total = F(0)
            for m in range(1, M+1):
                rhs = sum(F(b**p,b**m)*(c[p]-c[p-1]) for p in range(1,m+1))
                gains = []
                for n in range(m):
                    d = 1 - F(free(q[m])-free(q[m]^q[n]),b**n)
                    gain = max(0, S-d)*F(b**n,b**m)
                    assert 0 <= gain <= rhs
                    gains.append(gain)
                total += max(gains)
            active += total > 0
            assert total <= F(b,b-1)*(c[-1]-c[0]) <= F(b,b-1)*(1-S)
            tests += 1
    assert active
    print(f'b={b} depth={M} tests={tests} positive sums={active}')

if __name__ == '__main__':
    test(3, 5)
    test(27, 2)
