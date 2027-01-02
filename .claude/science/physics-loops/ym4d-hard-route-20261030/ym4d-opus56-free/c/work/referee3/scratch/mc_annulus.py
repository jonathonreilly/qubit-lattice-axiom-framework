# Monte Carlo of the O(3) model on the pinned annulus D_N, both layers at s*. Crossing probability of the bond clusters,
# compared with 1-Z(pi)/Z(0) obtained independently by reweighting/thermodynamic integration of Z'(t)/Z(t) (N=2).
import math,random,sys,time
random.seed(12345)
def setup(N):
    D=[(a,b) for a in range(-2*N,2*N+1) for b in range(-2*N,2*N+1) if N<=max(abs(a),abs(b))<=2*N]
    idx={x:i for i,x in enumerate(D)}
    nb=[[] for _ in D]; edges=[]
    for x in D:
        for y in ((x[0]+1,x[1]),(x[0],x[1]+1)):
            if y in idx:
                i,j=idx[x],idx[y]; nb[i].append(j);nb[j].append(i);edges.append((i,j))
    lay=[0 if max(abs(x[0]),abs(x[1]))==N else (2 if max(abs(x[0]),abs(x[1]))==2*N else 1) for x in D]
    return D,nb,edges,lay
def heat(beta,hx,hy,hz):
    h=beta*math.sqrt(hx*hx+hy*hy+hz*hz)
    u=random.random()
    if h>1e-9: c=1+math.log(u+(1-u)*math.exp(-2*h))/h
    else: c=2*u-1
    c=max(-1.0,min(1.0,c)); r=math.sqrt(1-c*c); a=2*math.pi*random.random()
    n=math.sqrt(hx*hx+hy*hy+hz*hz)
    if n<1e-12: return (r*math.cos(a),r*math.sin(a),c)
    ex,ey,ez=hx/n,hy/n,hz/n
    if abs(ex)<0.9: vx,vy,vz=0.0,ez,-ey     # e x (1,0,0)
    else: vx,vy,vz=-ez,0.0,ex               # e x (0,1,0)
    q=math.sqrt(vx*vx+vy*vy+vz*vz); vx/=q;vy/=q;vz/=q
    wx,wy,wz=ey*vz-ez*vy,ez*vx-ex*vz,ex*vy-ey*vx
    ca,sa=r*math.cos(a),r*math.sin(a)
    return (c*ex+ca*vx+sa*wx,c*ey+ca*vy+sa*wy,c*ez+ca*vz+sa*wz)
def sim(N,beta,t,sweeps,therm,cross=True):
    D,nb,edges,lay=setup(N)
    inn=(math.cos(t),math.sin(t),0.0); s=[]
    for l in lay: s.append(inn if l==0 else ((1.0,0.0,0.0) if l==2 else (1.0,0.0,0.0)))
    free=[i for i,l in enumerate(lay) if l==1]
    nc=0;tot=0;der=0.0
    inner_edges=[(i,j) if lay[i]==0 else (j,i) for (i,j) in edges if (lay[i]==0)!=(lay[j]==0)]
    dinn=(-math.sin(t),math.cos(t),0.0)
    for sw in range(sweeps+therm):
        for i in free:
            hx=hy=hz=0.0
            for j in nb[i]:
                a=s[j]; hx+=a[0];hy+=a[1];hz+=a[2]
            s[i]=heat(beta,hx,hy,hz)
        if sw<therm: continue
        tot+=1
        der+=beta*sum(dinn[0]*s[j][0]+dinn[1]*s[j][1] for (i,j) in inner_edges)   # d/dt log Z
        if cross:
            # grow from the inner layer
            seen=[False]*len(D); st=[i for i,l in enumerate(lay) if l==0]
            for i in st: seen[i]=True
            hit=False
            while st and not hit:
                i=st.pop()
                for j in nb[i]:
                    if seen[j]: continue
                    p=s[i][0]*s[j][0]
                    if p>0 and random.random()<1-math.exp(-2*beta*p):
                        # NB: each edge must be tested once; edges to already seen vertices are irrelevant, edge (i,j) is tested only from the first seen end
                        seen[j]=True; st.append(j)
                        if lay[j]==2: hit=True;break
            nc+=hit
    return nc/tot,der/tot,tot
if __name__=="__main__":
    t0=time.time()
    N=2
    for beta in (0.6,1.0):
        pc,_,n=sim(N,beta,0.0,20000,200)
        # log Z(pi)/Z(0) = int_0^pi Z'/Z dt , Simpson with 13 nodes
        K=12; vals=[0.0]+[sim(N,beta,math.pi*k/K,3000,100,False)[1] for k in range(1,K)]+[0.0]
        S=sum((1 if k in (0,K) else (4 if k%2 else 2))*v for k,v in enumerate(vals))*math.pi/K/3
        print("N=2 beta=%.1f: P(crossing)=%.4f +- %.4f ; 1-exp(int Z'/Z)=%.4f  (%.0fs)"%(beta,pc,math.sqrt(pc*(1-pc)/n)*1.5,1-math.exp(S),time.time()-t0),flush=True)
    for beta in (0.8,1.2):
        for N,sw in ((2,8000),(3,5000),(4,3000),(6,1500),(8,800),(12,300)):
            pc,_,n=sim(N,beta,0.0,sw,100)
            print("beta=%.1f N=%d P(crossing)=%.3f +- %.3f (%.0fs)"%(beta,N,pc,2*math.sqrt(max(pc*(1-pc),1e-4)/n),time.time()-t0),flush=True)
