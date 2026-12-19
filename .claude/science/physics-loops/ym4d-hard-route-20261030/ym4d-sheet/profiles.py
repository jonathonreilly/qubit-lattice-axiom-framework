"""Check the four prescribed profiles. Outputs are exact normalized coefficients."""

from fractions import Fraction
from itertools import product
from math import factorial


def moment(order):
    value = Fraction(1)
    for j in range(1, order // 2 + 1):
        value *= Fraction(2 * j - 1, 2 * j + 2)
    return value


def middle_value():
    circuit_sum = 0
    for matching in product(range(2), repeat=4):
        agreements = sum(left == right for left, right in zip(matching, matching[1:] + matching[:1]))
        circuit_sum += 2 ** (4 + agreements)
    return Fraction(circuit_sum * 2**8, factorial(3)**4 * 2**16)


def matchings(ends):
    if not ends:
        yield ()
        return
    for i in range(1,len(ends)):
        for tail in matchings(ends[1:i]+ends[i+1:]):
            yield ((ends[0],ends[i]),) + tail


def circuits(first, second):
    neighbours = {}
    for a,b in first + second:
        neighbours.setdefault(a,[]).append(b)
        neighbours.setdefault(b,[]).append(a)
    unvisited = set(neighbours)
    count = 0
    while unvisited:
        count += 1
        queue = [unvisited.pop()]
        while queue:
            for end in neighbours[queue.pop()]:
                if end in unvisited:
                    unvisited.remove(end)
                    queue.append(end)
    return count


def main():
    assert (moment(2), moment(10)) == (Fraction(1, 4), Fraction(21, 512))
    assert 2 ** (8 - 12 + 6) == 4
    middle = middle_value()
    exact = Fraction(1, 256)
    assert (middle * 20736, exact * 20736) == (82, 81)
    contact = Fraction(2, 3) * (16 + 4 + 4)
    assert contact == 16
    assert 2 ** (16 - 32 + 16) == 1
    print("cube 4; doubled middle (sheet, Haar) in 1/20736:", middle * 20736, exact * 20736)
    print("one-link contact", contact, "four-band torus", 1)
    for n, local, rate in ((2,72,Fraction(4,3)),(3,2880,Fraction(2))):
        pairs = list(matchings(tuple(range(2*n))))
        table = [[circuits(p,q) for q in pairs] for p in pairs]
        assert sum(4**c for row in table for c in row) == local
        assert all(sum(Fraction(2**c,factorial(n+1)) for c in row) == rate for row in table)
        assert rate*Fraction(75,77)**(4*n) > 1
        print("tori on a common line", n, "corner sum", local, "transfer row sum", rate)


if __name__ == "__main__":
    main()
