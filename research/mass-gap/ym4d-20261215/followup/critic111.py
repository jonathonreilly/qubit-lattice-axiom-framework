"""Exact finite controls for CR111. Python standard library. No Wilson sampling."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import prod


def spectral():
    count = 0
    for tail in combinations_with_replacement(range(11), 5):
        x = [F(1)] + [F(k, 10) for k in reversed(tail)]
        y, z = x[1:3]
        total = sum(x)
        tau = sum(x[2:])
        purity = sum(u*u for u in x) / total**2
        prefixes = [sum(u*u for u in x[:j])/sum(x[:j])**2 for j in range(1,7)]
        assert all(a >= b for a,b in zip(prefixes, prefixes[1:]))
        assert purity <= 1/total
        assert purity-F(1,3) <= F(2,3)*((1-z)/(1+2*z))**2
        assert purity-F(1,2) <= (1-y)**2/(2*(1+y)**2)
        epsilon = max(0, F(1,2)-purity)
        assert tau**2+2*(1+y-z)*tau <= (1-y)**2+2*epsilon*total**2
        for power in (2,7):
            omitted = sum(u**power for u in x[2:])
            assert omitted <= tau*z**(power-1) <= tau**power
        count += 1
    print("exact ordered spectra:", count)
    for n in (8,64,512,4096):
        # r2^b=r1^b=1-1/n, s/b=n. Then U at t=s is bounded below.
        y = 1-F(1,n)
        purity = (1+2*y*y)/(1+2*y)**2
        assert purity-F(1,3) == F(2,3)*((1-y)/(1+2*y))**2
        assert y**n >= F(1,4)
        print("s/b=%d   (s/b)^2 (P-1/3)=%.8f   r2^s=%.8f" %
              (n, float(n*n*(purity-F(1,3))), float(y**n)))
    # When the two-weight row is tested, adding a third weight can defeat
    # P >= 1/2 even for a trace excess smaller than the first-order splitting.
    x = (F(1),F(99,100),F(1,100))
    assert sum(x)==2 and sum(u*u for u in x)/sum(x)**2 < F(1,2)


def sheet(width, height, cell, marked=True):
    """Z on one periodic Ising sheet. Contract the long direction one spin at a time."""
    n = 1 << width
    inside = []
    for row in range(n):
        bits = [(row>>i)&1 for i in range(width)]
        equal = sum(bits[i] == bits[i-1] for i in range(width))
        penalized = sum(bit and i%cell != 0 for i,bit in enumerate(bits))
        inside.append((equal,penalized))
    # Each bond pays 2 for equal spins, 1 otherwise. Vertex factor is 2,
    # reduced to 1 for a selected spin in the strict interior of each cell.
    result = 0
    for start in range(n):
        a = [0]*n
        a[start] = 1
        for t in range(height):
            mask = int(marked and t%cell != 0)
            a = [u << (width+same-mask*pen) for u,(same,pen) in zip(a,inside)]
            for i in range(width):
                d = 1 << i
                for base in range(0,n,2*d):
                    for lo in range(base,base+d):
                        hi = lo+d
                        left,right = a[lo],a[hi]
                        a[lo],a[hi] = 2*left+right,left+2*right
        result += a[start]
    return result


def pressures(cell):
    # Six species, one for each pair of axes, on every parallel sheet.
    # All four axes interact, the species are independent.
    z = {}
    for a,b in combinations_with_replacement((1,2,3),2):
        q = sheet(a*cell,b*cell,cell)
        z[a,b] = z[b,a] = q
        if a != b and b*cell <= 6:
            assert sheet(b*cell,a*cell,cell)==q
    # exp(36 cell^2 * pressure) is integral at all the sides used here.
    def weight(sides):
        return prod(z[a,b]**(36//(a*b)) for a,b in combinations(sides,2))
    star = weight([1,2,2,2])
    sides = [3,2,2,2]
    first = weight(sides)
    for j in (1,2,3):
        old = weight(sides)
        sides[j] = 1
        short = weight(sides)
        sides[j] = 3
        new = weight(sides)
        # 1/2 = (1/4)*1 + (3/4)*(1/3) in units of reciprocal cell width.
        assert star >= short >= old >= new
        assert old**4 < short*new**3
        assert old**2 <= star*new
    assert first**8 <= star**7*new
    assert z[3,3] <= sheet(3*cell,3*cell,cell,False)
    print("cell=%d   unequal-side secants=3   marked sheet Z(2L,3L)=%d" %
          (cell,z[2,3]))


if __name__ == "__main__":
    spectral()
    pressures(2)
    pressures(3)
    print("Exact finite controls passed. No Wilson asymptotic tested.")
