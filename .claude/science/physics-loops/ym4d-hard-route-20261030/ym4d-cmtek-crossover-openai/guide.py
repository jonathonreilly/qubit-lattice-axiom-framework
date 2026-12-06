"""Dyadic width and hidden-sector GUIDEs. No numerical output is used in a proof."""

from math import cos, exp, fsum, log, pi, sin


class SU2:
    def __init__(self, points, modes):
        self.theta = [(i + 0.5) * pi / points for i in range(points)]
        self.sine = [sin(t) for t in self.theta]
        self.dimensions = range(1, modes + 1)
        self.sines = [[sin(k * t) for t in self.theta] for k in self.dimensions]
        self.by_angle = list(zip(*self.sines))

    def coefficients(self, density):
        weights = [x * s for x, s in zip(density, self.sine)]
        normalizer = fsum(x * s for x, s in zip(weights, self.sine))
        return [
            fsum(x * v for x, v in zip(weights, row)) / (k * normalizer)
            for k, row in zip(self.dimensions, self.sines)
        ]

    def reconstruct(self, coefficients):
        weighted = [k * c for k, c in zip(self.dimensions, coefficients)]
        return [
            fsum(x * v for x, v in zip(weighted, row)) / s
            for row, s in zip(self.by_angle, self.sine)
        ]

    def power_then_convolve(self, density, power):
        peak = max(density)
        moved = [(v / peak) ** power for v in density]
        return [c ** 4 for c in self.coefficients(moved)]


def inverse_width(c):
    return -1.5 / log(c)


def su2_samples(points, modes):
    group = SU2(points, modes)
    print(f"SU2 quadrature {points} angles, {modes} dimensions")
    print("beta input        B0       loss_1      loss_2      loss_4      loss_8    5d_B1/B0")
    for beta in (32, 128, 512):
        wilson = [exp(beta * (cos(t) - 1)) for t in group.theta]
        initial = group.coefficients(wilson)[1]
        B0 = inverse_width(initial)
        heat = group.reconstruct([exp(-(k * k - 1) / (2 * B0)) for k in group.dimensions])
        for name, density in (("Wilson", wilson), ("heat", heat)):
            ratio5 = inverse_width(group.power_then_convolve(density, 8)[1]) / B0
            losses = []
            last = B0
            for _ in range(8):
                blocked = group.power_then_convolve(density, 4)
                width = inverse_width(blocked[1])
                losses.append(last - width)
                last = width
                density = group.reconstruct(blocked)
            chosen = " ".join(f"{losses[i]:11.7f}" for i in (0, 1, 3, 7))
            print(f"{beta:3d} {name:6s} {B0:10.6f} {chosen} {ratio5:11.7f}")


def circle_sample(B, points=512):
    theta = [(i + 0.5) * pi / points for i in range(points)]
    values = [fsum(exp(-B * (t + 2 * pi * j) ** 2 / 2) for j in (-1, 0, 1)) for t in theta]

    def coordinate(power, copies):
        weight = [v ** power for v in values]
        c = fsum(w * cos(t) for w, t in zip(weight, theta)) / fsum(weight)
        return -0.5 / (copies * log(c))

    print(f"U1 B={B}, loss={coordinate(1, 1) - coordinate(4, 4):.3e}")


if __name__ == "__main__":
    print(f"calibrated loss per doubling {11 * log(2) / (3 * pi ** 2):.9f}")
    su2_samples(256, 144)
    su2_samples(384, 216)
    circle_sample(128)
    print(f"identical disconnected copies, defect increment at either size {15 * log(2):.9f}")
