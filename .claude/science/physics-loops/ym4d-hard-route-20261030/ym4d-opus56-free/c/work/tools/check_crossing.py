# Check of (A.5): P(open path joins the pinned layers) = 1 - Z(pi)/Z(0), O(3) spins, bonds open with probability
# 1-exp(-2 b max(s1 s1',0)).  Graph: pinned a -- x -- y -- pinned c, plus a second edge a -- y.  Quadrature on S^2 x S^2.
import math, itertools
def leg(n,a,b):
    out=[]
    for i in range(n):
        x=math.cos(math.pi*(i+0.75)/(n+0.5))
        for _ in range(100):
            p0,p1=1.0,x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<1e-15: break
        out.append(((a+b)/2+(b-a)/2*x,(b-a)/((1-x*x)*dp*dp)))
    return out
z=[(x,w/2) for x,w in leg(12,-1,0)+leg(12,0,1)]
nf=24
edges=[("a","x",1.3),("x","y",2.1),("y","c",0.9),("a","y",0.6)]
Z0=Zp=P=0.0
bess=lambda k:0
for (s,ws) in z:
    for (t,wt) in z:
        q=math.sqrt((1-s*s)*(1-t*t))
        for j in range(nf):
            dot=s*t+q*math.cos(2*math.pi*j/nf); w=ws*wt/nf
            def en(sa): 
                v={"a":sa,"x":s,"y":t,"c":1.0}
                return sum(b*(dot if (u,vv)==("x","y") else v[u]*v[vv]) for u,vv,b in edges)
            e0=math.exp(en(1.0)); Z0+=w*e0; Zp+=w*math.exp(en(-1.0))
            v={"a":1.0,"x":s,"y":t,"c":1.0}
            p=[1-math.exp(-2*b*max(v[u]*v[vv],0)) for u,vv,b in edges]
            pc=0.0
            for eta in itertools.product((0,1),repeat=4):
                pr=math.prod(pp if h else 1-pp for pp,h in zip(p,eta))
                comp={k:k for k in "axyc"}
                for h,(u,vv,b) in zip(eta,edges):
                    if h:
                        cu,cv=comp[u],comp[vv]
                        comp={k:(cu if c==cv else c) for k,c in comp.items()}
                if comp["a"]==comp["c"]: pc+=pr
            P+=w*e0*pc
print("P(crossing)     =",P/Z0); print("1 - Z(pi)/Z(0)  =",1-Zp/Z0); print("difference      =",abs(P/Z0-1+Zp/Z0))
