# Test F: step (2) of B.9 in SU(2), sample by sample.
# Direct weight of a configuration on the torus with the seam twist  ==  product over cells of the cell functions on the covering,
# sigma = Phi_{alpha-hat} omega on the coarse lines, arbitrary spins inside, lifts of the cells chosen at random, reflections r_k as in B.2.
# The orientation dependence of the edge weights is made visible by a random background V_e (as in Theorem 5): w_e(s,s') = exp(b (1/2)tr(s^-1 V_e-type)), see below.
import math,random
random.seed(5)
def mul(p,q):
    a,b,c,d=p; e,f,g,h=q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)
def inv(p): return (p[0],-p[1],-p[2],-p[3])
def rnd():
    while True:
        v=[random.gauss(0,1) for _ in range(4)]; n=math.sqrt(sum(x*x for x in v))
        if n>1e-3: return tuple(x/n for x in v)
def rot(t): # e^{t J_3}, J_3=-i sigma_3/2 : cos(t/2) - i sin(t/2) sigma_3
    return (math.cos(t/2),0.0,0.0,-math.sin(t/2))
def bump(t):
    f=lambda u: math.exp(-1/u) if u>0 else 0.0
    return f(t)/(f(t)+f(1-t))
def eta(t):
    if t<=0.2: return 0.0
    if t>=0.8: return 1.0
    if 0.4<=t<=0.6: return 0.5
    if t<0.4: return 0.5*bump((t-0.2)/0.2)
    return 1-eta(1-t)
def ell(x): # representative in [-2pi,2pi)
    y=math.fmod(x+2*math.pi,4*math.pi)
    if y<0: y+=4*math.pi
    return y-2*math.pi
def test(s,N0,N1,b):
    n=(s*N0,s*N1); th=(random.uniform(0,4*math.pi),random.uniform(0,4*math.pi))
    # background: for each edge e=(x,mu) a group element V_e; w_e(sig,sig')=exp(b(Re(sig'  V_e^-1 sig^-1)-1)) as for the link (y,i), U_mu(x,y+e_i)=V_e
    V={}; om={}
    for i in range(n[0]):
        for j in range(n[1]):
            om[(i,j)]=rnd()
            for m in (0,1): V[((i,j),m)]=rnd()
    alpha={(i*s,j*s):random.uniform(0,4*math.pi) for i in range(N0) for j in range(N1)}
    def logw(x,m,a,c): # x on the covering, a=sigma_x, c=sigma_{x+e_m}
        v=V[((x[0]%n[0],x[1]%n[1]),m)]
        return b*(mul(mul(c,inv(v)),inv(a))[0]-1)
    def ahat(X):
        q=(X[0]//n[0],X[1]//n[1]); return alpha[(X[0]%n[0],X[1]%n[1])]+q[0]*th[0]+q[1]*th[1]
    def Phi(x): # x on a coarse line of the covering
        if x[0]%s==0 and x[1]%s==0: return rot(ahat(x))
        if x[1]%s==0: X=(x[0]//s*s,x[1]); Xp=(X[0]+s,X[1]); t=(x[0]-X[0])/s
        elif x[0]%s==0: X=(x[0],x[1]//s*s); Xp=(X[0],X[1]+s); t=(x[1]-X[1])/s
        else: raise ValueError
        A=ahat(X); return rot(A+eta(t)*ell(ahat(Xp)-A))
    def sig(x): # configuration on the covering
        o=om[(x[0]%n[0],x[1]%n[1])]
        if x[0]%s==0 or x[1]%s==0: return mul(Phi(x),o)
        q=(x[0]//n[0],x[1]//n[1]); return mul(rot(q[0]*th[0]+q[1]*th[1]),o)
    # direct: fundamental domain, seam twist a_e=e^{theta_mu J_3}
    S=0.0
    for i in range(n[0]):
        for j in range(n[1]):
            for m in (0,1):
                y=(i+1,j) if m==0 else (i,j+1); yy=(y[0]%n[0],y[1]%n[1]); r=sig(yy)
                if y!=yy: r=mul(rot(th[m]),r)
                S+=logw((i,j),m,sig((i,j)),r)
    # cells: random lifts, pulled back weights
    C=0.0
    for k0 in range(N0):
        for k1 in range(N1):
            K=(k0+N0*random.randint(-3,3),k1+N1*random.randint(-3,3))
            def r(z): return tuple(s*K[a]+z[a] if K[a]%2==0 else s*(K[a]+1)-z[a] for a in (0,1))
            for z0 in range(s+1):
                for z1 in range(s+1):
                    for m in (0,1):
                        zz=(z0+1,z1) if m==0 else (z0,z1+1)
                        if zz[m]>s: continue
                        x,y=r((z0,z1)),r(zz)
                        bd=(m==0 and z1 in (0,s)) or (m==1 and z0 in (0,s)) # edge in the boundary of Q: weight^{1/2}
                        if K[m]%2==0: L=logw(x,m,sig(x),sig(y))
                        else: L=logw(y,m,sig(y),sig(x)) # r_k reverses the edge
                        C+=0.5*L if bd else L
    return S,C
mx=0
for s,N0,N1 in [(2,2,2),(3,2,2),(5,2,2),(4,2,4),(3,4,2),(7,2,2),(5,4,4)]:
    for rep in range(6):
        S,C=test(s,N0,N1,1.7); mx=max(mx,abs(S-C)/abs(S))
    print('s',s,'N',(N0,N1),'last: log weight direct %.12f cells %.12f'%(S,C),'largest relative difference so far %.1e'%mx)
# (B.3): windings of the quotient Phi_{alpha'}/Phi_alpha around one cell and size of the lifts
import collections
hist=collections.Counter(); mb=0
for _ in range(400000):
    def lifts():
        a=[random.uniform(0,4*math.pi) for _ in range(4)] # X1,X2,X3,X4
        b1=a[0]; b2=b1+ell(a[1]-a[0]); b4=b1+ell(a[3]-a[0]); b3=b2+ell(a[2]-a[1]); w=(b3-b4-ell(a[2]-a[3]))/(4*math.pi); return (b1,b2,b3,b4),w
    p,w=lifts(); q,v=lifts(); assert abs(w-round(w))<1e-9
    hist[round(w)]+=1; mb=max(mb,max(abs(x-y) for x,y in zip(p,q)))
print('(B.3): winding numbers w that occur:',dict(hist),' largest |beta-beta\'|/pi = %.3f (bound 12)'%(mb/math.pi))
