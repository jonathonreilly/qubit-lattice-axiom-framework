"""AS53. Exact reversible chains, actual conditional projector and Gaussian controls."""
from fractions import Fraction as F
from math import exp, expm1, log, log1p, sinh, tanh


def run(pi, P, s, k):
    ix=range(len(pi))
    def mul(a,b):
        return [[sum(a[i][l]*b[l][j] for l in ix) for j in ix] for i in ix]
    assert all(sum(row)==1 for row in P)
    assert all(P[i][l]*pi[i]==P[l][i]*pi[l] for i in ix for l in ix)
    T=[[[F(i==l) for l in ix] for i in ix]]
    for _ in range(4*s):
        T.append(mul(T[-1],P))
    def K(t,x,y):
        return T[t][x][y]/pi[y]
    def Z(t):
        return sum(T[t][x][x] for x in ix)
    j=2*s
    z=Z(j)
    def proj(x,y):
        return K(j,x,y)**2/(K(j,x,x)*K(j,y,y))
    def therm(a):
        return T[j][a][a]/z
    globalpurity=sum(therm(x)*therm(y)*proj(x,y) for x in ix for y in ix)
    assert globalpurity==Z(2*j)/z**2
    d=stale=rad=slack=F(0)
    angle=kl=marginal=0.
    for a in ix:
        marginal+=therm(a)*log(therm(a)*Z(j-2*k)/T[j-2*k][a][a])
        for b in ix:
            wt=T[2*k][a][b]*T[j-2*k][b][a]/z
            q=[T[k][a][x]*T[k][x][b]/T[2*k][a][b] for x in ix]
            assert sum(q)==1
            c=sum(q[x]*q[y]*proj(x,y) for x in ix for y in ix)
            d+=wt*(1-c)
            stale+=pi[a]*T[2*k][a][b]*(1-c)
            r=K(j-2*k,a,b)
            t=(K(j-2*k,a,a)+K(j-2*k,b,b)+2*r)/4
            g=sum(q[x]*(K(j-k,x,a)+K(j-k,x,b))**2/(4*t*K(j,x,x)) for x in ix)
            slack+=wt*(2*(t-r)/r*(1-g)+1+c-2*g)
            v=K(j-k,a,b)/K(j,a,a)
            p=therm(a)*T[k][a][b]
            rad+=p*(v-1)**2
            kl+=p*v*log(v)
            angle+=p*v*log(K(j,a,a)*K(j-2*k,b,b)/K(j-k,a,b)**2)
    h=Z(j-2*k)/z
    assert d+rad+slack==h-1 and min(d,rad,slack)>=0
    assert abs(angle+2*kl+marginal-log(h))<1e-12
    return tuple(map(float,(d,stale,rad,slack,globalpurity)))

# A nonuniform three-state chain from a reversible, strictly positive matrix.
p=[F(x,20) for x in [5,7,8]]
m=[[F(x,100) for x in row] for row in [[22,1,2],[1,31,3],[2,3,35]]]
t=[[q/r for q in row] for row,r in zip(m,p)]
d,s,r,l,g=run(p,t,5,2)
assert abs(d-s)>1e-5
print('conditional, stale, radial, slack, global purity',*[f'{x:.9g}' for x in (d,s,r,l,g)])
for rare in (F(1,5),F(1,10**5),F(1,10**12)):
    p=[rare,1-rare]
    t=[[(9*F(i==j)+p[j])/10 for j in range(2)] for i in range(2)]
    d,s,r,l,g=run(p,t,5,2)
    print('p, loss, radius, total purity',float(rare),d,r,g)
q=.9**10
assert d<1e-10 and abs(r-q*(.9**(-2)-1)/(1+q))<1e-10

# Compare the continuous one-mode limits to a finite bridge.
for z in (.25,2.,8.):
    j=10**6
    x=exp(-z/j)
    q=exp(-z)
    v=tanh(z/2)
    # Squared overlap of two conditional square roots, averaged over the two draws.
    b2=1-v*v
    D=1-1/(1+tanh(z/j)*b2/v)**.5
    # Conditional variance ratio and squared mean shift cost.
    B=(1-(q/x)**2)/(1-q*q)
    c=((q/x-q*x)/(1+q))**2/v/(1-x*x)
    R=(B*(2-B-2*c))**(-.5)-1
    assert abs(j*D/2-z/(2*sinh(z)))<1e-5
    assert abs(j*R/2-z/expm1(2*z))<1e-5
    print('Gaussian z, scaled angular and radial',z,j*D/2,j*R/2)
print('three-dimensional massless ratio for half radial weight',F(2,3)/(1+F(1,30)))

# Test the barrier constants by integer comparisons after raising to fourth powers.
for t in (12,13):
    # 2^(-t/4) <= 1/8, allow 16*((32/31)^(t/4)-1) < 7/4
    assert F(32,31)**t < (1+F(7,64))**4

# Commuting arc pieces. Posterior collision from explicit letter probabilities.
for b in (12,32,100,10000):
    m=b*b
    r=F(1,2)
    xi=(1-r)/m
    a=r+xi
    same=a*a+(m-1)*xi*xi
    diff=2*a*xi+(m-2)*xi*xi
    V=(a**4+(m-1)*xi**4)/same+(m-1)*(2*a*a*xi*xi+(m-2)*xi**4)/diff
    assert same+(m-1)*diff==1
    # Conditional on whether the incoming letters at site one coincide,
    # the tilt only uses this event and the mean count over the other sites.
    z=1+r*r*(m-1)/b
    k0=1-F(1,b)
    def weighted(prob,match):
        return prob*(k0+match+(b-1)*same)/z
    assert weighted(same,1)+weighted((m-1)*diff,0)==1
    # Exact finite mean of squared normalized H overlap, with size bias in
    # the number of matching inputs. Condition on the first site in the tilt.
    c=1-r*r/b
    mu=c+r*r*b*V
    second=mu*mu+r**4*b*V*(1-V)
    w=(a**4+(m-1)*xi**4)/same**2
    given=(c+r*r*((b-1)*V+w))**2+r**4*((b-1)*V*(1-V)+w*(1-w))
    purity=(k0*second+b*same*given)/z**3
    if b==32:
        assert purity < z/(k0+b)
        print("exact commuting witness",purity,z/(k0+b))
    print('commuting pieces' ,b,float(purity),float(z/(k0+b)))
assert purity < z/(k0+b)

# Uniform-width comparison uses only the two endpoint constants.
gamma=F(1,32)
assert 2*(1+gamma)*(gamma+F(2,10))<F(1,2)
margin=F(15,8)-16*((1-gamma)**(-3)-1)
assert margin>F(1,8)
print("massless all-width margin in units of scaled heat",margin)
