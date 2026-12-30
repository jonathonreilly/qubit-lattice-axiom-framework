"""Exact finite checks for the simultaneous cost bound.

Use a table of joint masses. The first observation is the row, the
second the column. Compute the two conditional means directly.
This diagnostic is outside the Lean proof.
"""
from fractions import Fraction as F
from itertools import product


def check(table):
    rows, cols = range(len(table)), range(len(table[0]))
    mass = [sum(line) for line in table]
    column = [sum(line[j] for line in table) for j in cols]

    def step(x):
        y = [sum(table[i][j] * x[i] for i in rows) / column[j] for j in cols]
        return [sum(table[i][j] * y[j] for j in cols) / mass[i] for i in rows]

    count = 0
    for data in product(range(-2, 3), repeat=len(rows)):
        x = list(map(F, data))
        fourth = sum(mass[i] * x[i]**4 for i in rows)
        largest = [F() for _ in rows]
        for _ in range(9):
            largest = [max(largest[i], x[i]**2) for i in rows]
            x = step(x)
        # Each row may charge its own maximizing time. Cauchy against
        # the total price conditioned on the row covers every price list.
        assert sum(mass[i] * largest[i]**2 for i in rows) <= 4 * fourth
        count += 1
    print(f"{len(rows)} by {len(cols)} table, {count} inputs, nine times")


if __name__ == "__main__":
    check([[1, 1], [1, 1]])
    check([[19, 1], [1, 13]])
    check([[3, 8, 11, 19], [1, 14, 2, 7], [103, 1, 2, 1]])
    check([[100, 0, 0], [1, 97, 1], [0, 2, 88], [1, 0, 0]])
