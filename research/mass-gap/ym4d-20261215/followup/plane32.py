import math
import random


def exponent_check():
    epsilon = 0.25
    m_exp = 0.1
    n_exp = 17.0 / 32.0
    r_extra = epsilon / 16.0
    k = 136
    cutoff = 2 * m_exp - k * r_extra
    ward = 3 * m_exp + r_extra - 1
    grid = 3 * (n_exp - m_exp)
    total_cutoff = 2 * cutoff + grid
    total_ward = 2 * ward + grid
    assert k * epsilon / 16.0 > 2
    assert total_cutoff < 0
    assert abs(total_ward + 3.0 / 40.0) < 1e-12
    return cutoff, ward, grid, total_cutoff, total_ward


def gram_check(seed=3201):
    random.seed(seed)
    for s in range(1, 9):
        amplitudes = [random.random() for _ in range(s)]
        coefficients = [random.uniform(-1, 1) for _ in range(s)]
        left = sum(a * c for a, c in zip(amplitudes, coefficients)) ** 2
        right = s * max(a * a for a in amplitudes) * sum(c * c for c in coefficients)
        assert left <= right + 1e-12
    return 8


def spectral_factor_check():
    for t in [1, 2, 7, 31]:
        for energy in [0.0, 0.2 / t, 0.9 / t, 1.0 / t]:
            transfer_weight = math.exp(-2 * t * energy)
            assert transfer_weight + 1e-15 >= math.exp(-2)
    return 16


def failure_controls():
    n = 41
    error = 0.01
    coherent = (n * error) ** 2
    claimed_without_volume = error ** 2
    assert coherent > claimed_without_volume
    unsquared = error
    assert unsquared > error ** 2
    return coherent, claimed_without_volume, unsquared


if __name__ == "__main__":
    exponents = exponent_check()
    print("lambda exponents", " ".join(f"{x:.12f}" for x in exponents))
    print("Gram dimensions checked", gram_check())
    print("spectral points checked", spectral_factor_check())
    controls = failure_controls()
    print("coherent control", " ".join(f"{x:.12f}" for x in controls))
    print("31 deterministic and seeded finite checks")
