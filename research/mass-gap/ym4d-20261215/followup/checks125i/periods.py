"""MI125i and the hidden tile in AE125i. All comparisons are integral."""

import sys
from itertools import product
from math import prod

from cuts import budget, columns, cycle, letters, multiply, norm, power, test, trace


def exhaustive(side):
    """Enumerate time-two spin configurations and both split-row replacements."""
    marks = (1, 2, 4, 5)
    z = one = both = 0
    states = list(product((0, 1), repeat=side))
    for row in states:
        # Sum the intermediate time slice directly, factorizing the two marks.
        v1 = test[row[1:3]]
        v2 = test[row[4:6][::-1]]
        spatial = cycle(row)
        for mid in states:
            full = spatial**2*cycle(mid)**2*prod((1+(s == t))**2 for s, t in zip(row, mid))

            def change(i, backward):
                def term(word):
                    a, b = word
                    return (1+(row[i-1] == a))*(1+(a == b))*(1+(b == row[i+2]))*(
                        1+(a == mid[i]))*(1+(b == mid[i+1]))
                total = sum(test[w[::-1] if backward else w]*term(w) for w in letters)
                return term(row[i:i+2]), total

            w1, c1 = change(marks[0], False)
            w2, c2 = change(marks[2], True)
            assert full % (w1*w2) == 0
            z += full
            one += (full//w1)*v1*c1
            both += (full//(w1*w2))*v1*v2*c1*c2
    assert one <= z*norm and both <= z*norm**2
    return z, one, both


def sides():
    for n in (2, 4):
        step, (a, b, _, _) = columns(n)
        for side in range(7, 25):
            pairs, gap = divmod(side, 6)
            z = trace(power(step, side))
            one = trace(multiply(a, power(step, side-3)))
            seq = [z]
            for k in range(1, pairs+1):
                rem = side-6*k
                tile = power(multiply(a, b), k)
                seq.append(trace(multiply(tile, power(step, rem))) if rem else trace(tile))
            assert one**2 <= z*seq[1]
            assert all(x*x <= left*right for left, x, right in zip(seq, seq[1:], seq[2:]))
            assert one**(2*pairs) <= z**(2*pairs-1)*seq[-1]
            if side == 7 and n == 2:
                assert gap == 1 and (z, one, seq[-1]) == exhaustive(side)
            budget()
    print("36 periodic comparisons on sides 7 to 24, exhaustive side 7 at period 2")


def hidden():
    # b=(s,t) predicts two bits x,w independently through identical binary channels.
    # f has amplitude h on a match, 1 otherwise, normalized by sqrt(h^2+1).
    # Square of the operator norm after hiding w is (h+1)^2/(2*(h^2+1)).
    for h in range(2, 11):
        scale = h*h+1
        def amp(x, s):
            return h if x == s else 1

        wide = [[amp(x, s)*amp(w, t) for s, t in letters] for x, w in letters]
        raw = [[sum(a*b for a, b in zip(row, col)) for col in wide] for row in wide]
        # Positive matrix with constant row sums. Normalize by 4*scale^2.
        assert {sum(row) for row in raw} == {(h+1)**4}
        for s, t in letters:
            for x in range(2):
                assert sum(wide[2*x+w][2*s+t]**2 for w in range(2)) == scale*amp(x, s)**2
        narrow = (h+1)**2*2*scale
        assert narrow > sum(raw[0])
        # Conditional density envelope against a uniform hidden bit costs 2*h^2/scale.
        assert narrow*scale <= 2*h*h*sum(raw[0])
    print("9 hidden-tile tests, all 9 fail if the density cost is dropped")


if __name__ == "__main__":
    budget()
    sides()
    hidden()
    print("nice, peak RSS bytes", budget(), file=sys.stderr)
