# Same inequalities as transfer_ineq.py, 90 digits (mpmath), so that no ratio is polluted by round-off
# in tiny vacuum components.  Guide only.
import mpmath as mp, random
mp.mp.dps=90
random.seed(2586)
g=lambda: mp.mpf(random.gauss(0,1)); u=lambda a,b: mp.mpf(random.uniform(a,b))
worst={}
def rec(k,v): 
    if v>worst.get(k,-9): worst[k]=v
def eye(n): return mp.eye(n)
used=0; skipped=0
for trial in range(260):
    n=random.randint(2,5); sc=u(.3,2)
    p=[(g()*sc,g()*sc) for _ in range(n)]; hs=u(0,1.5); h=[u(0,2)*hs for _ in range(n)]
    H=mp.matrix(n,n)
    for x in range(n):
        for y in range(n): H[x,y]=(h[x]+h[y])/2+((p[x][0]-p[y][0])**2+(p[x][1]-p[y][1])**2)/2
    b=mp.e**u(-1.5,2.5); D=random.choice([4,8])
    T=mp.matrix(n,n);T1=mp.matrix(n,n);T2=mp.matrix(n,n)
    for x in range(n):
        for y in range(n):
            T[x,y]=mp.e**(-b*H[x,y]); T1[x,y]=-H[x,y]*T[x,y]; T2[x,y]=H[x,y]**2*T[x,y]
    E,Q=mp.eigsy(T); order=sorted(range(n),key=lambda i:-E[i]); lam=[E[i] for i in order]
    V=mp.matrix(n,n)
    for j,i in enumerate(order):
        for x in range(n): V[x,j]=Q[x,i]
    if min(lam[i]-lam[i+1] for i in range(n-1))<mp.mpf(10)**(-25)*lam[0] or lam[-1]<=mp.mpf(10)**(-30)*lam[0]: continue
    used+=1
    r=[l/lam[0] for l in lam]; M1=V.T*T1*V; M2=V.T*T2*V
    k=[D*M1[i,i]/lam[i] for i in range(n)]; s=sum(r[i]**D for i in range(1,n))
    V2=sum(r[i]**D*(k[i]-k[0])**2 for i in range(1,n))
    A=T/lam[0];A1=-T1/lam[0];A2=T2/lam[0]
    def chain(m):
        Z=mp.eye(n);F=mp.zeros(n);S=mp.zeros(n)
        for _ in range(m): Z,F,S=Z*A,F*A+Z*A1,S*A+2*(F*A1)+Z*A2
        return Z,F,S
    tr=lambda X: sum(X[i,i] for i in range(n))
    Z,F,S=chain(D); z=tr(Z); var=tr(S)/z-(tr(F)/z)**2
    rec('(P)',V2/(1+s)**2/var)
    Zh,Fh,Sh=chain(D//2); cv=2*sum(Zh[x,y]**2/z*(Sh[x,y]/Zh[x,y]-(Fh[x,y]/Zh[x,y])**2) for x in range(n) for y in range(n))
    rec('(U1)',V2/(1+s)**2/(var-cv))
    if min(abs(V[x,0]) for x in range(n))<mp.mpf(10)**(-25): skipped+=1; continue
    sg=mp.sign(sum(V[x,0] for x in range(n))); Om=[V[x,0]*sg for x in range(n)]; nu=[o*o for o in Om]
    Pd=mp.matrix(n,n)
    for x in range(n):
        for y in range(n): Pd[x,y]=A[x,y]*Om[y]/Om[x]
    phi2=M2[0,0]/lam[0]-(M1[0,0]/lam[0])**2+2*sum(M1[0,j]**2/(lam[0]*(lam[0]-lam[j])) for j in range(1,n))
    for i in range(1,n):
        f=[V[x,i]/Om[x] for x in range(n)]; f2=mp.matrix([a*a for a in f])
        m4=sum(nu[x]*f[x]**4 for x in range(n)); c=sum(nu[x]*f[x]**3 for x in range(n)); v=m4-1-c*c; de=1-r[i]
        q=Pd*f2; rec('(CA)',sum(nu[x]*f2[x]*(f2[x]-q[x]) for x in range(n))/(mp.mpf(4)/3*de*m4))
        if v>mp.mpf(10)**(-20):
            rs=1-de*(4*m4/3-c*c)/v
            if rs>0: rec('(CB)',(r[i]**D+rs**D)/s)
        for m in (1,2,3,D):
            Zm,Fm,Sm=chain(m)
            Psi=phi2-sum(Om[x]*Zm[x,y]*Om[y]*(Sm[x,y]/Zm[x,y]-(Fm[x,y]/Zm[x,y])**2) for x in range(n) for y in range(n))/m
            q=(Pd**m)*f2; B=sum(nu[x]*f2[x]*q[x] for x in range(n))-r[i]**(2*m)*m4
            if Psi*B>mp.mpf(10)**(-30): rec(f'(CC) m={"D" if m==D else m}',(k[i]-k[0])**2/(mp.mpf(D)**2/m*r[i]**(-2*m)*Psi*B))
            rec('(CC) B upper',B/((1-r[i]**(2*m))*m4))
print("families used",used,"; of these the vacuum-ratio tests were skipped for",skipped,"with a vacuum component below 1e-25")
for a in worst: print(f"{a:15s} largest lhs/rhs = {mp.nstr(worst[a],15):22s} 1-ratio = {mp.nstr(1-worst[a],5)}")
