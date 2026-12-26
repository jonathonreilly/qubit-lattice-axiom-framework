# Diagnosis of the (19) residual of u1gauge at beta=8 (criterion F1).  Guide only.
# One plaquette, 4 links, U(1), time bonds integrated by characters, 2L=24, n=6, mark row 2, c=0.05.
# Literal (18): H = J J* + c on vector fields, H^{-1/2} by a separate diagonalisation, r by a direct solve.
# On one plaquette all links carry the same field component, so fields reduce to one function of the angle.
# Same code at 16 digits and at 50 digits.   usage: digits NG j R [R ...]
import sys, time
from decimal import Decimal as Dc, getcontext
from operator import mul
digits=int(sys.argv[1]); NG=int(sys.argv[2]); j=int(sys.argv[3]); Rs=[int(x) for x in sys.argv[4:]]
getcontext().prec=60
def series_pi():
    getcontext().prec+=5; k,a,b,b1,s=0,Dc(3),Dc(3),1,Dc(3); t=Dc(3); last=0; s=3; n,na,d,da=1,0,0,24
    s=t
    while s!=last: last=s; n,na=n+na,na+8; d,da=d+da,da+32; t=(t*n)/d; s+=t
    getcontext().prec-=5; return +s
PI=series_pi()
def cos_(x):
    i,l,s,f,num,sg=0,0,Dc(1),1,Dc(1),1
    while s!=l: l=s; i+=2; f*=i*(i-1); num*=x*x; sg=-sg; s+=num/f*sg
    return s
def sin_(x):
    i,l,s,f,num,sg=1,0,x,1,x,1
    while s!=l: l=s; i+=2; f*=i*(i-1); num*=x*x; sg=-sg; s+=num/f*sg
    return s
def bes(m,x):
    t=Dc(1)
    for i in range(1,m+1): t*=x/2/i
    s=t;k=0
    while True:
        k+=1; t*=(x/2)**2/(k*(k+m)); s+=t
        if t<s*Dc(10)**-58: return s
bt=Dc(8);bs=Dc(8);L=12;tau=2;c=Dc('0.05');Nl=4;A0=1+2*bt+bs
C=[cos_(2*PI*k/NG) for k in range(NG)]; Sn=[sin_(2*PI*k/NG) for k in range(NG)]
MM=34; I=[bes(m,bt)**Nl for m in range(MM+1)]
k0=[sum(((1 if m==0 else 2)*I[m]*C[(m*d)%NG] for m in range(MM+1)),Dc(0)) for d in range(NG)]
k1=[sum((-2*m*I[m]*Sn[(m*d)%NG] for m in range(1,MM+1)),Dc(0)) for d in range(NG)]   # derivative in the angle
getcontext().prec=digits
C=[+x for x in C];Sn=[+x for x in Sn];k0=[+x for x in k0];k1=[+x for x in k1]
eU=[(bs*C[i]/2).exp() for i in range(NG)]
T=[[eU[i]*eU[q]*k0[(i-q)%NG] for q in range(NG)] for i in range(NG)]
dT=[[eU[i]*eU[q]*(k1[(i-q)%NG]-bs*Sn[i]/2*k0[(i-q)%NG]) for q in range(NG)] for i in range(NG)]
z=[Dc(1)]*NG
for _ in range(60):
    z2=[sum(map(mul,row,z)) for row in T]; nr=max(z2); z=[a/nr for a in z2]
T=[[a/nr for a in row] for row in T]; dT=[[a/nr for a in row] for row in dT]
def mm(A,B):
    Bt=list(zip(*B)); return [[sum(map(mul,row,col)) for col in Bt] for row in A]
P={1:T}
for e in range(2,2*L+1): P[e]=mm(T,P[e-1])
Z=sum(P[2*L][i][i] for i in range(NG))
g=[Sn[i]+Dc('0.3')*C[(2*i)%NG] for i in range(NG)]
Q=mm(P[tau],[[g[i]*x for x in P[L-tau][i]] for i in range(NG)])
mean=sum(Q[a][b]*P[L][b][a] for a in range(NG) for b in range(NG))/Z
Q=[[Q[a][b]-mean*P[L][a][b] for b in range(NG)] for a in range(NG)]
Qs=[Q]
for _ in range(j): Qs.append(mm(T,Qs[-1]))
d1=[[Dc(0) if a==b else (1 if (a-b)%2==0 else -1)/(2*sin_(PI*(a-b)/NG)) for b in range(NG)] for a in range(NG)]
def eigh(A):                                     # Householder + implicit QL (generic arithmetic)
    n=len(A); a=[r[:] for r in A]; d=[Dc(0)]*n; e=[Dc(0)]*n
    for i in range(n-1,0,-1):
        l=i-1;h=Dc(0)
        if l>0:
            scale=sum(abs(a[i][k]) for k in range(l+1))
            if scale==0: e[i]=a[i][l]
            else:
                for k in range(l+1): a[i][k]/=scale; h+=a[i][k]*a[i][k]
                f=a[i][l]; gg=-h.sqrt() if f>=0 else h.sqrt(); e[i]=scale*gg; h-=f*gg; a[i][l]=f-gg; f=Dc(0)
                for q in range(l+1):
                    a[q][i]=a[i][q]/h; gg=sum(a[q][k]*a[i][k] for k in range(q+1))+sum(a[k][q]*a[i][k] for k in range(q+1,l+1)); e[q]=gg/h; f+=e[q]*a[i][q]
                hh=f/(h+h)
                for q in range(l+1):
                    f=a[i][q]; e[q]=gg=e[q]-hh*f
                    for k in range(q+1): a[q][k]-=f*e[k]+gg*a[i][k]
        else: e[i]=a[i][l]
        d[i]=h
    d[0]=Dc(0);e[0]=Dc(0)
    for i in range(n):
        l=i-1
        if d[i]!=0:
            for q in range(l+1):
                gg=sum(a[i][k]*a[k][q] for k in range(l+1))
                for k in range(l+1): a[k][q]-=gg*a[k][i]
        d[i]=a[i][i]; a[i][i]=Dc(1)
        for q in range(l+1): a[q][i]=a[i][q]=Dc(0)
    v=[list(r) for r in zip(*a)]                 # rows of v are vectors
    for i in range(1,n): e[i-1]=e[i]
    e[n-1]=Dc(0); eps=Dc(10)**(-digits+1)
    for l in range(n):
        it=0
        while True:
            m=l
            while m<n-1 and abs(e[m])>eps*(abs(d[m])+abs(d[m+1])): m+=1
            if m==l: break
            it+=1
            if it>200: raise RuntimeError('ql')
            gg=(d[l+1]-d[l])/(2*e[l]); r=(gg*gg+1).sqrt(); gg=d[m]-d[l]+e[l]/(gg+(r if gg>=0 else -r)); s=cc=Dc(1); p=Dc(0); brk=False
            for i in range(m-1,l-1,-1):
                f=s*e[i]; b=cc*e[i]; r=(f*f+gg*gg).sqrt(); e[i+1]=r
                if r==0: d[i+1]-=p; e[m]=Dc(0); brk=True; break
                s=f/r; cc=gg/r; gg=d[i+1]-p; r=(d[i]-gg)*s+2*cc*b; p=s*r; d[i+1]=gg+p; gg=cc*r-b
                vi,vj=v[i],v[i+1]; v[i+1]=[s*x+cc*y for x,y in zip(vi,vj)]; v[i]=[cc*x-s*y for x,y in zip(vi,vj)]
            if brk: continue
            d[l]-=p; e[l]=gg; e[m]=Dc(0)
    return d,v
def solve(A,b):                                  # symmetric positive, LDL^t
    n=len(A); Lm=[[Dc(0)]*n for _ in range(n)]; dd=[Dc(0)]*n
    for q in range(n):
        dd[q]=A[q][q]-sum(Lm[q][k]*Lm[q][k]*dd[k] for k in range(q))
        for i in range(q+1,n): Lm[i][q]=(A[i][q]-sum(Lm[i][k]*Lm[q][k]*dd[k] for k in range(q)))/dd[q]
    x=b[:]
    for i in range(n): x[i]-=sum(Lm[i][k]*x[k] for k in range(i))
    x=[x[i]/dd[i] for i in range(n)]
    for i in range(n-1,-1,-1): x[i]-=sum(Lm[k][i]*x[k] for k in range(i+1,n))
    return x
print('digits',digits,'grid',NG,'j',j)
for R in Rs:
    t0=time.time()
    p=[P[L+j][x][R]*P[L-j][x][R] for x in range(NG)]; tot=sum(p); pR=tot/Z; p=[x/tot for x in p]
    lp=[x.ln() for x in p]; l2=[sum(map(mul,row,[sum(map(mul,rr,lp)) for rr in d1])) for row in d1] if False else None
    l1=[sum(map(mul,row,lp)) for row in d1]; l2=[sum(map(mul,row,l1)) for row in d1]
    D=[A0+x for x in l2]; assert min(D)>0
    fj=[Qs[j][x][R]/P[L+j][x][R] for x in range(NG)]; fm=[Qs[j-1][y][R]/P[L+j-1][y][R] for y in range(NG)]
    df=[sum(map(mul,row,fj)) for row in d1]
    # b(x,y): score of the inner row, exact derivative of the kernel in x ; pi(y|x)
    mo=[];ex=[];loss=Dc(0)
    for x in range(NG):
        wt=[T[x][y]*P[L+j-1][y][R] for y in range(NG)]; N=sum(wt); wt=[a/N for a in wt]
        lb=[dT[x][y]/T[x][y] for y in range(NG)]; mb=sum(map(mul,wt,lb)); b=[a-mb for a in lb]
        mo.append(sum(w*a*a for w,a in zip(wt,b))); ex.append(sum(w*(fm[y]-fj[x])*b[y] for y,w in enumerate(wt)))
        loss+=p[x]*sum(w*(fm[y]-fj[x])**2 for y,w in enumerate(wt))
    # the plaquette angle moves at unit rate with each link, so every link sees the same derivative
    sq=[x.sqrt() for x in p]; rD=[x.sqrt() for x in D]
    J=[[Dc(Nl).sqrt()*sq[a]/rD[a]*d1[a][b]/sq[b] for b in range(NG)] for a in range(NG)]
    fs=[a*b for a,b in zip(sq,fj)]
    AA=mm(list(zip(*J)),J); Ac=[[AA[a][b]+(c if a==b else 0) for b in range(NG)] for a in range(NG)]
    us=solve(Ac,fs); r=sum(a*(a-c*b) for a,b in zip(fs,us)); vfield=[a/b for a,b in zip([sum(map(mul,row,us)) for row in J],rD)]
    H=mm(J,list(zip(*J)));
    for a in range(NG): H[a][a]+=c
    ev,U=eigh(H); Hm=[[sum(U[k][a]*U[k][b]/ev[k].sqrt() for k in range(NG)) for b in range(NG)] for a in range(NG)] if min(ev)>0 else None
    if Hm is None: print('  R',R,'H lost positivity by rounding, smallest eigenvalue %.2e'%min(ev)); continue
    y=[sum(map(mul,row,[sum(map(mul,rr,fs)) for rr in J])) for row in Hm]
    vy=[a/b for a,b in zip([sum(map(mul,row,y)) for row in Hm],rD)]
    G=mm(mm(Hm,[[c*Nl*mo[a]/D[a] if a==b else Dc(0) for b in range(NG)] for a in range(NG)]),Hm); G=[[(G[a][b]+G[b][a])/2 for b in range(NG)] for a in range(NG)]
    ge,GU=eigh(G); co=[sum(map(mul,v,y))**2 for v in GU]
    ny=sum(a*a for a in y); yG=sum(map(mul,ge,co)); vMv=sum(Nl*mo[a]*vfield[a]**2 for a in range(NG))
    res1=abs(ny-r)/r; res2=max(abs(a-b) for a,b in zip(vy,vfield))/max(abs(a) for a in vfield); res3=abs(yG-c*vMv)/(c*vMv)
    rat=max(sum(q for q,e in zip(co,ge) if e<=lam)/(loss*lam/c) for lam in (Dc('0.05'),Dc('0.3'),Dc(1),Dc(4)))
    al=max(abs(a-b) for a,b in zip(df,ex))/max(abs(a) for a in ex)
    print('  R %2d P(R) %.1e r/|f|^2 %.3e largest eig of H %.1e | |y|^2=r %.1e  v_y=v %.1e  <y,Gy> %.1e | (17) grid residual %.1e | (20) largest ratio %.6f | row slack r^2/(loss vMv) %.6f  %.1fs'%(R,pR,r/sum(a*a for a in fs),max(ev),res1,res2,res3,al,rat,r*r/(loss*vMv),time.time()-t0))
