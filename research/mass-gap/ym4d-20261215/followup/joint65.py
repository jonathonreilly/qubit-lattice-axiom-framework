"""JT65. Exponents of beta and log(2 beta), no extrapolation of constants."""

from fractions import Fraction as F


def product(*items):
    return tuple(sum(column) for column in zip(*items))


def power(item, exponent):
    return tuple(x*exponent for x in item)


def show(name, item):
    print(name, "beta", str(item[0]), "log", str(item[1]))


beta = (F(1), F(0))
logarithm = (F(0), F(1))
side = product(beta, power(logarithm, 5))
tile = product(power(beta, F(1, 4)), power(logarithm, F(1, 2)))
error = product(tile, power(beta, -F(1, 2)))
scale = power(error, -F(1, 4))
unit = power(beta, 0)
for name, value in (("tile", tile), ("error", error), ("scale", scale)):
    show(name, value)


def tangent(s):
    return product(logarithm, power(product(logarithm, power(s, -1)), F(1, 2)))


strip_target = power(tile, -2)
assert tangent(side) == strip_target and power(beta, -2) < strip_target
assert tangent(product(side, power(logarithm, -1))) > strip_target
show("fourth moment target", strip_target)
show("tangent at shorter side", tangent(product(side, power(logarithm, -1))))
assert product(power(tile, 4), strip_target) == power(tile, 2)
assert product(logarithm, tile, power(side, -1)) < error
assert product(logarithm, power(tile, -1)) == error
assert product(power(scale, 4), error) == unit
assert product(power(scale, 6), tile, power(beta, -1)) < unit
print("radial, tangent, fringe, time-density and path balances passed")
