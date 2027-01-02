"""Exact calibration of the labelled four-strand CPS contractions."""

from fractions import Fraction as Q
from itertools import product
from math import prod


def eps(a, b):
    return b - a


def vectors():
    for a, b, c, d in product(range(2), repeat=4):
        yield (eps(a, b) * eps(c, d), -eps(a, c) * eps(b, d),
               eps(a, d) * eps(b, c))


gram = [[sum(v[i] * v[j] for v in vectors()) for j in range(3)]
        for i in range(3)]
entries = [gram[0][i] * gram[i][j] * gram[j][0]
           for i, j in product(range(3), repeat=2)]
assert Q(sum(entries), 36 * 64) == Q(1, 16)
assert Q(sum(map(abs, entries)), 36 * 64) == Q(11, 144)
assert Q(sum(map(abs, entries[1:])), sum(entries)) == Q(7, 9)
shifted = [entries[0] - sum(entries), *entries[1:]]
assert sum(shifted) == 0
assert Q(sum(map(abs, shifted)), 36 * 64) == Q(1, 12)
print("shared link: signed 1/16, absolute 11/144, eight-map fraction 7/9, corrected absolute 1/12")

moment = Q(1)
for n in range(1, 6):
    moment *= Q(2*n-1, 2*n+2)
    if n == 1:
        assert moment == Q(1, 4)
assert moment == Q(21, 512)
for length in (1, 2, 3, 26):
    faces = 4 * length + 2
    edges = 8 * length + 4
    vertices = 4 * (length + 1)
    assert Q(2**vertices, 2**edges) == Q(4, 2**faces)
print("Haar moments 1/4 and 21/512; one-copy capped tubes agree with Euler count")

signed = absolute = joined = 0
for word in product(range(3), repeat=8):
    weight = prod(gram[word[i-1]][word[i]] for i in range(8))
    signed += weight
    absolute += abs(weight)
    if len(set(word)) > 1:
        joined += abs(weight)
assert signed == 2 * 36**4
assert absolute == 8**8 + 2 * 2**8
assert joined == absolute - 3 * 4**8
assert Q(absolute + 36**4 - 2 * 4**8, 36**4) == Q(71587, 6561)
print("doubled common face, four-strand rim, with the common disk factors removed")
print("signed", Q(signed, 36**4), "absolute", Q(absolute, 36**4),
      "connected absolute", Q(joined, 36**4))
