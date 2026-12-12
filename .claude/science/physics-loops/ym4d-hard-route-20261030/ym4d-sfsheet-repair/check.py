"""Exact arithmetic diagnostics for FINISH row 2116. Run with python3 -I."""

from fractions import Fraction as Q
from math import comb


def haar_coordinate_even(power):
    """Weyl integral of x**(2*power), x = tr(U)/2."""
    return Q(comb(2 * power, power), (power + 1) * 4**power)


def adjoint_moment(power):
    """Weyl integral of (4*x**2 - 1)**power."""
    return sum(comb(power, j) * 4**j * (-1)**(power - j)
               * haar_coordinate_even(j) for j in range(power + 1))


def falsifiers():
    beta = Q(11, 20)
    edge_price = Q(3, 200) + Q(1, 1000)
    budget = Q(4, 10000)
    assert haar_coordinate_even(1) == Q(1, 4)
    assert haar_coordinate_even(5) == Q(21, 512)
    assert adjoint_moment(1) == 0 and adjoint_moment(2) == 1
    assert adjoint_moment(6) == 15
    r2_upper = beta**2 / 24
    sites = 6**4
    cube_count = comb(3, 2) * 2**2
    assert (sites, 4 * sites, 6 * sites, cube_count) == (1296, 5184, 7776, 12)
    # One six-fold singlet trace per site, and six plaquette factors.
    torus_base = 15 * (3 * r2_upper)**6 / (1 - 4 * edge_price)
    assert 0 < torus_base < Q(1, 8_000_000) < budget
    # Six adjoint factors, Schur cap integral 1/81, twelve translates.
    cubes = cube_count * (3 * r2_upper)**6 / 81 / (1 - 12 * edge_price)
    cube_rank_bound = cube_count * (3 * r2_upper)**6 / (1 - 12 * edge_price)
    assert 0 < cubes < Q(1, 10**9) and cubes < cube_rank_bound < budget
    assert Q(1, 8_000_000) + Q(1, 10**9) < budget
    print(f'full torus: upper bound ({torus_base})^{sites}')
    print(f'12 doubled cubes: upper bound {cubes}')


def sparse_fundamental_sector():
    u = Q(125, 121) * (1 + Q(1, 648))
    y = Q(11, 40)
    assert u < Q(26, 25) and u * y < Q(3, 10)
    assert u * y**2 / (2 * (1 - y/3)) < Q(7, 160)
    ratio = Q(13, 10) * (Q(7, 160) + Q(3, 640)) / Q(9, 80)
    assert Q(13, 10)**16 > 64 and ratio == Q(403, 720) < Q(14, 25)
    total = 12 * Q(7, 160)**6 + Q(3, 5) * (Q(7, 18)**10 + Q(14, 25)**16)
    assert total < Q(1, 5000)
    print('sector with 16 times the fundamental face count at most the area: below 1/5000')


if __name__ == '__main__':
    falsifiers()
    sparse_fundamental_sector()
