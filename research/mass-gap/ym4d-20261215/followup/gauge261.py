"""SG261. Check the projection cancellation and summable charges."""
from collections import Counter
from math import isclose
import numpy as np

def rectangle(r, n=12):
    # Compare scalar potential on the perimeter to the full projection.
    surface = np.zeros((n,n,n,n))
    surface[:r,:r,0,0] = 1
    freq = np.exp(2j*np.pi*np.arange(n)/n)-1
    a = abs(freq)**2
    lap = sum(a.reshape((1,)*k+(n,)+(1,)*(3-k)) for k in range(4))
    lap[0,0,0,0] = np.inf
    spectrum = abs(np.fft.fftn(surface))**2
    projected = np.mean(spectrum * (a[:,None,None,None]+a[None,:,None,None])/lap)
    sides = Counter()
    for i in range(r):
        for j in range(r):
            sides[0,i,j] += 1
            sides[1,i+1,j] += 1
            sides[0,i,j+1] -= 1
            sides[1,i,j] -= 1
    edges = [(k,x,y,v) for (k,x,y),v in sides.items() if v]
    assert len(edges) == 4*r
    green = np.fft.ifftn(1/lap).real
    energy = sum(v*w*green[x-i,y-j,0,0] for k,x,y,v in edges
                 for h,i,j,w in edges if k==h)
    assert isclose(energy,projected,rel_tol=1e-12)
    if r>1:
        assert abs(energy-r*r*2*(green[0,0,0,0]-green[1,0,0,0])*2)>1e-5

for r in range(1,6):
    rectangle(r)
# Dropping the power gain makes the stopped sum divergent.
for j in range(160,1024):
    a = ((j+2)/(j+1))**4
    assert a*2**(-1/8)<.95 and a>1
assert sum(1/(2*(j+1)**2) for j in range(1024))+1/2048 < 1
print("SG261: boundary energy, diagonal failure and scale tails passed")
