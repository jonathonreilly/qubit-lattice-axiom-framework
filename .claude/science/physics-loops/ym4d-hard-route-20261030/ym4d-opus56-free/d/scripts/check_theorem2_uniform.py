# Checks for the polynomial-threshold version of Theorem 2.
# (1) |g1 g2 + g2 g1|^2 = 4 ( s1^2 + s2^2 |v1|^2 + (v1.v2)^2 ) for unit quaternions
# (2) omega(k) >= 0.2794 (|k1|+|k2|+|k4|) on the Brillouin zone
# (3) Phi_G(m n) for many n: bounded uniformly in n, and the rate log(1/(26 Phi_G))/(m n) against omega_n
# (4) sin(pi/(2n)) >= 1/n, i.e. L_0 >= 4/n^2
import math, random
random.seed(1)
def qmul(a,b):
    return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],
            a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
            a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],
            a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
def rq():
    v=[random.gauss(0,1) for _ in range(4)]; r=math.sqrt(sum(x*x for x in v)); return tuple(x/r for x in v)
worst=0
for _ in range(20000):
    g,h=rq(),rq()
    s=[x+y for x,y in zip(qmul(g,h),qmul(h,g))]
    lhs=sum(x*x for x in s)
    d=sum(g[i]*h[i] for i in (1,2,3)); v1=sum(g[i]**2 for i in (1,2,3))
    worst=max(worst,abs(lhs-4*(g[0]**2+h[0]**2*v1+d*d)))
print('(1) max deviation',worst)
m=1e9
for _ in range(400000):
    k=[random.uniform(-math.pi,math.pi) for _ in range(3)]
    s=math.sqrt(sum(math.sin(x/2)**2 for x in k))
    m=min(m,2*math.asinh(s)/sum(abs(x) for x in k))
s=math.sqrt(3); m=min(m,2*math.asinh(s)/(3*math.pi))
print('(2) min omega/(|k1|+|k2|+|k4|) =',m)
def omega(k1,k2,k4): return 2*math.asinh(math.sqrt(math.sin(k1/2)**2+math.sin(k2/2)**2+math.sin(k4/2)**2))
def P(n,M,L):
    # 2 log D(M,L) - log D(2M,L): doubling a side of length M, cross-section L
    t=0.0
    for e1,e2 in ((0,1),(1,0),(1,1)):
        for a in range(n):
            for b in range(n):
                for c in range(L):
                    x=math.exp(-M*omega(math.pi*(2*a+e1)/n, math.pi*(2*b+e2)/n, 2*math.pi*c/L))
                    t+=2*math.log((1+x)/(1-x))
    return t
def PhiG(n,M): return 2*P(n,M,M)+P(n,M,2*M)
for mm in (2,3,4,6,8):
    row=[]
    for n in (1,2,3,4,6,8,10):
        M=mm*n; w=2*math.asinh(math.sin(math.pi/(2*n))); p=PhiG(n,M)
        row.append('%.2e/%.2f'%(p, math.log(1/(26*p))/(M*w)))
    print('(3) m=%d  Phi_G and rate/omega_n for n=1,2,3,4,6,8,10:'%mm,'  '.join(row))
print('(4)',min(math.sin(math.pi/(2*n))*n for n in range(1,2000)))
