"""Referee K: the convention for a side 2 (each positively based plaquette once), Z_2 gauge theory on the 2x2x3 torus in three dimensions.
Trace formula with time axis of length 2 (slice 2x3) and of length 3 (slice 2x2), against the sum over closed surfaces."""
import itertools
def tr(L1,L2,T,c):
    n=L1*L2; site=lambda a,b:(a%L1)+L1*(b%L2)
    links=[(site(a,b),site(a+1,b)) for b in range(L2) for a in range(L1)]+[(site(a,b),site(a,b+1)) for b in range(L2) for a in range(L1)]
    lk1=lambda a,b:site(a,b); lk2=lambda a,b:n+site(a,b)
    plaq=[(lk1(a,b),lk2(a+1,b),lk1(a,b+1),lk2(a,b)) for b in range(L2) for a in range(L1)]
    N=1<<(2*n)
    w=[0.0]*N
    for U in range(N):
        p=1.0
        for q in plaq:
            s=0
            for e in q: s^=(U>>e)&1
            p*=(1-c if s else 1+c)
        w[U]=p
    # Q(V)=avg_g prod_e(1+c V_e (dg)_e)
    dg=[]
    for g in range(1<<n):
        m=0
        for i,(x,y) in enumerate(links): m|=(((g>>x)^(g>>y))&1)<<i
        dg.append(m)
    pw=[(1-c)**k*(1+c)**(2*n-k) for k in range(2*n+1)]
    Q=[sum(pw[bin(V^m).count("1")] for m in dg)/len(dg) for V in range(N)]
    if T==2:
        # Tr T^2 = avg w(U)w(U')Q(UU')^2 : use the Walsh transform for the convolution
        import math
        q2=[x*x for x in Q]
        def wht(a):
            a=a[:];h=1
            while h<N:
                for i in range(0,N,2*h):
                    for j in range(i,i+h):
                        x,y=a[j],a[j+h];a[j]=x+y;a[j+h]=x-y
                h*=2
            return a
        A=wht(w);B=wht(q2)
        return sum(x*x*y for x,y in zip(A,B))/N**3
    if T==3:
        K=[[Q[U^V] for V in range(N)] for U in range(N)]
        s=0.0
        # M=K diag(w) ; Tr M^3
        M=[[K[i][j]*w[j] for j in range(N)] for i in range(N)]
        M2=[[0.0]*N for _ in range(N)]
        for i in range(N):
            Mi=M[i];r=[0.0]*N
            for k in range(N):
                x=Mi[k]
                if x:
                    Mk=M[k]
                    for j in range(N): r[j]+=x*Mk[j]
            M2[i]=r
        return sum(M2[i][j]*M[j][i] for i in range(N) for j in range(N))/N**3
def surf(L,c):
    n=L[0]*L[1]*L[2]; ix=lambda x:(x[0]%L[0])+L[0]*((x[1]%L[1])+L[1]*(x[2]%L[2]))
    bonds=[]
    for x in itertools.product(range(L[0]),range(L[1]),range(L[2])):
        for i in range(3):
            y=list(x);y[i]-=1
            bonds.append((ix(x),ix(y),i,x[i]==0))
    tot=0.0
    for t in range(8):
        for s in range(1<<n):
            k=0
            for a,b,i,z in bonds: k+=((s>>a)^(s>>b)^(((t>>i)&1) if z else 0))&1
            tot+=c**k
    return tot/2
for c in (0.3,0.7):
    a=tr(2,3,2,c); b=tr(2,2,3,c); d=surf((2,2,3),c)
    print("c=%.1f: Tr T^2 on slice 2x3 = %.12f ; Tr T^3 on slice 2x2 = %.12f ; closed surfaces = %.12f"%(c,a,b,d))
