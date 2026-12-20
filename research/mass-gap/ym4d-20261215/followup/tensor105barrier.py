"""TB105. Exact checks only. Gaussian or Wilson samples are not used."""
from fractions import Fraction as Q

def dot(x, y):
    return sum(a*b for a,b in zip(x,y))

def sub(x, y):
    return tuple(a-b for a,b in zip(x,y))

def square(x):
    return dot(x,x)

def energy(z):
    return sum(square(sub(x,y)) for x,y in zip(z,z[1:])) / Q(2)

axes = [tuple(int(j==i) for j in range(4)) for i in range(4)]
cycle = [tuple(Q(s*t,2) for t in e) for e in axes[1:] for s in (1,-1)]
for k in range(6):
    m = [cycle[(k+i)%6] for i in range(49)]
    assert set(m[:6]) == set(cycle)
    A = [sub(sub(tuple(2*t for t in m[i]),m[i-1]),m[i+1]) for i in range(1,48)]
    assert max(map(square,A)) <= 4
    for length in range(1,49):
        x = [axes[(i*i+i+k)%4] for i in range(length+1)]
        z = [sub(a,b) for a,b in zip(x,m)]
        score = sum(dot(a,b) for a,b in zip(x,x[1:])) + sum(dot(a,b) for a,b in zip(A,x[1:-1]))
        boundary = dot(x[0],sub(m[0],m[1]))+dot(x[-1],sub(m[length],m[length-1]))
        assert score == length-energy(z)-boundary+energy(m[:length+1])
assert 10*Q(1,4000) == Q(1,20)**2
assert Q(3,4)-Q(1,5)-3*Q(1,5)**2 == Q(43,100)
assert 4*Q(43,100) > Q(1,20)**2
print("six phases, lengths 1 through 48, exact score identity")
print("crossed cost floor",Q(1,4000),"log cross ratio coefficient floor",Q(1,2000))
