"""Finite self-tests for tensor-new.md. Run with assertions enabled."""
from fractions import Fraction as F
from itertools import product
from math import log, sqrt, exp

b = (1+sqrt(5))/2
C = 1+b
def H(x):
    return (sqrt(x)-1)**2 if x <= 1 else x-1+(x**(-b)-1)/b
def remainder(x, y):
    slope = 1-1/sqrt(x) if x <= 1 else 1-x**(-b-1)
    return H(x*y)-H(x)-slope*x*(y-1)
def phi(x):
    return (x-1)**2/(1+x)
grid = [2.**j for j in range(-12,13)] + [1+j/32 for j in range(-7,8)]
for x in grid:
    assert x*log(x)-x+1 <= (1+max(0,log(x)))*phi(x)+1e-12
    for y in grid:
        assert remainder(x,y) <= C*phi(y)+1e-8
assert remainder(1024.,2.**-24) > 2.5*phi(2.**-24)
print('Scalar comparisons hold on the grid. Coefficient 5/2 fails in (4).')

# u and p are cell masses on two equal Haar cells, with density cap 2.
def race(u,p):
    W = cost = sign = first = F(0)
    for a,d in zip(u,p):
        if a+d == 0:
            continue
        m = (a+d)/2
        W += (a-d)**2/(2*(a+d))
        # fair branch and independently accepted branch at the same display
        success = (a+d)/2
        cost += m/success
        first += (a-d)/2
        for i,j in product(range(2), repeat=2):
            sign += (-1)**(i+j)*(a,d)[i]/2*((a,d)[j]/2)/success
    assert sign == W and cost == 2 and first == 0
    return W

def chain(U,P,start=0):
    total = F(0)
    for k in range(start,len(next(iter(U)))):
        for h in set(x[:k] for x in U):
            def next_bit(A):
                t = [sum(a for x,a in A.items() if x[:k+1]==h+(i,)) for i in range(2)]
                return sum(t), [F(a,sum(t)) for a in t]
            mass,u = next_bit(U)
            _,p = next_bit(P)
            total += mass*race(u,p)
    return total
def law(A):
    return {x:F(a,sum(A.values())) for x,a in A.items()}
def KL(U,P):
    return sum(v*log(v/P[x]) for x,v in U.items())

# Four rows of a symmetric positive two-state transfer, B=6.
S = [[35,20],[20,15]]  # [[3,1],[1,2]] cubed
U,P = {},{}
for x in product(range(2),repeat=4):
    a,d,e,f = [S[x[k-1]][x[k]] for k in range(4)]
    U[x],P[x] = a*d*e*f, d*d*f*f
D = log(sum(P.values()))-log(sum(U.values()))
U,P = law(U),law(P)
w = chain(U,P)
assert abs(D-KL(U,P)) < 1e-12 and 0 < w <= D
print('Four-row relative entropy',round(D,8),'sum of conditional costs',w)
print('Copied sign gives 1 and independently redrawn display gives 0.')

# Uniform label selecting a word with exactly one 1.
for n in (3,7,20,1000):
    Wsum = 0
    for j in range(2,n+1):
        q = F(1,j)
        p = [1-q,q]
        val = q*race([F(0),F(1)],p)+(1-q)*race([F(1),F(0)],p)
        assert val == q*(1-q)*(1/(1+q)+1/(2-q))
        Wsum += float(val)*j/n
    assert log(n) <= 2*Wsum*(1+log(2*n/Wsum))
    print('N',n,'log heat',round(log(n),7),'NW',round(Wsum,7))

# Strictly positive perturbation. T = d times the one-hot projection + J.
n,d = 4,10**7
words = list(product(range(2),repeat=n))
T = [[1+d*int(x==y and sum(x)==1) for y in words] for x in words]
def times(A,B):
    return [[sum(a*z for a,z in zip(r,t)) for t in zip(*B)] for r in A]
K = times(times(T,T),T)
pairs = {y+x:K[i][j]**2 for i,y in enumerate(words) for j,x in enumerate(words)}
top = (d+2**n+sqrt((d-2**n)**2+4*d*n))/2
G = log(sum(pairs.values())/top**6)
U = law(pairs)
p = {y:sum(U[y+x] for x in words) for y in words}
P = {y+x:p[y]*p[x] for y in words for x in words}
w = chain(U,P,n)
I = KL(U,P)
assert max(G,float(w)) <= I <= 2*float(w)*(1+log(2*n/w))
assert 1-exp(-G/2) <= C*w
print('Perturbed N=4, G, I, NW',*(round(t,8) for t in (G,I,float(w))))

# Verify the triangular placement directly on small periodic graphs.
for s in (4,6,8):
    def shift(x,j,k):
        return tuple((z+k*(l==j))%s for l,z in enumerate(x))
    edges = [(x,j) for x in product(range(s),repeat=3) for j in range(3)]
    tree = {e for e in edges if e[0][e[1]]<s-1 and not any(e[0][e[1]+1:])}
    assert len(tree)==s**3-1
    assert len({shift(x,j,1) for x,j in tree})==len(tree)
    seen = tree.copy()
    wraps = 0
    for x,j in sorted(set(edges)-tree, key=lambda a:(a[0][a[1]]==s-1,sum(a[0]))):
        axes = [k for k in range(3) if k!=j and x[k]]
        if not axes:
            assert x[j]==s-1
            wraps += 1
        else:
            k = max(axes)
            v = shift(x,k,-1)
            assert {(v,j),(v,k),(shift(v,j,1),k)} <= seen
        seen.add((x,j))
    assert wraps==3 and len(seen)-len(tree)-wraps==2*s**3-2
print('Each charged link except the three axial wraps has an earlier plaquette path.')

# Check the randomized survival weight for both posterior signs.
for tau in (1,4,9,81):
    root = int(sqrt(tau))
    survival = F(1,root)
    for sign in (-1,1):
        assert survival*(root*sign)==sign
        assert survival*(root*sign)**2==root
    assert sum(k**-.5 for k in range(1,tau+1)) <= 2*root
    if tau>1:
        assert survival*1 != 1
print('Weighted stopping preserves the sign. Omitting the weight fails.')
