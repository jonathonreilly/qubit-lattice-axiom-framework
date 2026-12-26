# (A.3)-(A.5) and association of (m,eta) by quadrature on small graphs, O(3) spins
import math,itertools,random,os,sys
def gl(n):
    xs=[];ws=[]
    for i in range(n):
        x=math.cos(math.pi*(i+0.75)/(n+0.5))
        for _ in range(100):
            p0=1.0;p1=x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<1e-15: break
        xs.append((x+1)/2);ws.append(1.0/((1-x*x)*dp*dp))
    return xs,ws    # on [0,1], sum of weights 1
def I0(x):
    s=1.0;t=1.0;k=1
    while True:
        t*=(x*x/4)/(k*k); s+=t; k+=1
        if t<1e-17*s: return s
class UF:
    def __init__(s,n): s.p=list(range(n))
    def f(s,a):
        while s.p[a]!=a: a=s.p[a]
        return a
    def u(s,a,b): s.p[s.f(a)]=s.f(b)
def comps(nv,edges,eta):
    U=UF(nv)
    for e,o in zip(edges,eta):
        if o: U.u(*e)
    return [U.f(v) for v in range(nv)]
def main():
    xs,ws=gl(24)
    # graph: a=2 (inner), b=3 (outer), free 0,1 ; edges
    edges=[(2,0),(0,1),(1,3),(2,1),(0,3)]
    random.seed(3)
    for beta in (0.7,2.0,6.0):
        b=[beta*random.uniform(0.3,1) for _ in edges]
        Z0=Zpi=0.0; cross=0.0
        for m0,w0 in zip(xs,ws):
            for m1,w1 in zip(xs,ws):
                ang=I0(b[1]*math.sqrt((1-m0*m0)*(1-m1*m1)))
                for t0 in (1,-1):
                    for t1 in (1,-1):
                        W=w0*w1*0.25*ang
                        z0=m0*t0;z1=m1*t1
                        zz=[z0,z1,1.0,1.0]
                        ex=sum(be*zz[x]*zz[y] for (x,y),be in zip(edges,b))
                        zp=[z0,z1,-1.0,1.0]
                        exp_=sum(be*zp[x]*zp[y] for (x,y),be in zip(edges,b))
                        Z0+=W*math.exp(ex); Zpi+=W*math.exp(exp_)
                        pr=[1-math.exp(-2*be*max(zz[x]*zz[y],0)) for (x,y),be in zip(edges,b)]
                        pc=0.0
                        for eta in itertools.product((0,1),repeat=5):
                            c=comps(4,edges,eta)
                            if c[2]==c[3]:
                                q=1.0
                                for o,p in zip(eta,pr): q*=p if o else 1-p
                                pc+=q
                        cross+=W*math.exp(ex)*pc
        print("beta=%.1f  P(crossing)=%.12f   1-Z(pi)/Z(0)=%.12f"%(beta,cross/Z0,1-Zpi/Z0))
    # free model on a path/triangle graph with 3 vertices + pinning comparison (A.4), association of (m,eta)
    E3=[(0,1),(1,2),(0,2)]
    xs,ws=gl(10)
    def Zang(L): # plane rotator on triangle: average over theta of exp(sum L cos)
        n=24; s=0.0
        for i in range(n):
            for j in range(n):
                a=2*math.pi*i/n; c=2*math.pi*j/n
                s+=math.exp(L[0]*math.cos(a)+L[1]*math.cos(a-c)+L[2]*math.cos(c))
        return s/n/n
    for beta in (1.0,4.0):
        b=[beta,beta*0.6,beta*0.8]
        data=[]
        for m in itertools.product(range(len(xs)),repeat=3):
            mm=[xs[i] for i in m]; w=ws[m[0]]*ws[m[1]]*ws[m[2]]
            L=[be*math.sqrt((1-mm[x]**2)*(1-mm[y]**2)) for (x,y),be in zip(E3,b)]
            K=[be*mm[x]*mm[y] for (x,y),be in zip(E3,b)]
            a=Zang(L)
            for eta in itertools.product((0,1),repeat=3):
                c=comps(3,E3,eta); k=len(set(c))
                q=1.0
                for o,kk in zip(eta,K): q*=math.exp(kk)*((1-math.exp(-2*kk)) if o else math.exp(-2*kk))
                data.append((mm,eta,k,c,w*a*q*2**k/8))
        Z=sum(d[4] for d in data)
        # random increasing functions of (m,eta)
        random.seed(7); worst=1
        feats=[]
        for _ in range(300):
            th=[random.random()*0.9 for _ in range(3)]; use=[random.random()<0.5 for _ in range(3)]
            es=[random.random()<0.4 for _ in range(3)]
            feats.append((th,use,es))
        def F(f,d):
            th,use,es=f
            return 1.0 if all((not u) or m>=t for m,t,u in zip(d[0],th,use)) and all((not e) or o for e,o in zip(es,d[1])) else 0.0
        vals=[[F(f,d) for d in data] for f in feats[:60]]
        W=[d[4]/Z for d in data]
        means=[sum(v*w for v,w in zip(V,W)) for V in vals]
        for i in range(60):
            for j in range(i,60):
                cov=sum(a*b_*w for a,b_,w in zip(vals[i],vals[j],W))-means[i]*means[j]
                worst=min(worst,cov)
        print("beta=%.1f min covariance over 1830 pairs of increasing indicators in (m,eta): %.3e"%(beta,worst))
    
if __name__=='__main__': main()
