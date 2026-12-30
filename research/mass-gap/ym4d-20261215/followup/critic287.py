"""PS287, exhaustive small chain diagnostics. No Wilson simulation."""
from itertools import product
from math import atan2, cos, exp, pi, sin, sqrt

def close(x, y):
    assert abs(x-y) <= 2e-11 * max(1., abs(x), abs(y)), (x, y)

def mv(A, v):
    return [sum(x*y for x, y in zip(row, v)) for row in A]

def dot(x, y):
    return sum(a*b for a, b in zip(x, y))

rho, M = .5, 5
I = range(3)
features = [(1/sqrt(3), i/sqrt(2)) for i in (-1, 0, 1)]
P = [[f[0]*g[0]+rho*f[1]*g[1] for g in features] for f in features]
w = [sqrt(dot(x,x)) for x in features]
angles = [atan2(y,x) for x,y in features]
cuts = sorted({0., 2*pi} | {(a+t*pi/2) % (2*pi) for a in angles for t in (-1,1)})
paths = []
maximal = 0.
for path in product(I, repeat=M+1):
    p = 1.
    for i, j in zip(path, path[1:]):
        p *= P[i][j]
    paths.append((path, p))
    b = [sqrt(3)*features[i][1] for i in path]
    h = [x/(1+rho) for x in b]
    forward = backward = 0.
    for i in range(M):
        forward += h[i+1] - rho*h[i]
        backward += h[i] - rho*h[i+1]
        close(forward-backward, b[i+1]-b[0])
    maximal += p/3 * max((x-b[0])**2 for x in b)
assert maximal <= 25*M*(1-rho)
lost = retained = exits = clip = 0.
for left, right in zip(cuts,cuts[1:]):
    prob = (right-left)/(2*pi)
    angle = (right+left)/2
    plus = [x*cos(angle)+y*sin(angle)>0 for x,y in features]
    sizes = [sum(w[i]**2 for i in I if plus[i]==s) for s in (False,True)]
    lost += prob*sum(p*w[path[0]]*w[path[-1]] for path,p in paths
                     if len({plus[i] for i in path})>1)
    if sizes[0]*sizes[1]<.125:
        continue
    retained += prob
    for s in (False, True):
        v = [w[i]/sqrt(sizes[s]) if plus[i]==s else 0. for i in I]
        full = killed = v
        for _ in range(M):
            full = mv(P, full)
            killed = [x if plus[i]==s else 0. for i,x in enumerate(mv(P,killed))]
        q = dot(v,full)
        survival = 0.
        for path,p in paths:
            weight = p*v[path[0]]*v[path[-1]]
            if not weight:
                continue
            safe = 1.
            for j in (2,4):
                x,y = path[j-1], path[j+1]
                vals = [P[x][k]*P[k][y] for k in I]
                safe *= sum(vals[k] for k in I if plus[k]==s)/sum(vals)
            if all(plus[path[j]]==s for j in (1,3)):
                survival += weight*safe
        close(survival,dot(v,killed))
        exits += prob*.5*(1-survival/q)
        clip += prob*.5*sum(z*max(0.,z-z1) for z,z1 in zip(v,killed))
assert retained >= .2
assert exits <= clip+1e-12
assert clip >= retained*(1-rho**M)/2-1e-12
direct = sum(p*w[x[0]]*w[x[-1]]*(max(angles[j] for j in x)-min(angles[j] for j in x))/pi
             for x,p in paths)
close(direct,lost)
endpoint_only = sum(p*w[x[0]]*w[x[-1]]*abs(angles[x[0]]-angles[x[-1]])/pi for x,p in paths)
assert lost > endpoint_only+.01  # dropping interior exits changes this example
print("retention, path loss, endpoint-only mass, normalized exits",retained,lost,endpoint_only,exits/retained)
for scale in (100, 10000):
    for g in (1.,1./scale):
        rho = exp(-g/scale)
        stationary = (1.-1./scale,1./scale)
        P = [[(1.-rho)*p+rho*(i==j) for j,p in enumerate(stationary)] for i in range(2)]
        v = [1.,0.]
        for _ in range(scale):
            v = mv(P,v)
        close(v[0],rho**scale+(1-rho**scale)*stationary[0])
        stayed = [P[i][i]**scale for i in range(2)]
        bridge = [stayed[i]/(rho**scale+(1-rho**scale)*p) for i,p in enumerate(stationary)]
        print("mesh, energy, killed loss, normalized bridge exits",scale,g,1-sum(stayed)/2,1-sum(bridge)/2)
        if g==1.:
            assert 1-sum(stayed)/2>.3 and 1-sum(bridge)/2<.01
        else:
            assert 1-sum(stayed)/2<1./scale
