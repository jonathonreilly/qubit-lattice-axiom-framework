# Lemma A.2 test: O(4) ferromagnet on small graphs, random couplings, Monte Carlo (heat bath on S^3).
# V11 = Cov(q1_x q1_y, q1_u q1_v) >= 0 >= V12 = Cov(q1_x q1_y, q2_u q2_v), V11 - V12 = B + C,
# |B| <= G(x,u), |C| <= G(x,v), |Cov(qx.qy, qu.qv)| <= 12 (G(x,u)+G(x,v)).
import math, random, sys
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def unit():
    v=[random.gauss(0,1) for _ in range(4)]; s=math.sqrt(sum(a*a for a in v)); return [a/s for a in v]
def heat(F):
    k=math.sqrt(sum(a*a for a in F))
    if k<1e-12: return unit()
    # density sqrt(1-t^2) exp(k t) on [-1,1] (Kennedy-Pendleton style rejection)
    while True:
        u=random.random()
        t=1+math.log(u+(1-u)*math.exp(-2*k))/k
        if random.random()<math.sqrt(max(0.0,1-t*t)): break
    n=[a/k for a in F]
    w=unit(); d=sum(a*b for a,b in zip(w,n)); w=[a-d*b for a,b in zip(w,n)]
    s=math.sqrt(sum(a*a for a in w)); w=[a/s for a in w]; c=math.sqrt(max(0.0,1-t*t))
    return [t*b+c*a for a,b in zip(w,n)]
def run(nv,edges,b,x,y,u,v,sweeps):
    nb=[[] for _ in range(nv)]
    for (i,j),bb in zip(edges,b): nb[i].append((j,bb)); nb[j].append((i,bb))
    q=[unit() for _ in range(nv)]
    acc=[0.0]*8; blocks=[]
    B=20
    for bl in range(B):
        s=[0.0]*8
        for it in range(sweeps//B):
            for i in range(nv):
                F=[sum(bb*q[j][a] for j,bb in nb[i]) for a in range(4)]
                q[i]=heat(F)
            d=lambda i,j: sum(q[i][a]*q[j][a] for a in range(4))
            xy=d(x,y); uv=d(u,v); xu=d(x,u); yv=d(y,v); xv=d(x,v); yu=d(y,u)
            for k,val in enumerate((xy,uv,xy*uv,xu*yv,xv*yu,xu,xv,1.0)): s[k]+=val
        m=[a/s[7] for a in s]
        # invariants: E(xy)(uv)=16A+4B+4C ; E(xu)(yv)=4A+16B+4C ; E(xv)(yu)=4A+4B+16C
        P,Q,R=m[2],m[3],m[4]; S=(P+Q+R)/24
        A=(P-4*S)/12; BB=(Q-4*S)/12; C=(R-4*S)/12
        g=m[0]/4*m[1]/4
        blocks.append((A+BB+C-g, A-g, BB, C, m[5]/4, m[6]/4, P-m[0]*m[1]))
    mean=[sum(t[k] for t in blocks)/B for k in range(7)]
    err=[math.sqrt(sum((t[k]-mean[k])**2 for t in blocks)/(B-1)/B) for k in range(7)]
    return mean,err
bad=0
for trial in range(8):
    nv=6
    edges=[(i,j) for i in range(nv) for j in range(i) if random.random()<0.6]
    b=[random.choice((0.3,1.0,3.0))*random.random() for _ in edges]
    x,y,u,v=random.sample(range(nv),4)
    m,e=run(nv,edges,b,x,y,u,v,24000)
    ok=(m[0]>-4*e[0] and m[1]<4*e[1] and abs(m[2])<=m[4]+4*(e[2]+e[4]) and abs(m[3])<=m[5]+4*(e[3]+e[5]) and abs(m[6])<=12*(m[4]+m[5])+4*e[6])
    bad+=not ok
    print("V11=%+.5f(%.5f) V12=%+.5f(%.5f) B=%.4f<=G(xu)=%.4f C=%.4f<=G(xv)=%.4f Cov=%+.4f bound=%.3f %s"%(m[0],e[0],m[1],e[1],m[2],m[4],m[3],m[5],m[6],12*(m[4]+m[5]),"ok" if ok else "VIOLATED"))
print("violations:",bad)
