# Checks for the size of the gap (Corollary 8.3):
# (1) Re Gamma(x) = - sum of the i-components of a over the winding 1-line, up to O(a^2), in the twisted vacuum
# (2) sin(pi(x2+1/2)/(2s)) is an eigenfunction of the covariant Laplacian for colour i, eigenvalue 4 sin^2(pi/(4s))
# (3) decay rate of the smeared one-gluon covariance on the infinite base
import math, random
random.seed(1)
def mul(p,q):
    a,b,c,d=p; e,f,g,h=q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)
def inv(p): return (p[0],-p[1],-p[2],-p[3])
def ex(v):
    n=math.sqrt(sum(x*x for x in v))
    s=math.sin(n)/n if n>0 else 1.0
    return (math.cos(n),s*v[0],s*v[1],s*v[2])
I=(0,1,0,0); J=(0,0,1,0); ONE=(1,0,0,0)
def test1(s,eps):
    n=2*s
    # thin torus only; 1-links a1[x1][x2], vacuum i on the links crossing x1=n-1 -> 0
    a=[[[eps*random.gauss(0,1) for _ in range(3)] for _ in range(n)] for _ in range(n)]
    worst=0
    for x2 in range(n):
        G=ONE
        for x1 in range(n):
            u=mul(ex(a[x1][x2]), I if x1==n-1 else ONE)
            G=mul(G,u)
        lin=-sum(a[x1][x2][0] for x1 in range(n))
        worst=max(worst,abs(G[0]-lin))
    return worst
for eps in (1e-2,1e-3,1e-4):
    print('eps',eps,'max |Re Gamma - linear|/eps^2', test1(3,eps)/eps**2)
def test2(s):
    n=2*s
    f=[math.sin(math.pi*(x+0.5)/n) for x in range(n)]
    lam=4*math.sin(math.pi/(2*n))**2
    err=0
    for x in range(n):
        up=f[(x+1)%n]*(-1 if x==n-1 else 1)   # Ad(j) acts by -1 on the i-component when the 2-line crosses
        dn=f[(x-1)%n]*(-1 if x==0 else 1)
        err=max(err,abs(2*f[x]-up-dn-lam*f[x]))
    return err,lam
print('eigenfunction',test2(4),test2(7))
def cov(s,tau,w=1.0,Np=2000):
    # integral over p4 of |b4|^2 e^{-E tau s}/(2 sinh E) * sum over the box in direction 3; box side s
    n=2*s; m2=4*math.sin(math.pi/(2*n))**2
    tot=0
    for k in range(Np):
        p=-math.pi+(k+0.5)*2*math.pi/Np
        b=(math.sin(p*s/2)/math.sin(p/2))**2
        E=2*math.asinh(math.sqrt(m2+4*math.sin(p/2)**2)/2)
        # sum_{x,x'=0}^{s-1} e^{-E|D+x'-x|}/(2 sinh E), D = tau*s
        D=int(round(tau*s))
        if D>=s:
            g=math.exp(-E*D)*sum(math.exp(E*x) for x in range(s))*sum(math.exp(-E*x) for x in range(s))
        else:
            g=sum(math.exp(-E*abs(D+x1-x0)) for x0 in range(s) for x1 in range(s))
        tot+=b*g/(2*math.sinh(E))/Np
    return tot/w
for s in (4,8,16):
    n=2*s; om=2*math.asinh(math.sin(math.pi/(2*n)))
    c0=cov(s,0)
    row=[]
    for K in (2,4,8,16):
        r=cov(s,K)/c0
        row.append((K,round(r*math.exp(om*K*s)*math.sqrt(K),4), round(-math.log(r)/(K*s*om),4)))
    print('s',s,'omega*2s/pi',round(om*2*s/math.pi,5),row)
