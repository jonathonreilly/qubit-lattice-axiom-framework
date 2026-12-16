"""Dyadic shell checks for gain16.md. No probabilistic input is verified."""
from fractions import Fraction as F


def shells(T, R, b):
    assert b*b <= T <= R
    h = b
    total = F(b**2, R**4)
    while h <= R:
        total += F(h, R)**4 * (F(1, min(h, T)) + F(1, R))
        h *= 2
    assert total * T < 4
    return total


if __name__ == "__main__":
    count = 0
    for i in range(2, 33):
        for j in (i, i+1, 2*i):
            for k in range(i//2 + 1):
                shells(2**i, 2**j, 2**k)
                count += 1
    # T=Lambda^.9, R=lambda=Lambda. Fixed separation and b=1.
    T, R = 2**27, 2**30
    assert F(T**5, R**4) > 1
    print("passed", count, "shell checks, old squared excess", F(T**5, R**4))
