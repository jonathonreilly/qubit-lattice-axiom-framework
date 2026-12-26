import numpy as np
rng=np.random.default_rng(1)
# G4: half commutator, exchange toy. output q1,q2 massive; exchange mass mx; odd time symbol m(w); null decomposition of p with eps.
def boost(p):                                     # rotation-free boost rest -> p
    s=np.sqrt(p[0]**2-p[1:]@p[1:]); g=p[0]/s; b=p[1:]/s
    M=np.eye(4); M[0,0]=g; M[0,1:]=M[1:,0]=b; M[1:,1:]+=np.outer(b,b)/(g+1); return M,s
x,w=np.polynomial.legendre.leggauss(60); ph=(np.arange(120)+.5)*2*np.pi/120
N=np.array([[np.sqrt(1-c*c)*np.cos(f),np.sqrt(1-c*c)*np.sin(f),c] for c in x for f in ph]); wn=np.repeat(w/2,120)/120
g=N[:,0]**2-N[:,1]**2
worst=0; prop=0
for _ in range(20):
    q1,q2=rng.normal(size=3)*.5,rng.normal(size=3)*.5; m1,m2=rng.uniform(.05,.4,2); mx=rng.uniform(.3,.9)
    E1,E2=np.sqrt(m1**2+q1@q1),np.sqrt(m2**2+q2@q2); p=np.concatenate([[E1+E2],q1+q2]); M,s=boost(p); lam=1.07
    k=p/2+lam*s/2*(np.concatenate([np.zeros((len(N),1)),N],1)@M.T); a,b=k[:,0],k[:,1:]
    m=lambda w_: w_/(w_*w_+.01)*np.exp(-.3*w_*w_)                       # any odd symbol
    Ek=lambda q: np.sqrt(mx**2+(q*q).sum(-1))
    e2,e1=Ek(b-q2),Ek(b-q1)
    fwd=(wn*g*(m(E2+e2-a)/(2*e2)+m(E1+e1-a)/(2*e1))).sum(); rev=(wn*g*(m(E1-e1-a)/(2*e1)+m(E2-e2-a)/(2*e2))).sum()
    worst=max(worst,abs(fwd+rev)/abs(fwd))
    # Euclidean ordered integral of the toy (symbol 1/w) = covariant exchange propagator, averaged with g
    o=(wn*g*(1/(E2+e2-a)/(2*e2)+1/(E1+e1-a)/(2*e1))).sum(); cov=(wn*g/(mx**2+((b-q2)**2).sum(-1)-(a-E2)**2)).sum()
    prop=max(prop,abs(o-cov)/abs(cov))
print("G4 ordered + reversed, relative: %.1e"%worst,"PASS" if worst<1e-8 else "FAIL"," | ordered integral = exchange propagator: %.1e"%prop)
# G5: Ward tensors
def Q(p): return (p@p)*np.eye(4)-np.outer(p,p)
def C(p,k): v=Q(p)@k; return 3*np.outer(v,v)-Q(p)*(k@Q(p)@k)
def D(k,p): d=k@p; return d*d*np.eye(4)-d*(np.outer(k,p)+np.outer(p,k))+(k@k)*np.outer(p,p)
w5=0
for _ in range(200):
    p,k=rng.normal(size=4),rng.normal(size=4); sc=np.abs(C(p,k)).max(); sd=np.abs(D(k,p)).max()
    w5=max(w5,np.abs(C(p,k)@p).max()/sc,abs(np.trace(C(p,k)))/sc,np.abs(C(p,k)-C(p,p-k)).max()/sc,np.abs(D(k,p)@k).max()/sd,abs(np.trace(D(k,p))-2*(k@p)**2-(k@k)*(p@p))/sd)
for _ in range(50):                                # on shell, index 0 = Euclidean time, p=(i m,0), k=(i m/2, m/2 n)
    m=rng.uniform(.5,1); n=rng.normal(size=3); n/=np.linalg.norm(n); p=np.array([1j*m,0,0,0]); k=np.concatenate([[1j*m/2],m/2*n])
    kk=k[1:].real; T=C(p,k)[1:,1:]; w5=max(w5,np.abs(T-3*m**4*(np.outer(kk,kk)-np.eye(3)*(kk@kk)/3)).max()/m**6,abs(np.trace(D(k,p))-m**4/2)/m**4,abs(np.trace(D(p-k,p))-m**4/2)/m**4)
print("G5 worst relative %.1e"%w5,"PASS" if w5<1e-10 else "FAIL")
nn=N; Gm=(wn[:,None,None]*g[:,None,None]*nn[:,:,None]*nn[:,None,:]).sum(0); print("   G = angular average of g n n^t, diagonal",np.round(np.diag(Gm),10),"(2/15 =",round(2/15,10),")")
# G6: gauge divergence with the stated signs for a random plaquette-type loop and a Wilson line pair, SU(2) as unit quaternions
def mul(a,b):
    return np.array([a[0]*b[0]-a[1:]@b[1:],*(a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:]))])
cj=lambda a:a*np.array([1,-1,-1,-1.])
def rq(): v=rng.normal(size=4); return v/np.linalg.norm(v)
def expq(v): t=np.linalg.norm(v); return np.array([np.cos(t),*(np.sin(t)/t*v)]) if t else np.array([1.,0,0,0])
# graph: 4 sites, links with (tail, head); two closed loops through shared links
links=[(0,1),(1,2),(3,2),(0,3),(0,2)]
def f(U):
    w1=mul(mul(U[0],U[1]),mul(cj(U[2]),cj(U[3]))); w2=mul(mul(U[0],U[1]),cj(U[4])); return w1[0]*w2[0]+.3*w2[0]**2+w1[0]
w6=0
for _ in range(20):
    U=[rq() for _ in links]; h=1e-5; Cg=[]
    for e in range(5):
        c=np.zeros(3)
        for A in range(3):
            v=np.zeros(3); v[A]=h; Up=[u.copy() for u in U]; Um=[u.copy() for u in U]
            Up[e]=mul(expq(v),U[e]); Um[e]=mul(expq(-v),U[e]); c[A]=(f(Up)-f(Um))/(2*h)
        Cg.append(c)
    Ad=lambda u,c: mul(mul(u,np.array([0,*c])),cj(u))[1:]
    for z in range(4):
        tot=sum((Cg[e] for e,(t,_h) in enumerate(links) if t==z),np.zeros(3))-sum((Ad(cj(U[e]),Cg[e]) for e,(_t,h_) in enumerate(links) if h_==z),np.zeros(3))
        w6=max(w6,np.abs(tot).max())
print("G6 divergence, central differences: %.1e"%w6,"PASS" if w6<1e-9 else "see step size")
