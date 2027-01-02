"""Row 2184 falsifier D-b. Port of ym4d-e85/Endpoint.lean (row 2178) price to exact rationals,
with the middle sum T as a parameter. Not a proof step: Python proposes, Lean checks."""
from fractions import Fraction as F
import sys, math
LANE=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/'
pO={};pM={};pC={}
for line in open(LANE+'ym4d-e85/returns.tsv').read().split('\n')[1:]:
    p=line.split('\t')
    if len(p)<4: continue
    n=int(p[0]); pO[n]=int(p[1])
    if p[2]!='NA': pM[n]=int(p[2]); pC[n]=int(p[3])
c0=[(0,0),(1,1),(28,28),(257,257),(5120,5120),(92685,92685),(1767805,1767805),(35201850,35201850),(721861696,721861696),(15212738023,15212738023),(327974395105,327974395105)]
c1=[(0,0),(0,0),(28,28),(200,200),(4480,4480),(83012,83012),(1593464,1593464),(31985894,31985894),(658297320,658297320),(13901250155,13901250155),(300111149039,300111149039)]
c2=[(0,0),(0,1),(4,4),(1,12),(75,79),(841,908),(12217,12719),(223656,226231),(4745642,4745642),(108336355,108373598)]
c3=[(0,0),(0,0),(4,4),(0,7),(74,74),(756,756),(11251,11251),(213827,213827),(4606021,4606021),(106486854,106486854)]
def coeff(i,a,b,k): return 0 if i==0 else 4*a[i-1][k]+2*b[i-1][k]
ordinary=lambda i: coeff(i,c0,c1,0)
zeroCount=lambda i: coeff(i,c2,c3,0)
peak=lambda i: coeff(i,c2,c3,1)
def cyc(kind,j):
    return (4 if j%(4 if kind==1 else 2)==0 else 0)+((168 if (kind==0 or j%6==0) else 24) if j%3==0 else 0)
def disc(kind,i): return 4*sum(5**(i-j-1)*cyc(kind,j) for j in range(2,i))
def ray(kind,i):
    raw=pO[2*i]-disc(0,i)
    o=min(raw,ordinary(i)) if i<=11 else raw
    if kind==0: return o
    if kind==1:
        m=min(o,pM[2*i]-disc(1,i))
        return min(m,zeroCount(i)) if i<=10 else m
    return min(o,pC[2*i]-disc(2,i))
def wind(i): return 0 if 2*i<26 else 240*F(8)**(2*i)*F(4,25)**26
def paired(kind,r): return 6*F(5)**r+5*wind(r)+16*sum((r-i)*F(5)**(r-i-1)*ray(kind,i) for i in range(2,r))
def finite(kind,i): return min(ray(kind,i)+wind(i),paired(kind,i))
def price(x,T,depth=(29,24,24)):
    mon=lambda i: x**(2*i)
    tail=lambda k,r: paired(k,r)*mon(r)*T
    at=lambda k,r: 2*(sum(finite(k,i)*mon(i) for i in range(2,r))+tail(k,r))
    ro,rm,rc=depth
    U=at(0,ro)-48*mon(3); Z=at(1,rm); C=min(U,at(2,rc)-48*mon(3))
    H=4*(sum(peak(i)*mon(i) for i in range(4,11))+sum(paired(1,i)*mon(i) for i in range(11,rm))+tail(1,rm))
    J=min(U,2*(sum(min(finite(0,i)-(24 if i==3 else 0),paired(2,i))*mon(i) for i in range(2,rc))+tail(2,rc)))
    if 2*U>=1: return None
    return Z+U*(H+32*mon(3))/(1-2*U)+(4*mon(2)-32*mon(3))*(C+2*U*J/(1-2*U)),U,Z,H,C,J
if __name__=='__main__':
    # reproduce row 2178 witness
    x=F(199876962,10**9); rho=F(687,1000); t=1-F(21,1000)/(F(137,100)+1/(1-rho)); w=25*x*x
    T=sum(w**j for j in range(5))+w**5/(1-w*t*t)
    P=price(x,T)
    print('2178 witness: P,U,Z,H,C,J',[float(a) for a in P],'margin',float(F(4700771602,10**12)-P[0]-x**14),'T',float(T))
    # room at 17/20: optimistic c_max(x)
    b=F(17,20); rlo=F(2040,9889)
    def bess(bv):
        u=bv/12
        for k in (4,3,2,1): u=bv/(2*(k+1)+bv*u)
        return u
    rhi=bess(b); print('r bounds',float(rlo),float(rhi))
    rho0=F(2,3)*(1+b*b/24); kappa=2+F(7,10)*(1+rho0)
    def cmax(x):   # optimistic: ln y <= y-1, h with r upper bound
        h=4*rhi**6; ws=h+rho0*4*x**6; wu=h+4*x**6
        return ((x/rlo-1)+F(49,10)*ws+F(77,20)*wu)/kappa
    for xs in (20629,20700,20800,20870,20900,20950,21000,21030,21050,21060,21070,21100,21200,21300,21500):
        x=F(xs,10**5)
        r=price(x,F(1)); r0=price(x,F(0))
        print(xs, 'cmax %.6f'%float(cmax(x)), 'cube %.6f'%float(48*x**6),
              'P(T=1)', None if r is None else '%.6f U=%.4f H=%.5f Z=%.5f'%(float(r[0]),float(r[1]),float(r[3]),float(r[2])),
              'P(T=0)', None if r0 is None else '%.6f U=%.4f'%(float(r0[0]),float(r0[1])))
