"""Lower sums for the rooted charged ghost in the nine-minus-three shell.

Each anchored, directed, closed walk is counted once. The denominator includes
the eight equiprobable nearest-neighbour steps and the logarithm's length.
Run this program through the shared lease and the row's load and RSS guard.
"""
import argparse
from fractions import Fraction
from itertools import product
from math import comb, factorial

from row1906_charged_rows import limits


def unrestricted_moments(length):
    # A return uses equally many positive and negative steps on each axis.
    # For a random ordering at fixed counts the mean squared area is a*b/3.
    half = length // 2
    total = three_areas = 0
    for a in range(half+1):
        for b in range(half-a+1):
            for c in range(half-a-b+1):
                d = half-a-b-c
                denom = (factorial(a)*factorial(b)*factorial(c)*factorial(d))**2
                count = factorial(length)//denom
                total += count
                three_areas += count*a*b
    return total, three_areas


def enumerate_walks(length):
    position = [0, 0, 0, 0]
    multiples = {n: [0] for n in (3, 9)}
    closed = area_squared = weighted = 0

    def visit(remain, area):
        nonlocal closed, area_squared, weighted
        distance = sum(map(abs, position))
        if distance > remain:
            return
        if remain == 0:
            closed += 1
            if area:
                square = area*area
                count = 81*len(set(multiples[3])) - len(set(multiples[9]))
                area_squared += square
                weighted += square*count
            if closed % 16384 == 0:
                limits()
            return
        for axis in range(4):
            for sign in (-1, 1):
                position[axis] += sign
                if distance < remain or abs(position[axis]) < abs(position[axis]-sign):
                    for n in (3, 9):
                        residue = sum((j % n)*n**i for i, j in enumerate(position))
                        multiples[n].append(residue)
                    visit(remain-1, area + (sign*position[0] if axis == 1 else 0))
                    for n in (3, 9):
                        multiples[n].pop()
                position[axis] -= sign

    visit(length, 0)
    if (closed, 3*area_squared) != unrestricted_moments(length):
        raise ArithmeticError('return count or area differs from the multinomial moment')
    if length == 4 and (area_squared, weighted) != (8, 8*320):
        raise ArithmeticError('elementary plaquette count failed')
    return closed, area_squared, weighted


def upper_bound():
    from row1906_balls import P, up
    from row1906_shell import roots

    # Dirichlet gap in a nine-cell. Lower endpoints for the fine eigenvalues
    # give upper endpoints for their reciprocals.
    angles = roots(3)
    x = [max(0, 2*P-2*angles[2*j][0]-2) for j in range(9)]
    reciprocal_sum = largest = 0
    for point in product(range(9), repeat=4):
        if any(point):
            value = up(8*P*10**6, sum(x[j] for j in point))
            reciprocal_sum += value
            largest = max(largest, value)
    print('inverse gap upper, millionths', reciprocal_sum+largest, flush=True)
    if reciprocal_sum+largest >= 10000*10**6:
        raise ArithmeticError('the killed-walk tail requires gap above 1/10000')

    # A bridge of length 2n visits at most 2n possible starting residues.
    # Sum the unrestricted squared area by dividing the axes into two pairs.
    small = 0
    for n in range(1, 257):
        limits()
        moment = sum(comb(n, j)**2*j*j*comb(2*j-2, j)*comb(2*(n-j), n-j)
                     for j in range(2, n+1))
        moment *= comb(2*n, n)
        value = Fraction(4*moment, 3*n*8**(2*n))*min(Fraction(1), Fraction(160*n, 6561))
        small += up(value.numerator*10**12, value.denominator)
    harmonic = Fraction(23, 40)**4*Fraction(77, 60)
    bound = Fraction(small, 10**12)+harmonic+Fraction(1, 2**60)
    print('short bridge upper, trillionths', small, flush=True)
    print('bulk ghost upper bound, upward billionths', up(10**9*bound.numerator, bound.denominator))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('last_length', type=int, choices=(4, 6, 8, 10))
    args = parser.parse_args()
    total = Fraction(0)
    for length in range(4, args.last_length+1, 2):
        limits()
        closed, areas, weighted = enumerate_walks(length)
        term = Fraction(8*weighted, length*8**length*6561)
        total += term
        print('length', length, 'closed', closed, 'sum area^2', areas,
              'weighted area^2', weighted, 'term', term, 'partial', total, flush=True)
    print('bulk ghost lower bound, downward billionths', 10**9*total.numerator//total.denominator)
    upper_bound()
    limits()


if __name__ == '__main__':
    main()
