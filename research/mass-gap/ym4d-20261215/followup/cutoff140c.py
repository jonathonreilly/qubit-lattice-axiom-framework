"""AC140 exact finite checks, no spectral or asymptotic input."""
from itertools import product, combinations

assert __debug__


def inc(x, i, s=1):
    return tuple(x[j]+s*(j == i) for j in range(4))


def vertices(shape):
    return product(*(range(k+1) for k in shape))


def cochain(shape):
    return {(x,i): (sum((k+2)*j**2 for k,j in enumerate(x)) + 7*i + 9*x[(i+1)%4]) % 23 - 11
            for x in vertices(shape) for i in range(4) if x[i] < shape[i]}


def energy(shape, a):
    curl2 = 0
    div2 = 0
    derivative2 = 0
    ends2 = 0
    for x in vertices(shape):
        div2 += sum(a.get((inc(x,i,-1),i),0)-a.get((x,i),0)
                    for i in range(4))**2
        for i,j in combinations(range(4), 2):
            if x[i] < shape[i] and x[j] < shape[j]:
                curl2 += (a[x,i]+a[inc(x,i),j]-a[inc(x,j),i]-a[x,j])**2
    for (x,i), z in a.items():
        for j in range(4):
            key = (inc(x,j),i)
            if key in a:
                derivative2 += (a[key]-z)**2
        ends2 += z*z*((x[i] == 0)+(x[i]+1 == shape[i]))
    assert derivative2 + ends2 == curl2 + div2
    assert ends2 > 0 and derivative2 != curl2 + div2
    return derivative2+ends2, curl2


for shape in ((1,)*4,(1,2,1,3),(2,3,4,3)):
    a = cochain(shape)
    q2, _ = energy(shape, a)
    for j in range(4):
        size = inc(shape, j)
        b = cochain(size)
        for x,i in b:
            if (x,i) in a:
                b[x,i] = a[x,i]
            elif i == j:
                b[x,i] = 0
            else:
                b[x,i] = a[inc(x,j,-1),i]
        assert energy(size,b)[0] <= 2*q2
    phi = {x:sum((s+1)**3 for s in x) * (1+x[0]*x[3]) for x in vertices(shape)}
    grad = {(x,i):phi[inc(x,i)]-phi[x] for x,i in a}
    assert energy(shape,grad)[1] == 0


# The extrapolated ghost site cancels the first derivative in the joined triple.
for a,b,c in product(range(-2,3),repeat=3):
    assert (3*b-2*c)-2*a+b == -2*(c-2*b+a)
assert 1-2*0+1 != 0  # naive mirror of a linear ramp
assert (3*1-2*2)-2*0+1 == 0

# The chart graph is the simplicial boundary of the cross-polytope.
labels = list(product(range(4), (-1,1)))
vertices_of_nerve = {a:{v for v in product((-1,1),repeat=4)
                       if v[a[0]] == a[1]} for a in labels}
for a in labels:
    N = {b for b in labels if b != a and vertices_of_nerve[a] & vertices_of_nerve[b]}
    assert len(N) == 6
    reached = {min(N)}
    for _ in range(2):
        reached |= {b for b in N if any(vertices_of_nerve[a] & vertices_of_nerve[b]
                                          & vertices_of_nerve[c] for c in reached)}
    assert reached == N
    assert all(vertices_of_nerve[a] & vertices_of_nerve[b] & vertices_of_nerve[c]
               for b,c in combinations(N,2) if b[0] != c[0])
print('AC140: cochains, endpoint control, added layers, joining stencil and chart triples passed')
