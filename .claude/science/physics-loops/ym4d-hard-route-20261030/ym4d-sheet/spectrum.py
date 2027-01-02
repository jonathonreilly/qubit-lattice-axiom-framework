"""Exact side-six Fourier traces for the proposed sharpening of the rooted prices."""
from fractions import Fraction
from itertools import product

from price import bessel_ratio, ceiling, exponential, KAPPA, optimum, prices


def advance(vector, axes, e, f):
    image = []
    for i in range(4):
        a, b = i ^ 1, i ^ 2
        diag = (e, f, f, e)[i] * axes[i ^ 3]
        flux = e*f if i in (1,3) else 1
        image.extend((diag*vector[2*i+1] + 2*vector[2*a] + axes[a]*vector[2*a+1],
                      diag*vector[2*i] + flux*(axes[b]*vector[2*b] + 2*vector[2*b+1])))
    return image


def trace_terms(axes, e, f, size):
    traces = [0]*size
    for column in range(8):
        unit = [int(j == column) for j in range(8)]
        previous = [2*n for n in unit]
        v = advance(advance(unit,axes,e,f),axes,e,f)
        current = [a-10*b for a,b in zip(v,unit)]
        traces[0] += previous[column]
        for i in range(1,size):
            traces[i] += current[column]
            v = advance(advance(current,axes,e,f),axes,e,f)
            previous, current = current, [a-10*b-25*c for a,b,c in zip(v,current,previous)]
    return traces


def reference_counts(size):
    totals = [0]*size
    for axes in product((2,1), repeat=4):
        multiplicity = 4*2**axes.count(1)
        for e,f in product((1,-1), repeat=2):
            trace = trace_terms(axes,e,f,size)
            totals = [a+multiplicity*b for a,b in zip(totals,trace)]
    assert all(v % 10368 == 0 for v in totals)
    return tuple(4+v//10368 for v in totals)


if __name__ == "__main__":
    cut = 28
    caps = reference_counts(cut)
    assert caps[:5] == (6,0,4,170,1428)
    lo,hi,pl,pr,f,g,blo,bhi = optimum(cut,caps)
    x = Fraction(196956,10**6)
    p0 = Fraction(ceiling((prices(x,cut,caps)[4]+x**14)*10**9)+1,10**9)
    print("side-six C through 14",caps[1:8])
    print("cut, derivative bracket in ten-billionths, beta bracket in millionths",cut,lo,hi,blo,bhi)
    print("fugacity bracket in trillionths",int(f*10**12),ceiling(g*10**12))
    print("fixed x and price",x,p0)
    print("fixed allowed fugacity lower in trillionths",int(x*exponential(KAPPA*p0,5)*10**12))
    print("bare fugacity upper in trillionths",ceiling(bessel_ratio(Fraction(blo,10**6))[1]*10**12))
