# Lemma A.2 on small graphs with O(4) spins: V1, V2, B, D by integrating on S^3.
# Use the (t,z,w) representation: given t the z and w parts are independent plane rotators.
# <q_x^1 q_y^1;q_u^1 q_v^1> etc from conditional rotator correlations; graph with 3 or 4 vertices.
import math,itertools,random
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
    return xs,ws
nv=4
n=12
ang=[2*math.pi*k/n for k in range(n)]
CO=[[math.cos(ang[(i-j)%n]) for j in range(n)] for i in range(n)]
# gauge fix theta_0=0; angles of 1..3
cfg=list(itertools.product(range(n),repeat=nv-1))
def rot(L,edges,quads):
    # returns Z, <cos(x-y)>-type for given pairs, and <cos(x+y)cos(u+v)>, etc. via integer charge vectors
    Z=0.0; acc=[0.0]*len(quads)
    tab=[[math.exp(l*CO[0][k]) for k in range(n)] for l in L]
    for c in cfg:
        a=(0,)+c
        w=1.0
        for (x,y),t in zip(edges,tab): w*=t[(a[x]-a[y])%n]
        Z+=w
        for i,q in enumerate(quads):
            acc[i]+=w*CO[(sum(qq*aa for qq,aa in zip(q,a)))%n][0]
    return Z/len(cfg),[s/Z for s in acc]
def charge(*l):
    v=[0]*nv
    for (i,s) in l: v[i]+=s
    return tuple(v)
def run(edges,b,x,y,u,v,ng=4):
    xs,ws=gl(ng)
    # needed neutral charge vectors
    q1=charge((x,1),(y,-1)); q2=charge((u,1),(v,-1)); qp=charge((x,1),(y,1),(u,-1),(v,-1)); qa=charge((x,1),(y,-1),(u,1),(v,-1)); qb=charge((x,1),(y,-1),(u,-1),(v,1))
    qs=[q1,q2,qp,qa,qb]
    Gxu=charge((x,1),(u,-1)); Gxv=charge((x,1),(v,-1)); qs+= [Gxu,Gxv]
    Z=0;M=dict(xy=0,uv=0,V11=0,V13=0,xu=0,xv=0)
    cache={}
    for t in itertools.product(range(ng),repeat=nv):
        tt=[xs[i] for i in t]; w=1.0
        for i in t: w*=ws[i]
        r1=[math.sqrt(1-a) for a in tt]; r2=[math.sqrt(a) for a in tt]
        Z1,c1=rot([be*r1[p]*r1[q] for (p,q),be in zip(edges,b)],edges,qs)
        Z2,c2=rot([be*r2[p]*r2[q] for (p,q),be in zip(edges,b)],edges,qs)
        W=w*Z1*Z2; Z+=W
        rr=r1[x]*r1[y]*r1[u]*r1[v]
        M['xy']+=W*0.5*r1[x]*r1[y]*c1[0]; M['uv']+=W*0.5*r1[u]*r1[v]*c1[1]
        M['xu']+=W*0.5*r1[x]*r1[u]*c1[5]; M['xv']+=W*0.5*r1[x]*r1[v]*c1[6]
        # z_x z_y z_u z_v (first components) = 1/4[cos(x-y)+cos(x+y)][cos(u-v)+cos(u+v)] -> neutral parts
        M['V11']+=W*rr*0.25*(0.5*(c1[3]+c1[4])+0.5*c1[2])
        M['V13']+=W*0.25*r1[x]*r1[y]*c1[0]*r2[u]*r2[v]*c2[1]
    for k in M: M[k]/=Z
    V1=M['V11']-M['xy']*M['uv']; V2=M['V13']-M['xy']*M['uv']
    tot=4*V1+12*V2; bd=12*(M['xu']+M['xv'])
    return V1,V2,V1-V2,M['xu']+M['xv'],tot,bd
random.seed(1)
for beta in (0.5,2.0,5.0):
    edges=[(0,1),(1,2),(2,3),(3,0)]; b=[beta*random.uniform(0.4,1) for _ in edges]
    for quad in ((0,1,2,3),(0,2,1,3),(0,1,1,2)):
        r=run(edges,b,*quad)
        print("beta %.1f quad %s V1=%.6f V2=%.6f V1-V2=%.6f <= Gxu+Gxv=%.6f ; cov=%.6f bound %.4f  ok=%s"%((beta,quad)+r+((r[0]>=-1e-12 and r[1]<=1e-12 and r[2]<=r[3]+1e-12 and abs(r[4])<=r[5]),)))
