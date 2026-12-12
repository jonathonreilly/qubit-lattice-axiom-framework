"""Guide for row 2309. A two-state guide supplies no Wilson estimate."""
from math import exp, expm1, log
from resource import RUSAGE_SELF, getrusage
from sys import argv, platform


def fold(x):
    return (1 + x) ** 2 / (1 + x * x)


def two_levels():
    print("m=2, c=log(2); energy count threshold=1")
    print("D  count_slow count_fixed  theta_slow theta_fixed  R_slow R_fixed"
          "  overlap_full overlap_visible  hidden_log_fold")
    for side in (8, 32, 128, 512, 2048):
        slow_energy = 1 / side
        fixed_energy = log(2)
        slow = exp(-2 * slow_energy)
        fixed = exp(-2 * fixed_energy)
        print(f"{side:4d} {int(slow_energy <= 1):6d} {int(fixed_energy <= 1):11d}"
              f" {exp(-slow_energy):12.8f} {exp(-fixed_energy):10.8f}"
              f" {fold(slow):10.8f} {fold(fixed):10.8f}"
              f" {1 - slow:13.8f} {1.0:15.8f} {log(fold(slow)):16.8f}")
    print("one-shape Xi for the fixed-energy model =", exp(-log(2)))


def multiply(left, right):
    columns = tuple(zip(*right))
    return [[sum(a * b for a, b in zip(row, column)) for column in columns]
            for row in left]


def power(matrix, exponent):
    size = len(matrix)
    result = [[int(i == j) for j in range(size)] for i in range(size)]
    while exponent:
        if exponent % 2:
            result = multiply(result, matrix)
        matrix = multiply(matrix, matrix)
        exponent //= 2
    return result


def trace(matrix):
    return sum(row[i] for i, row in enumerate(matrix))


def hidden_label():
    """Sew the four-state kernels and integrate the variance over each fibre."""
    print("m=2; two equally likely visible states and two hidden labels")
    print("D  G_grid   H_fine     R_full     R_redrawn  overlap_full  log_fold_cost")
    for side in (8, 32, 128, 512, 2048):
        flip = -expm1(-1 / side**2) / 2
        states = [(visible, label) for visible in range(2) for label in range(2)]
        step = [[0.5 * (1 - flip if s == t else flip) for _, t in states]
                for _, s in states]
        half = power(step, side)
        full = multiply(half, half)
        folded = multiply(full, full)
        ratio = trace(full)**2 / trace(folded)
        overlap = sum(min(a, b) for a, b in zip(full[0], full[1]))

        # Average the initial label with its posterior (1/2) at fixed colour.
        # Sum over both final labels at fixed final colour.
        observed = [[sum(half[u][v] for u in (2*i, 2*i+1) for v in (2*j, 2*j+1)) / 2
                     for j in range(2)] for i in range(2)]
        observed_full = multiply(observed, observed)
        observed_ratio = trace(observed_full)**2 / trace(multiply(observed_full, observed_full))

        grid_weight = 0.0
        within = 0.0
        for row in half:
            for group in range(2):
                densities = [4 * row[2*group], 4 * row[2*group+1]]
                mean = sum(densities) / 2
                grid_weight += (mean - 1)**2 / 8
                within += sum((value - mean)**2 for value in densities) / 16
        slow = exp(-2 / side)
        checks = (grid_weight, within - slow, ratio - fold(slow), observed_ratio - 1,
                  overlap - (1 - slow), 1 + grid_weight + within - trace(full))
        if any(abs(error) > 2e-10 for error in checks):
            raise AssertionError("matrix guide exceeded its rounding tolerance")
        print(f"{side:4d} {grid_weight:.1e} {within:11.8f} {ratio:11.8f}"
              f" {observed_ratio:11.8f} {overlap:14.8f} {log(ratio / observed_ratio):14.8f}")


def main():
    if argv[1:] == ["--matrix"]:
        hidden_label()
    elif not argv[1:]:
        two_levels()
    else:
        raise SystemExit("use no argument or --matrix")
    peak = getrusage(RUSAGE_SELF).ru_maxrss
    peak_bytes = peak if platform == "darwin" else 1024 * peak
    print(f"peak resident memory < {1 + peak_bytes // (1024**2)} MiB")
    if peak_bytes >= 2 * 1024**3:
        raise RuntimeError("memory limit exceeded")


if __name__ == "__main__":
    main()
