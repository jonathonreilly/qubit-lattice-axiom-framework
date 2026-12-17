"""Finite probes and two exact inequalities for TT58. No path sampling."""
from fractions import Fraction as F
from math import log, sqrt, tanh

# Polynomial B(v,w) after substituting v=r/(1+r), w=s/(1+s) and
# clearing the two Bernstein denominators. Evaluate the defining formula
# on a unisolvent grid, then compare independently tabulated coefficients.
for a, b, d, rows in [
    (1,F(3,2),2,[[0,12,24,12],[0,84,168,84],[0,228,444,216],
        [5,320,565,250],[20,260,348,116],[30,134,84,4],[20,48,4,0],[5,10,0,0]]),
    (F(8,3),F(3),1,[[0,27,49,22],[0,99,164,60],[0,126,178,44],
        [4,70,60,0],[8,24,0,0],[4,8,0,0]])]:
    c=1+1/b
    m=d+int(d*b)+d
    assert len(rows)==m+1
    for r in range(m+1):
        for s in range(4):
            v,w=F(r,1+r),F(s,1+s)
            y=v**d*w
            phi=lambda z:(z-1)**2/(z+1)
            rem=a*phi(w)-w+c+(y-c)*v**int(d*b)
            p=3*(1+y)*(1+w)*((a+c)*phi(y)-rem)
            assert p*(1+r)**m*(1+s)**3 == sum(
                 x*r**i*s**j for i,row in enumerate(rows) for j,x in enumerate(row))
    assert min(min(row) for row in rows)>=0
    print("nonnegative cut polynomial",m,3,"coefficient sum",sum(map(sum,rows)))

# Purely rational upper and lower enclosures for the threshold.
sl,su=F(15075567,10**8),F(15075568,10**8)
assert sl**2<F(1,44)<su**2
def lowerlog(y):
    z=y/(2+y)
    return 2*(z+z**3/3+z**5/5+z**7/7)
i0=F(1618,10000)
ku=i0-lowerlog(sl)
assert ku<F(22,1000) and lowerlog(F(176,1000))>i0
u=su*(2*(su+ku/2)**2+4*(1+su)*ku)
assert u<F(1,44)
print("heat bound at lower endpoint below",round(float(u)+1e-10,10))
print("V threshold",round((1-(1+1/sqrt(44))**(-.5))/4,9))

def bit(t,e):
    # Direct reversible bridge. All entries of both laws stay positive.
    pi=(1-e,e)
    K=[[t*(i==j)+(1-t)*pi[j] for j in (0,1)] for i in (0,1)]
    P=[[K[i][j]*K[j][i]/(1+t*t) for j in (0,1)] for i in (0,1)]
    p=[sum(row) for row in P]
    C=V=I=res=costk=costq=costmix=0.
    for i in (0,1):
        for j in (0,1):
            f,g=P[i][j],p[i]*p[j]
            l=log(f/g)
            C+=(f-g)**2/g
            V+=.5*(f-g)**2/(f+g)
            I+=f*l
            res+=f*(l-2*tanh(l/2))
            # Probability reference on 2 symbols. Density cap B=2.
            k,q=2*f/p[i],2*p[j]
            costk+=f*2/k
            costq+=f*2/q
            costmix+=.5*(f+g)*4/(k+q)
    assert abs(I-2*V-res)<1e-12
    assert max(abs(x-2) for x in [costk,costq,costmix])<1e-12
    gap=I-log(1+t*t)
    assert gap>=-1e-12 and t*t<=2*(t*t+gap/2)**2+4*(1+t*t)*gap+1e-12
    print("bit",t,e,"I V C x2M",*(round(x,9) for x in (I,V,C,t**4)))
    return I,V,C

assert log(1+1/sqrt(44))<bit(.29,.5)[0]<i0
assert bit(.05,.5)[1]<.0169
assert bit(.9999,1e-9)[0]>.68
i,v,c=bit(.001,1e-12)
assert v<2e-6 and c>.99
print("oscillator I at n=4M",round(-log(tanh(1/8)),9))

# A thermally realizable two-letter split. Calculate prefix masses directly.
from itertools import product
def weighted_g(masses):
    row,col={},{}
    total=sum(masses.values())
    for (a,b),w in masses.items():
        row[a]=row.get(a,0)+w
        col[b]=col.get(b,0)+w
    charge=F(0)
    for (a,b),w in masses.items():
        q=row[a]*col[b]/total
        charge+=(w-q)**2/(2*(w+q))
    return charge

t,e=F(7,100),F(1,1000)
def transition(i,j):
    return t*(i==j)+(1-t)*(1-e,e)[j]

words=list(product(range(2),repeat=2))
masses={}
for a,b in product(words,repeat=2):
    i,j=int(any(a)),int(any(b))
    masses[a,b]=transition(i,j)*transition(j,i)/(1+t*t)/3**(i+j)
assert sum(masses.values())==1
cost=F(0)
for i,j in words:
    parts={}
    for (a,b),w in masses.items():
        cell=parts.setdefault((a[:i],b[:j]),{})
        pair=a[i],b[j]
        cell[pair]=cell.get(pair,0)+w
    cost+=sum(map(weighted_g,parts.values()))
ratio=weighted_g(masses)/cost
assert F(4,3)<ratio<4
print("split thermal bit G/V",round(float(ratio),9))
