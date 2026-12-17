"""Finite exact algebra controls for RL40, using independent Gaussian moments."""
from fractions import Fraction as F

def normal_moment(k):
    if k % 2:
        return F(0)
    result = F(1)
    for j in range(1,k,2):
        result *= j
    return result

# Sparse polynomials, three independent colors in each of b,y
def product_poly(p,q):
    out = {}
    for x,c in p.items():
        for y,d in q.items():
            key = tuple(a+b for a,b in zip(x,y))
            out[key] = out.get(key,0)+c*d
    return out

def mean(p):
    result = F(0)
    for x,c in p.items():
        for k in x:
            c *= normal_moment(k)
        result += c
    return result

def linear(i, j, a, b):
    return {tuple(int(k==i) for k in range(6)):a,
            tuple(int(k==j) for k in range(6)):b}

def radial(probes):
    out = {(0,)*6:F(-3)}
    for p in probes:
        for key,v in product_poly(p,p).items():
            out[key] = out.get(key,0)+v
    return out

def pairing(p,q):
    return mean(product_poly(p,q))-mean(p)*mean(q)

for n in (4,10,50):
    rho,c=F(2*n,n*n+1),F(n*n-1,n*n+1)
    x=[linear(i,i+3,rho,c) for i in range(3)]
    b=[linear(i,i+3,F(1),F(0)) for i in range(3)]
    f,g=radial(x),radial(b)
    # u=first observed unit vector, v in its complementary color fiber.
    v=linear(0,3,F(0),rho/c)
    assert mean(product_poly(f,v))==0
    assert mean(product_poly(x[0],v))!=0
    assert pairing(f,g)/pairing(f,f)==rho*rho
    assert pairing(x[0],b[0])==rho>rho*rho
    # For X=rho b+c y, T b=(rho/c)b, so the squared HS cost is three times this square.
    t2=3*(rho/c)**2
    assert rho*rho < t2
    # Same correlated pair arises in *unwhitened* Euclidean coordinates
    # with Hessian [[1,-rho],[-rho,1]] after rescaling both variables.
    # Orthogonal coordinate supports then admit T=0. Omitting epsilon fails.
    assert (rho*rho)>0 and (1-rho)*(1+rho)>0
    print('rho',rho,'radial correlation',pairing(f,g)/pairing(g,g),'HS squared',t2)

# Direct finite Dirichlet projection from a fixed observation of a scalar path.
# The discrete Green function with zero ends is min(i,j) - i*j/N.
N,k=20,15
G=lambda i,j:F(min(i,j))-F(i*j,N)
h=[G(i,k)/G(k,k) for i in range(N+1)]
energy=lambda x:sum((x[i+1]-x[i])**2 for i in range(N))
assert h[k]==1 and energy(h)==1/G(k,k)
trial=h[:]
trial[6]+=F(1,8)
assert trial[k]==1 and energy(trial)>energy(h)
print('harmonic energy',energy(h),'perturbed',energy(trial))
for wait in (10,100,10000):
    return_ratio=F(1+2*wait,2+2*wait)**4
    assert F(1,2)<return_ratio<1 and (1-return_ratio)*(2+2*wait)<4
    print('wait',wait,'power ratio',round(float(return_ratio),8),'positive rate log(2) ratio',F(1,2))
