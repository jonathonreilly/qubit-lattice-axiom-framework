"""FW43 deterministic checks. No Wilson expectation or limiting claim."""
from fractions import Fraction as F
from collections import Counter
from math import comb, log, exp, ceil

def area(rect, lo, hi, base, top):
    # Directed boundary of a raise, top in forward direction.
    for j in range(lo, hi):
        rect[(0,j,top)] += 1
        rect[(0,j,base)] -= 1
    for y in range(base,top):
        rect[(1,lo,y)] += 1
        rect[(1,hi,y)] -= 1

def row(length):
    widths = [min(j+1, length-j) for j in range(length)]
    breaks = sorted({F(a,d) for d in widths for a in range(d+1)})
    use = Counter()
    for x,y in zip(breaks,breaks[1:]):
        heights = [int(x*d) for d in widths]
        assert heights[0] == heights[-1] == 0
        path, chain = Counter(), Counter()
        for j,t in enumerate(heights):
            path[0,j,t] = 1
            if j:
                r = heights[j-1]
                assert abs(t-r)<=1
                if r != t: path[1,j,min(t,r)] = t-r
        for e in path:
            use[e] += y-x
            assert e[0] == 0 or 0 < e[1] < length
        def lift(a,b,c):
            d = min(heights[a:b])
            assert d >= c
            area(chain, a,b,c,d)
            if b-a>1:
                mid=(a+b)//2
                lift(a,mid,d)
                lift(mid,b,d)
        lift(0,length,0)
        for j in range(length): chain[0,j,0]+=1
        assert +(chain-path)==+(path-chain)==Counter()
    expected = sum(r*r for r in use.values())
    bound = sum(F(1,d) for d in widths)
    bound += sum(F(1,min(a,b)) for a,b in zip(widths,widths[1:]))
    assert expected <= bound
    if length in (5,16,31,64):
        print("length, paths, squared usage, bound",length,len(breaks)-1,
              f"{float(expected):.7f}",f"{float(bound):.7f}")

for length in list(range(1,35))+[64]:
    row(length)
for p in (1,2,3,8,16,32):
    for i in range(101):
        x = F(i,100)
        d = 1-x*x
        u = x*sum(F(comb(2*j,j),4**j)*d**j for j in range(p))
        assert 0 <= 1-u <= d**p
print("exact radial checks",606)
for i in (1,2,3,5,20):
    epsilon = F(i,50)
    b = F(1,2)-epsilon/2
    n = F(3,2)-epsilon
    p = 1+int(3/epsilon)
    assert n-b-1 == -epsilon/2 and n+b-2 == -3*epsilon/2
    assert n-b+(2*b-1)*p < 0 and n-1 > 0
print("power balances passed")
# Mixture of an exponentially inconspicuous slow mode and a fixed-energy bit.
# Stable log odds for exact spectral ratios after large waiting times.
for L in (8,64,512):
    phi=1/L**2
    def ratio(wait):
        odds=exp(min(700,-L+wait*(1-phi)))
        return (exp(-1)+odds*exp(-phi))/(1+odds)
    assert ratio(0) < 0.37 < ratio(2*L) <= exp(-phi)+1e-14
    print("side, initial, late, pure slow",L,f"{ratio(0):.9f}",f"{ratio(2*L):.9f}",f"{exp(-phi):.9f}")
