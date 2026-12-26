"""Compare entire irreducible bridge matrices, then check the rational witnesses.

Input is the all-bridges output of halves.cpp. The comparison file supplies
only an independent cross-check. All certificates use the recounted matrices.
"""
import argparse
from fractions import Fraction
from pathlib import Path


def read_bridges(path):
    rows = {}
    for line in path.read_text().splitlines():
        a, b, *coeffs = map(int, line.split())
        assert (a, b) not in rows
        rows[a, b] = coeffs
    types = sorted({a for a, _ in rows})
    assert len(types) == 32 and set(rows) == {(a, b) for a in types for b in types}
    degree = len(next(iter(rows.values())))
    assert all(len(v) == degree for v in rows.values())
    return types, [None] + [[[rows[a, b][n] for b in types] for a in types]
                            for n in range(degree)]


def invert(types, bridges):
    primitive = [None]
    for n in range(1, len(bridges)):
        mat = [row[:] for row in bridges[n]]
        for j in range(1, n):
            for a, row in enumerate(primitive[j]):
                for c, count in enumerate(row):
                    if count:
                        for b, completions in enumerate(bridges[n-j][c]):
                            mat[a][b] -= count * completions
        assert all(x >= 0 for row in mat for x in row)
        primitive.append(mat)
    return primitive


def compare(path, types, primitive):
    other = {}
    for line in path.read_text().splitlines():
        fields = line.split()
        if fields[0] == 'type':
            a = int(fields[1])
        if fields[0] == 'lambda':
            b = int(fields[1])
            other[a, b] = list(map(int, fields[2:]))
    differences = [(n,a,b,mat[i][j],other.get((a,b),[0]*16)[n-1])
                   for n,mat in enumerate(primitive[1:17],1)
                   for i,a in enumerate(types) for j,b in enumerate(types)
                   if mat[i][j] != other.get((a,b),[0]*16)[n-1]]
    assert not differences, differences[:3]
    print('All', 32*32*min(16,len(primitive)-1), 'irreducible coefficients agree.')


def evaluate(mats, x):
    n = len(mats)-1
    d = x.denominator**n
    weights = [x.numerator**j * x.denominator**(n-j) for j in range(1,n+1)]
    return [[sum(w*m[i][j] for w,m in zip(weights,mats[1:])) for j in range(32)]
            for i in range(32)], d


def connectivity(m):
    distances=[]
    for a in range(32):
        seen={a}
        step=0
        while len(seen)<32:
            new=seen | {j for i in seen for j,x in enumerate(m[i]) if x>0}
            assert new!=seen
            seen=new
            step+=1
        distances.append(step)
    return max(distances)


def orbit(a):
    # Axis 0, transverse axes 1 or 2, transverse axis 3.
    return (0,1,1,2)[a%4]


def residuals(m,d,types,v):
    vector=[v[orbit(a)] for a in types]
    return [sum(x*y for x,y in zip(row,vector))-d*z for row,z in zip(m,vector)]


if __name__ == '__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('counts',type=Path)
    cli.add_argument('comparison',type=Path)
    args=cli.parse_args()
    types, bridges=read_bridges(args.counts)
    mats=invert(types,bridges)
    compare(args.comparison,types,mats)
    # From the two upper-end faces at the root: two ascents, then four
    # possible level moves from each first endpoint. These are irreducible.
    assert sum(mats[1][0]) == 2 and sum(mats[2][0]) == 8
    assert sum(bridges[2][0]) == 10
    short,_ = evaluate(mats[:3],Fraction(1))
    print('Length 1 and 2 irreducibles have directed diameter',connectivity(short))
    cases = [(9,Fraction(6,25),(100,42,62),1),
             (16,Fraction(22461,100000),(1000000,416612,634502),1),
             (16,Fraction(5000,22261),(1000000,416612,634502),-1),
             (17,Fraction(5000,22261),(1000000,416612,634502),1)]
    for n,x,v,sign in cases:
        if n>=len(mats):
            continue
        m,d=evaluate(mats[:n+1],x)
        rr=residuals(m,d,types,v)
        assert min(sign*y for y in rr)>0
        print('N',n,'x',x,'v',v,'diameter',connectivity(m),'residual sign',sign)
        for g in range(3):
            residual = {y for a,y in zip(types,rr) if orbit(a)==g}
            assert len(residual)==1
            print('class',g,'cleared residual',next(iter(residual)))
    # Bessel GL4 with a positive tail, including the stronger bracket at one.
    assert Fraction(5586000,24866761)>Fraction(22461,100000)
    assert Fraction(496,2065)/Fraction(22461,100000)>Fraction(10693,10000)
