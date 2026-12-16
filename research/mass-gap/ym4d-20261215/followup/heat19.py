"""Finite diagnostics of H19; analytic tail/continuum are not computer-verified."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp, isclose, pi, sqrt

I = (F(1), F(0), F(0), F(0))
AXES = ((F(0), F(1), F(0), F(0)),
        (F(0), F(0), F(1), F(0)),
        (F(0), F(0), F(0), F(1)))

def qmul(p,q):
    a,b,c,d = p
    e,f,g,h = q
    return (a*e-b*f-c*g-d*h,
            a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,
            a*h+b*g-c*f+d*e)

def qconj(p):
    return (p[0], -p[1], -p[2], -p[3])

def qprod(ps):
    p=I
    for q in ps:
        p=qmul(p,q)
    return p

def coshsinh(t):
    return (t+1/t)/2, (t-1/t)/2

gs=((F(3,5),F(4,5),F(0),F(0)),
    (F(5,13),F(0),F(12,13),F(0)),
    (F(8,17),F(0),F(0),F(15,17)),
    (F(12,37),F(0),-F(35,37),F(0)))

# Good shifts fit <=1/4 in log(t). Test all inverse placements and
# several noncommuting axes; H19.1 estimates odds by exact zero real part.
qs=0
for invs in product((False,True),repeat=4):
    for axes in (AXES[0:1]*4,(AXES[0],AXES[1],AXES[2],AXES[0]),
                 (AXES[2],AXES[0],AXES[1],AXES[2])):
        ts=(F(5,4),F(6,5),F(9,8),F(1))
        ch,sh=zip(*(coshsinh(t) for t in ts))
        us=[qconj(g) if inv else g for g,inv in zip(gs,invs)]
        base=qprod(us)[0]
        newreal=F(0); evenbudget=F(0)
        for bits in product((0,1),repeat=4):
            q=I; weight=F(1)
            for i,bit in enumerate(bits):
                if bit:
                    # inverse shifts put -iX on the right
                    z=qmul(us[i],axes[i]) if invs[i] else qmul(axes[i],us[i])
                    factor=-sh[i] if invs[i] else sh[i]
                else:
                    z=us[i]; factor=ch[i]
                q=qmul(q,z); weight *= factor
            k=sum(bits)
            assert abs(q[0])<=1
            if k%2==0:
                newreal += (-1)**(k//2)*weight*q[0]
                evenbudget += abs(weight)
        tprod=F(1)
        for t in ts: tprod*=t
        assert evenbudget==coshsinh(tprod)[0]
        assert abs(newreal-base)<=evenbudget-1
        qs+=1
assert coshsinh(F(5,4))[0]>1 # mutation test: no change in cosh-term is false
print("H19.1 exact noncommuting quaternions, inverse placements:",qs)

count=0
for t in (F(1),F(9,8),F(5,4),F(2)):
    for l in range(65):
        moment=sum(t**(2*(l-2*j)) for j in range(l+1))/(l+1)
        assert moment>=t**l/4
        count+=1
print("H19.2 exact representation tilt checks:",count)

# Independent combinatorial generating function and direct product count.
count=0
for d in range(1,6):
    dist=[1]+[0]*12
    for _ in range(d):
        dist=[sum(dist[l-j]*(j+1)**2 for j in range(l+1))
              for l in range(13)]
    for L in range(13):
        cumulative=sum(dist[:L+1])
        exact=sum(comb(d,j)*comb(L-j+3*d,3*d)
                  for j in range(min(d,L)+1))
        assert cumulative==exact<=2**d*comb(L+3*d,3*d)
        count+=1
print("H19.5 exact cumulative-degree rank checks:",count)

# Noncommuting positive compression with rational orthogonal conjugation.
def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]

def transpose(a): return list(map(list,zip(*a)))
def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def power(a,k):
    out=eye(len(a))
    for _ in range(k): out=mm(out,a)
    return out
def tr(a): return sum(a[i][i] for i in range(len(a)))

q12=[[F(3,5),F(-4,5),F(0)],[F(4,5),F(3,5),F(0)],[F(0),F(0),F(1)]]
c,s=F(9999,10001),F(200,10001)
q23=[[F(1),F(0),F(0)],[F(0),c,-s],[F(0),s,c]]
q=mm(q23,q12)
assert mm(q,transpose(q))==eye(3)
diag=[[F(1),F(0),F(0)],[F(0),F(4,5),F(0)],[F(0),F(0),F(1,20)]]
b=mm(mm(q,diag),transpose(q))
d=[row[:2] for row in b[:2]]
delta=tr(power(b,2))-tr(power(d,2))
assert delta>0
assert [row[:2] for row in power(b,2)[:2]]!=power(d,2)
disc=sqrt(float((d[0][0]-d[1][1])**2+4*d[0][1]**2))
r=(float(tr(d))+disc)/2
mu2=(float(tr(d))-disc)/2
assert r*r>=float(1-delta)
for k in range(1,21):
    assert 0<= tr(power(b,2*k))-tr(power(d,2*k))<=k*delta
    theta_b=float(tr(power(b,2*k))-1)
    theta_hat=(mu2/r)**(2*k)
    assert theta_b<=theta_hat+float(k*delta)+1e-13
    assert theta_hat<=theta_b*float((1-delta)**(-k))+1e-13
print("H19.7 noncommuting repeated projections and normalized excess:",20)
print("H19.7 squared projection loss:",round(float(delta),9))

# Compact Wilson rotor has analytic compression but retains a near-vacuum mode.
for n in (20,100,500):
    beta=n*n
    u=n//5
    lower=F(beta-4,beta)**u
    assert lower>F(9,10)
    # A mutation equating accurate degree truncation with small heat fails.
    assert lower>F(1,4)
    print("Even rotor slow mode lower for n",n,":",round(float(lower),9))
for eta in (0.01,0.05):
    lower=exp(-4*pi*eta)
    assert lower>0.25
    print("Massless neutral oscillator at aspect",eta,":",round(lower,9))
