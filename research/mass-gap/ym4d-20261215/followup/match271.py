"""Finite controls for FZ271. They give no large-beta Wilson upper."""
from fractions import Fraction as F
from itertools import product, combinations

def step(vertex, direction):
    return tuple(v + int(i == direction) for i, v in enumerate(vertex))

def cell(k):
    # Enumerate by vertices and check rank without using the strip argument.
    vertices = list(product(range(k+1), repeat=4))
    edges = {(x,i) for x in vertices for i in range(4) if x[i]<k}
    fixed = {(x,i) for x,i in edges
             if any(x[j] in {0,k} for j in range(4) if j != i)}
    active = edges-fixed
    tree = {(x,i) for x,i in active if i==0 and x[0]<k-1}
    columns = {edge:j for j,edge in enumerate(sorted(active-tree))}
    pivots = {}
    count = 0
    for x in vertices:
        for i,j in combinations(range(4),2):
            if x[i]==k or x[j]==k:
                continue
            face = [(x,i),(step(x,i),j),(step(x,j),i),(x,j)]
            if not any(e in active for e in face):
                continue
            count += 1
            row = sum(1<<columns[e] for e in face if e in columns)
            while row:
                p = row.bit_length()-1
                if p not in pivots:
                    pivots[p] = row
                    break
                row ^= pivots[p]
    # A full minor mod two also proves real rank for the signed integer curl.
    assert count == 6*k**2*(k-1)**2
    assert len(tree) == (k-1)**4
    assert len(pivots)==len(columns)==(3*k+1)*(k-1)**3
    assert len(active)==4*k*(k-1)**3
    assert F(3*len(pivots),2*k**4) < F(9,2)
    return len(pivots)

def abs2(x,y):
    return x*x+y*y

def zero_factor(a,b,r,u):
    # zeta = a + ib. Verify the real second difference before taking logs.
    def modulus_squared(t):
        return r*r*abs2(t-a,b)/abs2(r*r-a*t,b*t)
    x,y = a*a-b*b,2*a*b
    kernel = abs2(x-u*u,y)/abs2(x,y)
    correction = abs2(1-x*u*u/r**4,y*u*u/r**4)
    assert modulus_squared(u)*modulus_squared(-u)/modulus_squared(0)**2 == kernel/correction
    assert (kernel>1)==(2*x<u*u)
    assert modulus_squared(r)==modulus_squared(-r)==1
    # Integral of 2/[t(t^2+u^2)] has primitive -log(1+u^2/t^2)/u^2.
    t = a*a+b*b
    assert F(1,t)-F(1,t+u*u) == u*u/(t*(t+u*u))

def adverse(J):
    n = 2**J
    s = 8*((n**5+7)//8)
    volume = s**4
    u = F(1,n*n)
    js = range((J+3)//4,J//2+1)
    q = len(js)
    factors = [(2**j,volume//(q*4**j)) for j in js]
    cost = sum(F(m*a*a,volume) for a,m in factors)
    # tanh(t) <= t, then integrate 1-t^2 <= tanh'(t) <= 1 twice.
    floor = sum(F(m*a*a,volume)*(1-(a*u)**2/6) for a,m in factors)
    assert F(999,1000)<floor<=cost<=1
    assert 1-cost <= sum(F(a*a,volume) for a,m in factors)
    assert sum(F(a*m,volume) for a,m in factors) <= F(2,q*factors[0][0])
    # Since pi>3, count lattice zeros using 3 as a lower bound on the spacing.
    for l in range(J+2):
        t = F(1,2**l)
        upper = sum(2*m*((a*t/3+F(1,2))//1) for a,m in factors)
        assert upper<=4*volume*t*t/q
    assert max(a*u for a,m in factors)<F(1,n)
    return q

def tilts():
    # Exact conditional exponentials at log(2), including unequal cell variances.
    data = [(F(1,6),5,2),(F(1,3),7,3),(F(1,2),1,0)]
    hidden = [(i,p/2,b+r*sign) for i,(p,b,r) in enumerate(data) for sign in (1,-1)]
    outer = []
    for sign in (1,-1):
        weights = [sum(w*F(2)**(sign*a) for j,w,a in hidden if i==j)
                   for i in range(len(data))]
        norm = sum(weights)
        ratio = sum(p*F(2)**(sign*b) for p,b,r in data)/norm
        assert ratio==sum(w/(F(2)**r+F(2)**(-r))*2
                          for w,(p,b,r) in zip(weights,data))/norm
        outer.append(weights)
    # Cross products before either partition normalizer, so all square roots are exact.
    for plus,minus,(p,b,r) in zip(*outer,data):
        assert plus*minus==(p*(F(2)**r+F(2)**(-r))/2)**2

def reflect():
    # Enumerate the two side duplications across all cuts of a cyclic word.
    for n in range(4,13,2):
        def disagreements(word):
            return sum(x!=y for x,y in zip(word,word[1:]+word[:1]))
        for word in product((0,1),repeat=n):
            # Each cut appears as the initial cut of some word in the enumeration.
            a,b = word[:n//2],word[n//2:]
            copies = [a+a[::-1],b+b[::-1]]
            assert sum(map(sum,copies)) == 2*sum(word)
            assert sum(map(disagreements,copies)) == 2*(disagreements(word)
                -(a[0]!=b[-1])-(a[-1]!=b[0]))

if __name__ == "__main__":
    tilts()
    reflect()
    print("Conditional tilt inversion, affinity and reflected counts passed")
    print("Cell ranks", [cell(k) for k in range(2,6)])
    for a,b in product(range(-6,7),range(1,7)):
        for j in (1,2,4,16,128):
            zero_factor(F(a,10),F(b,10),F(1),F(1,j))
    print("Blaschke and sign checks",13*6*5)
    law = [(F(2,3),F(3)),(F(1,3),F(15,2))]
    mean = sum(p*x for p,x in law)
    assert mean==sum(p*(x-mean)**2 for p,x in law)==F(9,2)
    print("Adverse example scale counts", [adverse(J) for J in (12,24,48,96,192)])
