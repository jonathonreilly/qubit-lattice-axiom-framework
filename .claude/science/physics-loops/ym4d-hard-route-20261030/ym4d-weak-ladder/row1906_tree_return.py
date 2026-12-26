"""Test the two tree returns against the raw path rows on rational Bloch contours."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import factorial, prod

from row1906_charged_rows import CELL, DEN, ZERO, limits, origin_row, shift


@lru_cache(maxsize=None)
def cell(side):
    return tuple(product(range(-(side//2), side//2+1), repeat=4))


@lru_cache(maxsize=None)
def wrapped(point, side):
    t = tuple((x+side//2) % side-side//2 for x in point)
    return t, tuple((x-y)//side for x,y in zip(point,t))


def at(field, point, mu, side, twist):
    t, offset = wrapped(point,side)
    value = field[t,mu]
    if any(offset):
        value *= prod(z**w for z,w in zip(twist,offset) if w)
    return value


def path(field, steps, side, twist):
    x, answer = ZERO, 0
    for signed in steps:
        mu = abs(signed)-1
        sign = 1 if signed > 0 else -1
        y = shift(x,mu,sign)
        answer += sign*at(field,x if sign>0 else y,mu,side,twist)
        x = y
    return answer


def on_tree(field, side, twist):
    potential = {}
    for x in cell(side):
        steps = ((mu+1)*(1 if x[mu]>0 else -1) for mu in reversed(range(4))
                 for _ in range(abs(x[mu])))
        potential[x,0] = path(field,steps,side,twist)
    return {(x,mu):field[x,mu]-at(potential,shift(x,mu,1),0,side,twist)+potential[x,0]
            for x in cell(side) for mu in range(4)}


def face_added(field, side, twist, value):
    return {(x,mu):a+(twist[mu]-1)*value if x[mu]==side//2 else a
            for (x,mu),a in field.items()}


def blocked(field, side, twist, straight):
    weights = {}
    for mu in range(4):
        if straight:
            rows = {}
            for x in CELL:
                for h in range(3):
                    key = (shift(x,mu,h),mu)
                    rows[key] = rows.get(key,0)+24
            weights[mu] = rows
        else:
            weights[mu] = {e:c[0] for e,c in origin_row(mu,1).items() if c[0]}
    result = {}
    for y in cell(side//3):
        limits()
        for mu in range(4):
            terms = (v*at(field,tuple(3*s+t for s,t in zip(y,x)),nu,side,twist)
                     for (x,nu),v in weights[mu].items())
            result[y,mu] = F(sum(terms),DEN)
    return result


def sigma(field, twist):
    result = 0
    for x in CELL:
        steps = tuple((mu+1)*a for mu,a in enumerate(x) if a)
        result += (24//factorial(len(steps)))*sum(path(field,word,3,twist)
                                                   for word in permutations(steps))
    return F(result,DEN)


def main():
    for axis,z in ((0,F(7,2)),(2,F(2,7))):
        limits()
        twist = tuple(z if j==axis else F(-1 if j in (1,3) else 1) for j in range(4))
        h = {(x,mu):0 if mu==axis else
             (17*(mu+1)+sum((3,7,11,19)[j]*x[j] for j in range(4))+5*x[0]*x[3])%41-20
             for x in cell(9) for mu in range(4)}
        si = blocked(h,9,twist,True)
        raw9 = blocked(blocked(h,9,twist,False),3,twist,False)
        # The straight axial row is zero, so the actual raw nine-block fixes
        # this scalar without the internal-path composition identity under test.
        sigma9 = -raw9[ZERO,axis]/(z-1)
        fine = face_added(on_tree(h,9,twist),9,twist,sigma9)
        left = on_tree(blocked(fine,9,twist,False),3,twist)
        right = face_added(on_tree(si,3,twist),3,twist,sigma(si,twist))
        if left != right or not any(left.values()):
            raise ArithmeticError('fine and middle tree returns disagree')
        print('axis',axis,'Bloch factor',z,'raw nested root potential',sigma9,
              'exactly matching middle bonds',len(left),flush=True)
    limits()


if __name__ == '__main__':
    main()
