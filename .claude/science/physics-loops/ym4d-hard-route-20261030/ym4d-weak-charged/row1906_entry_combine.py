"""Combine the checked charged entry stencil with the independent neutral integral."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

from row1906_stencil import SCALE, archived_grid, c_interval, limits, outward


def main():
    limits()
    parser = argparse.ArgumentParser(description=__doc__)
    archived = Path(__file__).resolve().parents[1]/'ym4d-weak-ladder/row1906-neutral48.tsv'
    parser.add_argument('--neutral-table',type=Path,default=archived)
    table = parser.parse_args().neutral_table
    raw = table.read_bytes()
    # A fresh dynamic-library build can change the producer field. Bind all
    # weighted endpoints and node coordinates independently of that header.
    _, separator, data = raw.partition(b'\n')
    if not separator or sha256(data).hexdigest() != '479e4e60b359dc75ea0a46fd5f91d4b9e3f551a9c437df363f5749ae052ac29f':
        raise ValueError('unexpected 48-point neutral endpoint records')
    lines = raw.splitlines()
    if len(lines) != 17551 or b'size=48 scale=4398046511104' not in lines[0]:
        raise ValueError('unexpected neutral rule')
    low = high = 0
    for row in lines[1:]:
        fields = tuple(map(int,row.split()))
        if len(fields) != 8 or fields[6] > fields[7]:
            raise ValueError('bad neutral row')
        low += fields[6]
        high += fields[7]
    div = 24**4*2**42
    ntail = F(8*2**28,1)/(F(7,2)**48-1)
    nl, nh = F(low,div)-ntail, F(high,div)+ntail
    cl, ch, _, _ = archived_grid()
    centre = (cl+ch)/2
    radius = F(15891,20000)*(ch-cl)/2 + F(1,SCALE) + F(297,5*10**9)
    lo, hi = centre-radius+nl, centre+radius+nh
    c_lo, c_hi = c_interval()
    margin1 = lo-c_hi-F(100,243)+F(1,16)
    margin2 = c_lo+F(100,243)+F(1,16)-hi
    for name, a, b in (('charged entry',centre-radius,centre+radius),
                       ('neutral entry',nl,nh),('combined bare entry',lo,hi)):
        print(name,'outward billionths',int(10**9*outward(a,10**9,True)),
              int(10**9*outward(b,10**9,False)))
    print('entry margins downward in billionths',
          int(10**9*outward(margin1,10**9,True)),int(10**9*outward(margin2,10**9,True)))
    print('sufficient full B2 window after subtracting c, inward billionths',
          int(10**9*outward(hi-F(1,16),10**9,False)),
          int(10**9*outward(lo+F(1,16),10**9,True)))
    if min(margin1,margin2) <= 0:
        raise ArithmeticError('combined bare entry does not fit the window')
    limits()


if __name__ == '__main__':
    main()
