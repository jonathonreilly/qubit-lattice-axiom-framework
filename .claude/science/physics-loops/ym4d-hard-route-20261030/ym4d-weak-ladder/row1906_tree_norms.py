"""Bound the ternary tree return and internal curl lifts with integer stencils."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import factorial

from row1906_charged_rows import CELL, DEN, ZERO, limits, shift
from row1906_stencil import sqrt_up


def coordinates(word):
    point = ZERO
    for step in word:
        point = shift(point, abs(step)-1, 1 if step > 0 else -1)
    return point


def signed_edges(word):
    row, point = Counter(), ZERO
    for step in word:
        axis, sign = abs(step)-1, 1 if step > 0 else -1
        after = shift(point, axis, sign)
        row[point if sign > 0 else after, axis] += sign
        point = after
    return row


def canonical(point):
    return tuple((j+1)*point[j] for j in reversed(range(4)) if point[j])


def curls(word):
    """Swap to descending axis order and check the boundary of every result."""
    result = Counter()
    ordered = list(word)
    for end in reversed(range(1, len(word))):
        for i in range(end):
            first, second = ordered[i:i+2]
            if abs(first) >= abs(second):
                continue
            a, b = abs(first)-1, abs(second)-1
            origin = coordinates(ordered[:i])
            if first < 0:
                origin = shift(origin, a, -1)
            if second < 0:
                origin = shift(origin, b, -1)
            result[origin, a, b] += 1 if first*second > 0 else -1
            ordered[i:i+2] = second, first
    difference = signed_edges(word)
    difference.subtract(signed_edges(ordered))
    for (x, a, b), weight in result.items():
        difference[x,a] -= weight
        difference[shift(x,a,1),b] -= weight
        difference[shift(x,b,1),a] += weight
        difference[x,b] += weight
    if any(difference.values()):
        raise ArithmeticError('the sorted path has the wrong curl boundary')
    return result


def positive_bound(rows):
    """A positive-vector row test for the square of a rectangular majorant."""
    rows = [{k:abs(v) for k,v in row.items() if v} for row in rows]
    weights = {k:1 for row in rows for k in row}
    bound = None
    for _ in range(22):
        limits()
        normal = Counter()
        for row in rows:
            total = sum(v*weights[k] for k,v in row.items())
            for k,v in row.items():
                normal[k] += v*total
        estimate = max(F(normal[k],v) for k,v in weights.items())
        bound = estimate if bound is None else min(bound,estimate)
        weights = dict(normal)
    return sqrt_up(bound)


def paths():
    sigma_edges, sigma_curls = Counter(), Counter()
    tree, internal = {}, []
    for x in CELL:
        word = canonical(x)
        tree[x] = signed_edges(word)
        for mu in range(4):
            if x[mu] < 1:
                internal.append(curls((*word,mu+1)))
        weight = 24//factorial(len(word))
        for order in permutations(word):
            for key,v in signed_edges(order).items():
                sigma_edges[key] += weight*v
            for key,v in curls(order).items():
                sigma_curls[key] += weight*v
    if sum(any(row.values()) for row in internal) != 136:
        raise ArithmeticError('wrong number of free internal rows')
    return tree, internal, sigma_edges, sigma_curls


def middle_norm(axis, tree, sigma, radius):
    rows = []
    for x in CELL:
        for mu in range(4):
            face = x[mu] == 1
            target = shift(x, mu, -2 if face else 1)
            local = Counter({(x,mu):DEN})
            translated = Counter()
            for k,v in tree[x].items():
                local[k] += DEN*v
            target_row = translated if face else local
            for k,v in tree[target].items():
                target_row[k] -= DEN*v
            if face:
                for k,v in sigma.items():
                    local[k] -= v
                    translated[k] += v
            # Real transverse phases have modulus one.
            scale = radius.denominator
            factor = radius.numerator if mu == axis else scale
            rows.append({k:scale*abs(local[k])+factor*abs(translated[k])
                         for k in local.keys() | translated.keys() if k[1] != axis})
    return positive_bound(rows)/(radius.denominator*DEN)


def main():
    limits()
    tree, internal, sigma, sigma_curls = paths()
    r = positive_bound(internal)
    s = sqrt_up(F(sum(v*v for v in sigma_curls.values()), DEN**2))
    print('internal curl operator <=',r,'internal path curl functional <=',s,flush=True)
    for radius, cap in ((F(7,2),F(241,10)),(F(17,4),F(263,10))):
        u = [middle_norm(axis,tree,sigma,radius) for axis in range(4)]
        print('axial middle tree operator at',radius,'upper bounds',*u,flush=True)
        if max(u) >= cap:
            raise ArithmeticError('axial tree budget exceeded')
    fluct = 1+F(49,20)*r
    face_mean = F(71,50)*r+4*F(26,5)*s
    inverse = sqrt_up(r*r+fluct**2+face_mean**2)
    real_lift = sqrt_up((F(26,5)+12*inverse)**2+144**2)
    print('curl-to-field, real lift upper bounds',inverse,real_lift,flush=True)
    if inverse >= F(1312,100) or real_lift >= 218:
        raise ArithmeticError('real lift budget exceeded')
    limits()


if __name__ == '__main__':
    main()
