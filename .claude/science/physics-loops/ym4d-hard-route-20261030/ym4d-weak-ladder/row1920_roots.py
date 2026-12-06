"""Check the actual midpoint Fourier tables by Gaussian integer powers.

The seed check uses the sign of Re((D+i*a)^(P/2)). The recurrence uses
outward integer division. An optional directory receives pure Init Lean
inputs for this test alone. The path jets and determinant are separate.
"""
import argparse
from hashlib import sha256
from pathlib import Path

from row1906_charged_rows import limits
from row1920_vector import UNIT, phase_table


D = 1 << 112


def gaussian_product(left, right):
    a, b = left
    c, d = right
    return a*c-b*d, a*d+b*c


def power_real(a, n):
    value = (1, 0)
    base = (D, a)
    while n:
        if n % 2:
            value = gaussian_product(value, base)
        n //= 2
        if n:
            base = gaussian_product(base, base)
    return value[0]


def ceiling(num, den):
    return -((-num)//den)


def seed(period):
    lo, hi = 0, 4*D//period
    while hi-lo > 1:
        mid = (lo+hi)//2
        if power_real(mid, period//2) > 0:
            lo = mid
        else:
            hi = mid
    if not (0 <= lo < hi < D and hi*period <= 4*D and
            power_real(lo, period//2) > 0 > power_real(hi, period//2)):
        raise ArithmeticError('no sign bracket for the first quarter turn')
    square = D*D
    return (lo, hi), ((D*(square-hi*hi)//(square+hi*hi),
                       ceiling(D*(square-lo*lo), square+lo*lo)),
                      (2*square*lo//(square+lo*lo),
                       ceiling(2*square*hi, square+hi*hi)))


def interval_product(a, b):
    corners = [x*y for x in a for y in b]
    return min(corners)//D, ceiling(max(corners), D)


def rotate(z, phase):
    ac = interval_product(z[0], phase[0])
    bd = interval_product(z[1], phase[1])
    ad = interval_product(z[0], phase[1])
    bc = interval_product(z[1], phase[0])
    return (ac[0]-bd[1], ac[1]-bd[0]), (ad[0]+bc[0], ad[1]+bc[1])


LEAN = '''import Init

namespace Row1920Root
abbrev I := Int × Int
abbrev Box := I × I
def scale : Int := 2^112
def unit50 : Int := 2^50
def iceil (a b : Int) := -((-a) / b)
def gaussian (x y : I) : I := (x.1*y.1-x.2*y.2, x.1*y.2+x.2*y.1)
def gpow (x : I) : Nat → I
  | 0 => (1, 0)
  | n+1 => gaussian (gpow x n) x
def bracket (p : Nat) (a b : Int) : Bool :=
  decide (2 ≤ p ∧ p % 2 = 0 ∧ 0 ≤ a ∧ a < b ∧ b < scale ∧
    b*(p : Int) ≤ 4*scale ∧
    0 < (gpow (scale,a) (p/2)).1 ∧ (gpow (scale,b) (p/2)).1 < 0)
def phase (a b : Int) : Box :=
  let s := scale*scale
  ((scale*(s-b*b)/(s+b*b), iceil (scale*(s-a*a)) (s+a*a)),
   (2*s*a/(s+a*a), iceil (2*s*b) (s+b*b)))
def imul (a b : I) : I :=
  let p := a.1*b.1
  let q := a.1*b.2
  let r := a.2*b.1
  let s := a.2*b.2
  (min (min p q) (min r s) / scale, iceil (max (max p q) (max r s)) scale)
def rotate (z w : Box) : Box :=
  let ac := imul z.1 w.1
  let bd := imul z.2 w.2
  let ad := imul z.1 w.2
  let bc := imul z.2 w.1
  ((ac.1-bd.2, ac.2-bd.1), (ad.1+bc.1, ad.2+bc.2))
def contains (z : I) (x : Int) : Bool :=
  decide ((x-1)*scale ≤ z.1*unit50 ∧ z.2*unit50 ≤ (x+1)*scale)
def tick (w : Box) (state : Box × Bool) (x : I) : Box × Bool :=
  (rotate state.1 w, state.2 && contains state.1.1 x.1 && contains state.1.2 x.2)
end Row1920Root
'''


def literal(x):
    if isinstance(x, tuple):
        return '('+', '.join(literal(t) for t in x)+')'
    return str(x) if x >= 0 else f'({x})'


def check(period, directory):
    (a, b), phase = seed(period)
    z = ((D, D), (0, 0))
    table = [(int(x), int(y)) for x, y in phase_table(period)]
    digest = sha256()
    max_width = 0
    if directory:
        setting = 'set_option maxRecDepth 20000\nset_option maxHeartbeats 0\n'
        preface = 'import Row1920Root\nopen Row1920Root\n'+setting
        claim = f'theorem rootSeed{period} : bracket {period} {a} {b} = true := by decide\n'
        (directory/f'Seed{period}.lean').write_text(
            preface+claim+f'#print axioms rootSeed{period}\n',encoding='utf-8')
    for start in range(0, period, 64):
        limits()
        first = z
        block = table[start:start+64]
        for x in block:
            for (lo, hi), value in zip(z, x):
                if (value-1)*D > lo*UNIT or hi*UNIT > (value+1)*D:
                    raise ArithmeticError(f'root of period {period} outside the proposed interval')
                max_width = max(max_width, hi-lo)
            digest.update(f'{x[0]} {x[1]}\n'.encode('ascii'))
            z = rotate(z, phase)
        if directory:
            name = f'rootBlock{period}_{start}'
            data = ',\n'.join(literal(v) for v in block)
            theorem = (f'theorem {name} : dataRows.foldl (tick (phase {a} {b})) '
                       f'({literal(first)}, true) = ({literal(z)}, true) := by decide\n')
            (directory/f'Block{period}_{start:04}.lean').write_text(
                preface+'private def dataRows : List I := [\n'+data+'\n]\n'+
                theorem+f'#print axioms {name}\n',encoding='utf-8')
    if not (z[0][0] <= D <= z[0][1] and z[1][0] <= 0 <= z[1][1]):
        raise ArithmeticError('last interval failed to return to the identity')
    print('period',period,'seed bounds',a,b,'max numerator width',max_width,
          'table sha256',digest.hexdigest(),flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sizes',type=int,nargs='+',choices=(36,42),default=[36])
    parser.add_argument('--emit-lean-roots',type=Path)
    args = parser.parse_args()
    if args.emit_lean_roots:
        args.emit_lean_roots.mkdir(parents=True,exist_ok=False)
        (args.emit_lean_roots/'Row1920Root.lean').write_text(LEAN,encoding='utf-8')
    for m in dict.fromkeys(args.sizes):
        for n in (3,9):
            limits()
            check(4*n*m, args.emit_lean_roots)
    limits()


if __name__ == '__main__':
    main()
