"""SW101. Exact finite order and interpolation checks, standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from collections import defaultdict

def sign_check():
    # p = tanh J in the proof. Boundary signs fixed at +1.
    for n in range(2, 6):
        p = [Q((-1)**(i//2) * (i+1), (i+3)) for i in range(2*n+1)]
        marginal = defaultdict(int)
        for row in product([-1, 1], repeat=2*n):
            v = (1,)+row+(1,)
            marginal[v[n], v[n+1]] += prod(1+a*b*j for a,b,j in zip(v, v[1:], p))
        a, c = prod(p[:n]), prod(p[n+1:])
        for x, y in marginal:
            assert marginal[x,y] == 2**(2*n-2)*(1+p[n]*x*y)*(1+a*x)*(1+c*y)
        tv = sum(abs(t-marginal[-x,-y]) for (x,y),t in marginal.items())/(2*sum(marginal.values()))
        assert tv <= 4*(abs(a)+abs(c))
    print("fixed exterior, both central signs, two arms: exact for widths 2 through 5")

# Signed units 1,i,j,k represented by +/- 1,2,3,4.
def mult(a,b):
    x, y = abs(a)-1, abs(b)-1
    val = [[1,2,3,4],[2,-1,4,-3],[3,-4,-1,2],[4,3,-2,-1]][x][y]
    return val if a*b>0 else -val

def inv(a):
    return a if abs(a)==1 else -a

def move(x,j,h):
    y = list(x)
    y[j] += h
    return tuple(y)

def interpolate(b, version, r):
    def step(x,j):
        wall = any(x[k] in (0,b) for k in range(3) if k!=j)
        return 1+(sum((k+1)*q for k,q in enumerate(x))+j+(0 if wall else version))%4
    def path(x,y):
        t = 1
        for j in range(3):
            while x[j]!=y[j]:
                h = 1 if x[j]<y[j] else -1
                z = move(x,j,h)
                t = mult(t, step(x,j) if h>0 else inv(step(z,j)))
                x = z
        return t
    def mesh(h):
        return product(range(0,b+1,h), repeat=3)
    f = {}
    for x in mesh(r):
        # Use the paths from the origin in a fixed coordinate tree.
        u = inv(path((0,0,0), x)) if r==b else 1
        f[x] = {(0 if r==b else x,abs(u)): Q(1 if u>0 else -1)}
    while r>1:
        r //= 2
        for x in mesh(r):
            if x in f:
                continue
            choices = [[z-r,z+r] if z%(2*r) else [z] for z in x]
            corners = list(product(*choices))
            out = defaultdict(Q)
            for y in corners:
                t = path(x,y)
                for (index,unit), weight in f[y].items():
                    v = mult(t,unit)
                    out[index,abs(v)] += weight*(1 if v>0 else -1)/len(corners)
            f[x] = {k:v for k,v in out.items() if v}
    return f

if __name__ == "__main__":
    sign_check()
    for b in (2,4,8):
        changes = 0
        for r in [1<<k for k in range(b.bit_length())]:
            a,c = [interpolate(b,j,r) for j in [0,1]]
            for x in a:
                if any(i in (0,b) for i in x):
                    assert a[x]==c[x]
                else:
                    changes += int(a[x]!=c[x])
                assert sum(v*v for v in a[x].values())<=1
        assert changes>0
        print("side", b, "boundary fields agree at all starts, interior changes", changes)
