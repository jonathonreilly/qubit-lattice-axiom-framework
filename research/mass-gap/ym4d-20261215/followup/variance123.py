"""VR123. Deterministic algebra tests. No Wilson sampling."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import exp, prod

# Exact Bochner certificate 2+k x-Lw/w-k/10 on the sphere.
for k in [Q(j, 4) for j in range(81)]+[Q(10**6)]:
    for x in [Q(j,20) for j in range(-20,21)]:
        a=Q(1,3)-x/6
        logw_prime=-k*a
        w2=k/6+logw_prime**2
        minus=-((1-x*x)*w2+(-3*x+k*(1-x*x))*logw_prime)
        b=2+k*x+minus
        assert b==2+k*x*x/2+(k*k*a*(1-a)-k/6)*(1-x*x)
        assert b>=k/10
# Dropping variation of the exponent fails at the negative pole.
assert 2+100*(-1)-3*Q(1,6)*100*(-1)<0

# Discrete version of weighted path bound; direct pair differences vs path loads.
p=[Q(7,20),Q(1,10),Q(1,10),Q(9,20)]
edges=[(0,1),(0,2),(1,3),(2,3)]
r=[Q(1,8),Q(1,100),Q(1,7)]
w=[Q(2),Q(3),Q(1)]
load=[w[k]*sum(p[i]*p[j]*sum(1/(r[l]*w[l]) for l in range(i,j))
               for i,j in edges if i<=k<j) for k in range(3)]
for f in product((-1,0,1),repeat=4):
    cost=sum(p[i]*p[j]*(f[i]-f[j])**2 for i,j in edges)
    energy=sum(r[i]*(f[i]-f[i+1])**2 for i in range(3))
    assert cost<=max(load)*energy
assert sum(p[i]*p[j] for i,j in edges if i<=1<j)>max(load[::2])*r[1]

# Any binary plaquette with Haar signs has centered product. A fixed
# coordinate misses all redraw cost for the other singleton observables.
states=list(product((-1,1),repeat=4))
def projection(f,x,j):
    return Q(f(x[:j]+(-1,)+x[j+1:])+f(x[:j]+(1,)+x[j+1:]),2)
for S in (set(s) for d in range(1,5) for s in combinations(range(4),d)):
    f=lambda x: prod(x[i] for i in S)
    for j in range(4):
        assert all(projection(f,x,j)==(0 if j in S else f(x)) for x in states)
    if S=={3}:
        assert all(projection(f,x,0)==f(x) for x in states)

# Gaussian scalar variance from full precision and rank-one direction.
for m in (8,16,32,64):
    k=Q(3)
    t=Q(m**6)
    for mass in (0,1):
        for R in (1,8,64):
            precision=k*(Q(mass,m*m)+Q(1,(R*m)**2))
            rate=1-t/(t+precision)
            ratio=(1/rate-1)*k/(t*m*m)
            assert ratio==Q(R**2,1+mass*R**2)
            if mass: assert ratio<=1
            elif R>1: assert ratio>1
# A Gaussian mixture catches the wrong direction of a semiconvexity bound.
def density(x):
    return (exp(-(x-5)**2/2)+exp(-(x+5)**2/2))/2
assert density(0)<exp(-.5)*min(density(-1),density(1))
for x,y in combinations(range(-6,7),2):
    d=y-x
    for j in (1,2,3):
        u=x+d*j/4
        assert density(x)*density(y)/density(u)<=exp(d*d/4)*(density(u-d)+density(u+d))
# Exact middle-third radial deficit in any dimension. Omitting the
# deficit fails for opposite equal-radius endpoints.
for x,y in product(product((-1,0,1),repeat=3),repeat=2):
    d2=sum((a-b)**2 for a,b in zip(x,y))
    for q in (Q(1,3),Q(1,2),Q(2,3)):
        norm2=sum(((1-q)*a+q*b)**2 for a,b in zip(x,y))
        avg=sum((1-q)*a*a+q*b*b for a,b in zip(x,y))
        assert norm2==avg-q*(1-q)*d2
        if d2:
            assert avg-norm2>d2/10
print("VR123 Bochner, weighted paths, conditional erasure, Gaussian and radius controls pass")

# All independent choices on a 3-cube retain a cyclic complement.
corners=list(product((0,1),repeat=3))
links=[(x,y) for x,y in combinations(corners,2) if sum(i!=j for i,j in zip(x,y))==1]
faces=[{j for j,(x,y) in enumerate(links) if x[d]==y[d]==k} for d in range(3) for k in (0,1)]
def has_cycle(indices):
    components=[{x} for x in corners]
    for j in indices:
        x,y=links[j]
        a,b=(next(g for g in components if u in g) for u in (x,y))
        if a is b: return True
        a.update(b)
        components.remove(b)
    return False
full=set(range(len(links)))
for mask in range(1<<len(links)):
    chosen={j for j in full if mask & (1<<j)}
    if all(len(chosen & face)<=1 for face in faces):
        assert has_cycle(full-chosen)
assert not has_cycle([j for j,(x,y) in enumerate(links) if x[0]!=y[0]])
print("VR123 every admissible color leaves a cube cycle")

# A fixed coordinate projection detects the middle of a path whose
# norm is almost unchanged relative to the radius of the large box.
for volume in (12, 4096, 1048576):
    endpoint = Q(volume)
    local_endpoint = Q(12)
    # A sign difference on one coordinate, all other coordinates fixed.
    total_mid = endpoint - 1
    local_mid = local_endpoint - 1
    assert endpoint - total_mid == local_endpoint - local_mid == 1
    if volume > 12:
        assert 1 - total_mid / endpoint < 1 - local_mid / local_endpoint
