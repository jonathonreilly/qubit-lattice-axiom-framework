"""RC55. Deterministic examples and algebra checks, no fit or simulation."""
import math as m
import numpy as np
from itertools import product

# Sign agreement and inverse conditional capacities, uniform on [1/L,D].
for L in (12, 40, 160, 2000):
    D = 2
    v = 2*D/L
    log_p_lower = m.log(2)-4*L*D-2*v+2*L*m.log(2/L**2)-m.lgamma(2*L+1)
    reset_ratio = m.exp(-L**3-m.log(4*L)-log_p_lower)
    no_minimal = m.exp(v*v)/(1-v**(4*L))-1+reset_ratio
    fail = no_minimal+2*(.75)**(2*L)
    c2 = max(0.,1-2*fail)**2
    same = 1/(m.exp(2*D/L)+m.exp(-L**3+2*L*D+2*D/L)/(4*L))
    if L>=40:
        for B in (.75,1.25,1.3):
            assert same/(.5+B-c2)>1/B
    print("L", L, "angle^2 lower %.8g outer atom lower %.8g" % (c2,same))

# Exact finite-dimensional centered angle via singular values.
def angle(A,B,C,D):
    # weights on the three free rows from the left vector, two arcs, right vector
    W = np.einsum('i,ij,jk,k->jik',A,B,C,D).reshape(len(A),-1)
    W /= W.sum()
    p,q = W.sum(1),W.sum(0)
    return np.linalg.svd(W/np.sqrt(p[:,None]*q),compute_uv=False)[1]**2

x=m.exp(-1)
P=np.array([[1+x,1-x],[1-x,1+x]])/2
bound=x*x*(2+x*x)/(1+x*x)**2
assert bound<.5
vals = []
for b,bp,d in product(range(2),repeat=3):
    for s in np.linspace(0,1,51):
        vals.append(angle(P[b]**(1-s)*P[bp]**s,P,P,P[d]))
assert abs(max(vals)-bound)<1.e-13
print("visible tilted maximum %.10f" % max(vals))
for L in (16,32,64):
    rho=4*L*m.exp(-L)/((1-m.exp(-L))*(1-m.exp(-L**3)))
    assert (1+rho)**4-1<m.sqrt(bound)
    assert 2*L*(m.exp(-L**3)+4*L*m.exp(-2*L**2))<m.exp(-2*L)
# Test thermal trace identity with a non-PSD, symmetric, soft-deleted arc.
T=.85*np.ones((4,4))*.25+.15*np.eye(4)
W=np.array([[.1,1,.9,.2],[1,.1,.9,.6],[.9,.9,.1,.7],[.2,.6,.7,1.]])
A=T*W
A[3,:]=A[:,3]=0
assert np.linalg.eigvalsh(A)[0]<0
total, kept = 0.,0.
for row in product(range(4),repeat=6):
    q=m.prod(T[u,v] for u,v in zip(row,row[1:]+row[:1]))
    total+=q
    kept+=q*m.prod(W[u,v] for u,v in zip(row,row[1:]+row[:1]))*(3 not in row)
R=np.linalg.matrix_power(A,6)
assert abs(kept-np.trace(R))<1.e-14
assert abs(total-np.trace(np.linalg.matrix_power(T,6)))<1.e-13
assert np.linalg.norm(A,ord=2)<=np.linalg.norm(T,ord=2)
print("soft retained thermal fraction %.10f" % (kept/total))

# Recover a bridge from the probability of no reset and the full periodic weight.
for L in (10,100,1000):
    eps=m.exp(-L**3)
    z=m.exp(-2*L/L**2)
    bad=(eps+(1-eps)*z)/(1+z)
    assert 2*L*eps<.01 and bad>.44
    assert z>=m.exp(-.2)
    print("slow bit L", L, "thermal one-row exclusion %.9g" % bad)
# Wilson constants. Count incidence adjacency exactly on a periodic 4^4 torus.
assert 8/(3*m.pi**3)>1/12 and 4/m.sqrt(m.pi)<3
assert 48+3*m.log(3)+4*m.log(12)<62
faces={}
for u in product(range(4),repeat=4):
    for i in range(4):
        for j in range(i):
            def plus(k):
                return u[:k]+((u[k]+1)%4,)+u[k+1:]
            faces[u,i,j]={(u,i),(u,j),(plus(i),j),(plus(j),i)}
stars={}
for face,links in faces.items():
    for link in links:
        stars.setdefault(link,set()).add(face)
assert {len(s) for s in stars.values()}=={6}
neighbors={p:set.union(*(stars[e] for e in links))-{p} for p,links in faces.items()}
assert {len(s) for s in neighbors.values()}=={20}
# k meets the promised exponential budget. These are hypothetical parameters.
for beta in (5000,20000,50000):
    j=2**30
    M=2*beta*j
    V=M*(2*M)**3
    b=beta*(6-1)/24/12-(62+6*m.log(beta)/V)/6-2*m.log(20)
    assert b>0
    extra=m.log(6*V)-m.log1p(-m.exp(-b))
    k=m.ceil((2*beta+extra)/b)
    assert extra-b*k<=-2*beta<extra-b*(k-1)
    print("hypothetical beta=m",beta,"k",k)
