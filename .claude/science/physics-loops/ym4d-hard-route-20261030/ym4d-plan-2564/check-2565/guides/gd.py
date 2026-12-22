# G-D: neck with weight s^(7/3). Guide only (criteria in CRITERIA.txt, written first).
import numpy as np
SZ,SR=1.0,3.0/8.0
def build(T,hz,a,smax,q):
    R=int(np.ceil(np.log(smax/a)/np.log(q)))+1; s=a*(smax/a)**(np.arange(R)/(R-1))
    mid=np.sqrt(s[:-1]*s[1:]); lo=np.concatenate([[a],mid]); hi=np.concatenate([mid,[smax]])
    I=lambda x:x**(10/3)/(10/3); C=1/I(smax); D=lambda x:C*x**(7/3)
    mass=C*(I(hi)-I(lo)); mass[0]+=0.0
    b=2*R; ne=T*b; nv=T*R+1; S=T*R
    V=lambda j,k:(j%T)*R+k; rad=lambda j,k:(j%T)*b+k; ze=lambda j,k:(j%T)*b+R+k
    # radial edge k=0: pole-(j,0), length a; k>=1: s[k-1]-s[k]; resistance int ds/D exact on each edge
    res=lambda x,y:(x**(-4/3)-y**(-4/3))/(4/3)/C
    rr=np.concatenate([[a/D(a)],res(s[:-1],s[1:])])
    wrad=SR*hz/rr; wz=SZ*mass/hz; wface=SR*SZ/(rr*hz)
    w0=np.concatenate([np.tile(mass*hz,T),[T*hz]]); w1=np.zeros(ne); d0=np.zeros((ne,nv)); F=[];w2=[]
    for j in range(T):
        for k in range(R):
            c=V(j,k); p=S if k==0 else V(j,k-1)
            d0[rad(j,k),p]-=1; d0[rad(j,k),c]+=1; w1[rad(j,k)]=wrad[k]
            d0[ze(j,k),V(j,k)]-=1; d0[ze(j,k),V(j+1,k)]+=1; w1[ze(j,k)]=wz[k]
            f=np.zeros(ne); f[rad(j,k)]+=1; f[rad(j+1,k)]-=1; f[ze(j,k)]+=1
            if k>0: f[ze(j,k-1)]-=1
            F.append(f); w2.append(wface[k])
    d1=np.array(F); w2=np.array(w2); assert abs(d1@d0).max()<1e-12
    s1=np.sqrt(w1); dn=(np.sqrt(w2)[:,None]*d1)/s1; de=(d0.T*s1)/np.sqrt(w0)[:,None]
    return dn.T@dn+de.T@de,d0,w0,w1,b,R,s,rr
def windows(n,d): T=n*d; return [[(i*d+o)%T for o in range(-d+1,d)] for i in range(n)]
idx=lambda rows,b:np.array([r*b+x for r in rows for x in range(b)])
def bottom(Q,ws,J,b):
    rows=list(dict.fromkeys(r for i in J for r in ws[i])); I=idx(rows,b); pos={v:k for k,v in enumerate(I)}
    QJ=Q[np.ix_(I,I)]; S=np.zeros_like(QJ)
    for i in J:
        K=np.array([pos[v] for v in idx(ws[i],b)]); S[np.ix_(K,K)]+=np.linalg.inv(QJ[np.ix_(K,K)])
    C=np.linalg.cholesky(QJ); M=C.T@S@C
    return np.linalg.eigvalsh((M+M.T)/2)[0]
m,d=3,4; n=2*m+5; T=n*d; hz=1.0/d; P=T*hz; sc=0.05
zsum=sum(((j+0.5)*hz)**2 for j in range(-d,d))*hz      # discrete form of 2 r^3/3
print('discrete window sum %.5f against 2/3 = %.5f'%(zsum,2/3))
prev=None
for a in (1e-1,3e-2,1e-2,3e-3,1e-3):
    Q,d0,w0,w1,b,R,s,rr=build(T,hz,a,0.5,1.35); ws=windows(n,d)
    bot=bottom(Q,ws,list(range(n)),b); g=bottom(Q,ws,list(range(m)),b)
    ex='' if prev is None else 'exponent %.3f'%(np.log(prev[1]/bot)/np.log(prev[0]/a)); prev=(a,bot)
    line='a %.0e R %d | circle bottom %.4e %s | g_3/(1-cos) %.5f'%(a,R,bot,ex,g/(1-np.cos(np.pi/4)))
    for name,low in (('full',0.0),('cut',sc)):
        if low and a>=low: continue
        # edges k that carry the drop: end points up to 1/4, start points from low
        start=np.concatenate([[0.0],s[:-1]]); use=(s<=0.25*(1+1e-9))&(start>=low*(1-1e-9))
        r=np.where(use,rr,0); J=1/r.sum(); prof=np.cumsum(r)*J
        v=np.concatenate([np.tile(prof,T),[0.0]]); mean=(w0@v)/w0.sum(); var=w0@(v-mean)**2
        y=np.sqrt(w1)*(d0@v); Rw=0
        for i in range(n):
            K=idx(ws[i],b); Rw+=y[K]@np.linalg.solve(Q[np.ix_(K,K)],y[K])
        Rc=y@np.linalg.solve(Q,y); bound=n*zsum*(SR/SZ)*J
        line+=' | %s: J %.3e sumR/bound %.4f sumR/Var %.3e Rc/Var %.8f'%(name,J,Rw/bound,Rw/var,Rc/var)
    print(line,flush=True)
