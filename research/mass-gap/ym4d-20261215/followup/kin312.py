"""KT312 finite controls. Python 3, exact rational arithmetic. No heat sampling."""
from fractions import Fraction as F
from itertools import product
from math import prod

def dot(x, y):
    return sum(a*b for a, b in zip(x, y))

def mul(A, B):
    return [[dot(row, col) for col in zip(*B)] for row in A]

def transpose(A):
    return list(map(list, zip(*A)))

def trace(A):
    return sum(row[i] for i, row in enumerate(A))

def power(A, k):
    R = [[int(i == j) for i in range(len(A))] for j in range(len(A))]
    for _ in range(k):
        R = mul(R, A)
    return R

def qmul(x, y):
    a, b, c, d = x
    p, q, r, s = y
    return (a*p-b*q-c*r-d*s, a*q+b*p+c*s-d*r,
            a*r-b*s+c*p+d*q, a*s+b*r-c*q+d*p)

def conj(x):
    return (x[0], *(-v for v in x[1:]))

def sub(x, y):
    return tuple(a-b for a,b in zip(x,y))

def adj(x, v):
    return qmul(qmul(x, v), conj(x))

def geometry():
    # Direct velocities of the shared link and the ten other incident links.
    x = tuple(F(q,5) for q in (3,0,4,0))
    z = tuple(F(q,2) for q in (1,1,1,-1))
    u, v = (0,2,3,1), (0,1,0,3)
    assert dot(x,x) == dot(z,z) == 1
    for a in (x,z):
        velocity = sub(qmul(u,a),qmul(a,v))
        direct = dot(velocity,velocity)+5*(dot(u,u)+dot(v,v))
        diagonal = 6*(dot(u,u)+dot(v,v))
        assert direct == diagonal-2*dot(u,adj(a,v))
        assert direct != diagonal+2*dot(u,adj(a,v))
    basis = [(0,1,0,0),(0,0,1,0),(0,0,0,1)]
    R = [list(sub(adj(x,v),adj(z,v))[1:]) for v in basis]
    H = mul(R,transpose(R))
    c = 4*(1-dot(x,z)**2)
    assert trace(H) == 2*c > 0
    assert mul(H,H) == [[c*h for h in row] for row in H]
    assert all(adj(z,v) == adj(tuple(-w for w in z),v) for v in basis)

    L, d, a = F(101,100), F(2,5), F(1,10)
    assert F(22,7)/8 < d
    assert (a+(1+L)*d)**2 + (d+F(1,50))**2 < 1
    assert (7*(L*L-1))**2 < 2*a*a
    assert (4*a)**2 < F(1,2)
    # Enlarging L to 1.02 defeats this chord iteration at the same tolerance.
    assert (7*(F(102,100)**2-1))**2 > 2*a*a
    # At the terminal four-face event the favorable exponent beats both costs.
    assert 4*2*F(3,4)-2-2 > 0
    assert 2*2*F(3,4)-2-2 < 0

def sign_patterns():
    # Five intervals of length pi/5. Twice the sine of the half-angle
    # equals (sqrt(5)-1)/2. Bound the corresponding cosine by squaring.
    L = F(1001,1000)
    assert 140 < 12**2
    assert 1-3*22*(L-1)/8 > (1-F(1,200))**2
    assert F(222,100)**2 < 5 < F(224,100)**2
    assert (4-F(62,100)**2) > F(189,100)**2
    assert F(5,4)+F(41,100) < F(169,100)
    assert F(5,4) > L*F(22,7)-5*F(41,100)
    # Rational chord delta = 2 sin(h/2). Matching patterns have distance
    # delta and every nonmatching pair admits a unit offset as in section 3.
    a, b = F(399,401), F(40,401)
    delta = 2*b
    assert a*a+b*b == 1 and delta < F(1,4)
    one = (1,0,0,0)
    rotated = (a*a-b*b,2*a*b,0,0)
    points = []
    for time, s in product((0,1),product((-1,1),repeat=3)):
        row = (rotated if time else one,one,one)
        x = [sign*c for sign,q in zip(s,row) for c in q]
        value = int(s == (1,1,1))+time*delta
        points.append((x,value,time,s))
    for (x,f,t,p),(y,g,u,q) in product(points,repeat=2):
        d2 = dot(sub(x,y),sub(x,y))
        assert (f-g)**2 <= d2
        if p == q and t != u:
            assert d2 == delta**2
            assert (2*(f-g))**2 > d2

def loop():
    # A reversible nonuniform chain. D is a cyclic difference, U reconstructs
    # modulo constants. The fibre in this test has one real coordinate per site.
    w = [[8,1,1],[1,17,2],[1,2,27]]
    nu = [F(sum(row),sum(map(sum,w))) for row in w]
    P = [[F(a,sum(row)) for a in row] for row in w]
    states = range(3)
    D = [[-1,1,0],[0,-1,1],[1,0,-1]]
    U = [[0,0,0],[1,0,0],[1,1,0]]
    Q = mul(mul(D,P),U)
    assert mul(Q,D) == mul(D,P)
    T = [[Q[x][y]/P[x][y] for y in states] for x in states]
    star = [[Q[y][x]*nu[y]/nu[x] for y in states] for x in states]
    assert star != transpose(Q)
    for j in (2,4,6):
        S = trace(power(P,j))
        R = power(P,j-1)
        good = sum(nu[x]*P[x][y]*nu[y]/R[x][y] for x,y in product(states,repeat=2))
        bad = sum(nu[x]*P[x][y]/R[x][y] for x,y in product(states,repeat=2))
        assert good <= 1 < bad  # dropping the reference density breaks (5)
        signed = absolute = mass = F()
        for seq in product(states, repeat=j):
            edges = list(zip(seq,seq[1:]+seq[:1]))
            a = prod(P[x][y] for x,y in edges)
            mass += a
            signed += a*prod(T[y][x] if k%2 else T[x][y]
                             for k,(x,y) in enumerate(edges))
            absolute += a*abs(T[seq[0]][seq[1]])**j
        assert mass == S
        assert signed == trace(power(mul(Q,star),j//2))
        assert S-1 < signed <= absolute
        assert signed != trace(power(Q,j))  # omitting the adjoints changes the cost
        assert absolute == sum(nu[x]*P[x][y]*R[x][y]/nu[y]*abs(T[x][y])**j
                               for x,y in product(states,repeat=2))
        if j >= 4:
            b2 = [sum(P[x][y]*T[x][y]**2 for y in states) for x in states]
            moment = sum(nu[x]*P[x][y]*abs(T[x][y])**(j//2)
                         for x,y in product(states,repeat=2))
            assert moment**2 <= absolute
            if j == 4:
                assert sum(v*b for v,b in zip(nu,b2)) == moment

if __name__ == "__main__":
    geometry()
    sign_patterns()
    loop()
    print("KT312: star, adjoint, patch margins, signs, alternating loop and reciprocal checked")
