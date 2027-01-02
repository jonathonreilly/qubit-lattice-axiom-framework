"""Exact arithmetic replay of the hand comparisons in FINISH row 1999."""

from fractions import Fraction


def main():
    beta = Fraction(51, 50)
    assert Fraction(1011, 1000) < beta < Fraction(119, 100)
    assert 4 * beta / (4 + 2 * beta) < Fraction(7, 10)
    assert 12 * beta * Fraction(7, 10) < 9

    paired_weight = Fraction(5, 14)
    other_links = 9 * paired_weight**2 + 5 * (1 - paired_weight) ** 2
    adjacent_cost = Fraction(1, 12) + (1 + 2 * other_links) / 48
    stabilizer_cost = Fraction(10, 64) * 4 * Fraction(2, 3)
    marked_cost = (1 + (Fraction(5, 2) + 9 * stabilizer_cost) / 4) / 12
    assert other_links == Fraction(45, 14)
    assert adjacent_cost == Fraction(5, 21)
    assert stabilizer_cost == Fraction(5, 12)
    assert marked_cost == Fraction(41, 192)
    assert max(marked_cost, Fraction(11, 50)) < adjacent_cost
    assert 4 * beta**2 * adjacent_cost == Fraction(867, 875) < 1

    assert (5 * beta / 3) ** 2 == Fraction(17, 10) ** 2 < 3
    assert Fraction(3, 5) * (1 + Fraction(6, 64)) < Fraction(2, 3)
    assert Fraction(7, 4) ** 2 > 3
    assert 12 * Fraction(6, 25) > 1
    print("Matched the stated rational comparisons in (15)–(19).")


if __name__ == "__main__":
    main()
