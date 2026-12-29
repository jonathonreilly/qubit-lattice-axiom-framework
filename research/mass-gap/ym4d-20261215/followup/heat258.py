"""HT258. Scalar budgets and finite block-map controls. Python standard library."""
from fractions import Fraction as F
from math import ceil, exp, log, isclose

# Coarse rational enclosures from SH170i (5).
A,B=F(78487,100000),F(78488,100000)
L,U=F(13126,10000),F(13127,10000)
assert L**200000 < 2**78487 and U**200000 > 2**78488
cl,cu=2/B,2/A
ql,qu=(1+cl)/(2*(U**2-1)),(1+cu)/(2*(L**2-1))
dl,du=F(838,1000),F(840,1000)
# d=(2/a-1)u^a, u in (.4581,.4582).
assert (dl/(cl-1))**100000 < F(4581,10000)**78488
assert (du/(cu-1))**100000 > F(4582,10000)**78487
hl,hu=2*ql*(L-1),2*qu*(U-1)
ll,lu=(2*ql-cu)/U,(2*qu-cl)/L
zu=3*(1+cu)/4-ql/2
assert du<zu<hl<hu<ll
assert hu+U*hu/2<cl
assert hu/2+3*U*hu/4<ql/2+3*hl/4
assert (1+cu-hl)/2<ql/3+hl/6
assert cu-ll<ql/3+ll/6
assert lu+2*(cu-ll)<1+cl
assert lu+(cu-ll)+2*(qu-ll)<ql+(1+cl)/2
for il,iu in ((dl,du),(hl,hu),(ll,lu)):
    yl,yu=(ql/2-iu/4,qu/2-il/4) if iu!=lu else (ql-lu,qu-ll)
    assert iu/2+yu<3*L*ll/4
    if iu!=lu:
        assert iu+yu<ql
    if iu!=hu:
        assert iu+2*yu<ql*L
    if iu==lu:
        assert iu+4*yu<2*ql

a=.78487012875
g=2**(a/2)
c=2/a
q=(1+c)/(2*(g*g-1))
d=(c-1)*.45818586**a
h=2*q*(g-1)
l=(2*q-c)/g
s=[d,h,l]
y=[q/2-d/4,q/2-h/4,q-l]
def blocks(w):
    return [ceil(exp(w*i)) for i in s], [exp(w*e) for e in y]
def test(w):
    n,x=blocks(w)
    N,X=blocks(w*g)
    r=sum(j*u for j,u in zip(N,X))/sum(i*v*v for i,v in zip(n,x))
    m=[[0.0]*3 for _ in range(3)]
    for j in (0,1):
        m[1][j]=N[j]*X[j]/x[1]
    for i in range(3):
        m[i][2]=r*n[i]*x[i]-sum(m[i])
        assert m[i][2]>0
        assert isclose(sum(m[i])/n[i], r*x[i],rel_tol=1e-12)
    for j in range(3):
        assert isclose(sum(m[i][j]*x[i] for i in range(3))/N[j],X[j],rel_tol=1e-12)
    costs=[[m[i][j]/n[i]**.5/N[j]**.75 for j in range(3)] for i in range(3)]
    assert sum(map(sum,costs))<6
    assert min(costs[1][:2])>.98
    gram=sum(sum(row[j] for row in m)**2/N[j] for j in range(3))
    assert c-1e-5<=log(gram)/w<=c+1.5/w
    p=[0,exp(w*(1+c-h)/2),exp(w*(c-l))]
    pairing=sum(p[i]*n[i]*x[i]**2 for i in range(3))
    assert abs(log(pairing)/w-2**a*q)<.1/w
    # Perturbation. A uniform loss on the joint transfers removes both contacts.
    for j in (0,1):
        m[1][j]*=.5
        assert not isclose(sum(m[i][j]*x[i] for i in range(3))/N[j],X[j])
for w in (10,20,40,80):
    test(w)
print("HT258 scalar intervals, joint map and pressure controls passed")
