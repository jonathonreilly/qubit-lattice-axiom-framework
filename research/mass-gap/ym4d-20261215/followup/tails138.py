"""TM138 exact finite diagnostics."""
from fractions import Fraction as Q
from itertools import combinations, product


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def trace_word(seq):
    t = [[1, 0], [0, 1]]
    for m in seq:
        t = mul(t, m)
    return t[0][0]+t[1][1]


def main():
    faces = list(combinations(range(4), 2))
    for mask in product((0, 1), repeat=6):
        counts = [sum(x for x, f in zip(mask, faces) if i in f) for i in range(4)]
        assert sum(counts) == 2*sum(mask)
        for t in (Q(1, 4), Q(1, 3)):
            lhs = Q(1)
            for count in counts:
                lhs *= (1-2*t)**(-2*count)
            assert lhs == ((1-2*t)**(-sum(mask)))**4
            if sum(mask):
                assert lhs > ((1-t)**(-sum(mask)))**4
    # E exp(u chi^2_4 / 2) via scalar Gaussian even moments.
    coeff = [Q(1)]
    for j in range(1, 9):
        coeff.append(coeff[-1]*Q(2*j-1, 2*j))
    for j in range(9):
        terms = sum(coeff[i]*coeff[k]*coeff[l]*coeff[j-i-k-l]
                    for i in range(j+1) for k in range(j-i+1) for l in range(j-i-k+1))
        assert terms == j+1
    choices = ([[3, 1], [1, 2]], [[1, 2], [2, 5]])
    strict = False
    for seq in product(choices, repeat=4):
        lhs = trace_word(seq)**4
        rhs = 1
        for t in seq:
            rhs *= trace_word([t]*4)
        assert lhs <= rhs
        strict |= lhs < rhs
    assert strict
    print("TM138 finite controls passed")


if __name__ == "__main__":
    main()
