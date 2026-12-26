"""Enumerate the surviving sign words in the anonymous Wilson list test."""
from itertools import product
from math import comb


def same_boundary(a, b):
    differences = [(1 << i) ^ (1 << j) for i, j in zip(a, b)]
    return len(set(differences)) == 1


for n in range(1, 6):
    words = list(product(range(n), repeat=4))
    first = sum(len(set(a)) == 1 for a in words)
    second = sum(same_boundary(a, b) for a in words for b in words)
    assert first == n
    assert second == n**4 + 16 * comb(n, 2)
    print(n, first, second)
