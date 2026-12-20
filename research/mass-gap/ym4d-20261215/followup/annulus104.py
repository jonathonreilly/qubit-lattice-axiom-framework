"""AN104 (4) in bits. The observation G gives cyclic binary linear forms."""
from fractions import Fraction as F
from math import comb


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            t = row.bit_length()
            if t in pivots:
                row ^= pivots[t]
            else:
                pivots[t] = row
                break
    return len(pivots)


def test(base):
    N = 9
    V = (1 << N) - 1
    Q = [16, 56, V]  # central intervals of widths 1, 3 and 9
    G = [((base << j) | (base >> (N-j))) & V for j in range(N)]
    H = [rank(G + [1 << j for j in range(N) if m >> j & 1]) - rank(G)
         for m in range(1 << N)]

    def gain(m, U):
        return H[m | U] - H[m]

    total = F(0)
    pairs = []
    for j in range(1, 3):
        scores = []
        for i in range(j):
            U, W, O = Q[i], Q[j] ^ Q[i], V ^ Q[j]
            a, J = F(0), F(0)
            # Each k-subset of d flags has integrated weight 1/((d+1) C(d,k)).
            for m in range(1 << N):
                u, w, o = m & U, m & W, m & O
                for e in range(N):
                    p = 1 << e
                    if p & U and not p & m:
                        a += F(gain(u | o, p) - gain(m, p),
                               N * comb(N-1, m.bit_count()) * 3**i)
                J += F(gain(o, u) - gain(w | o, u),
                       (N+1) * comb(N, m.bit_count()) * 3**i)
            assert a*a <= 8*J
            pairs.append((str(a), str(J)))
            scores.append(a*a * F(3**i, 3**j))
        total += max(scores)
    assert total <= 6  # b=3, C=1
    print(base, pairs)


if __name__ == '__main__':
    for mask in [3, 7, 9, 17, 19, 511]:
        test(mask)
